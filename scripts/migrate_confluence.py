#!/usr/bin/env python3
"""Migrate Confluence Cloud pages into a MkDocs (Material) site for GitHub Pages.

Auth (environment variables):
    CONFLUENCE_BASE_URL   e.g. https://your-site.atlassian.net/wiki
    CONFLUENCE_EMAIL      Atlassian account email
    CONFLUENCE_API_TOKEN  API token from id.atlassian.com

Usage:
    python scripts/migrate_confluence.py --config migration.yml
    python scripts/migrate_confluence.py --root-page 123456 --space DOCS

Output: docs/confluence/**/*.md, docs/confluence/assets/<pageid>/*, and nav written into mkdocs.yml.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import html
import os
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import parse_qs, quote, unquote, urljoin, urlsplit

import requests
import yaml
from bs4 import BeautifulSoup
from markdown.extensions.toc import slugify as toc_slugify
from markdownify import MarkdownConverter

ADMONITIONS = {"info": "info", "note": "note", "warning": "warning", "tip": "tip"}
WINDOWS_RESERVED_NAMES = {
    "CON", "PRN", "AUX", "NUL",
    *(f"COM{i}" for i in range(1, 10)),
    *(f"LPT{i}" for i in range(1, 10)),
}
TRUSTED_CONFLUENCE_HOSTS = {"confluence.analog.com"}


def slugify(text: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return s or "page"


def heading_slug(text: str) -> str:
    return slugify(re.sub(r"['\u2019]", "", text))


def heading_key(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", unquote(text).casefold()).strip()


def safe_attachment_filename(filename: str) -> str:
    filename = unquote(filename).replace("\\", "/").rsplit("/", 1)[-1]
    filename = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "_", filename).strip(" .")
    if not filename:
        filename = "attachment"
    if filename.split(".", 1)[0].upper() in WINDOWS_RESERVED_NAMES:
        filename = f"_{filename}"
    if len(filename.encode("utf-8")) > 180:
        suffix = Path(filename).suffix
        if len(suffix.encode("utf-8")) > 32:
            suffix = ""
        digest = hashlib.sha256(filename.encode("utf-8")).hexdigest()[:10]
        stem = filename[: -len(suffix)] if suffix else filename
        prefix_limit = 180 - len(suffix.encode("utf-8")) - len(digest) - 1
        while stem and len(stem.encode("utf-8")) > prefix_limit:
            stem = stem[:-1]
        filename = f"{stem}-{digest}{suffix}"
    return filename


def absolute_attachment_url(url: str, site_base: str) -> str:
    if urlsplit(url).scheme:
        return url
    relative = url.lstrip("/")
    if site_base.rstrip("/").endswith("/wiki") and relative.startswith("wiki/"):
        relative = relative[5:]
    return f"{site_base.rstrip('/')}/{relative}"


UNAVAILABLE_IMAGE = "unavailable-image.svg"
UNAVAILABLE_IMAGE_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="360" height="80">'
    '<rect width="359" height="79" x=".5" y=".5" fill="#f4f5f7" stroke="#999"/>'
    '<text x="180" y="45" text-anchor="middle" font-family="sans-serif" '
    'font-size="16" fill="#555">Image not available</text></svg>\n'
)
IMAGE_SUFFIXES = {".avif", ".bmp", ".gif", ".jpeg", ".jpg", ".png", ".svg", ".webp"}
# Names specific enough that an identically named file on another page is a copy.
COPY_SAFE_NAME = re.compile(
    r"\d{4}-\d{1,2}-\d{1,2}[ _]\d{1,2}-\d{1,2}-\d{1,2}|^screenshot \d{4}-|^etx[_ -]",
    re.I,
)
MARKDOWN_TARGET = re.compile(
    r"(?P<bang>!?)\[(?P<label>(?:\\.|[^\]\\])*)\]\((?P<url>[^)\s]*)(?P<title>\s+\"[^\"]*\")?\)"
)
HTML_TARGET = re.compile(r"""<(?P<tag>img|a)\b[^>]*?\s(?:src|href)="(?P<url>[^"]*)"[^>]*>""", re.I)


def attachment_target(url: str) -> tuple[str | None, str] | None:
    """Return (page_id, filename) for a URL that must be served from assets."""
    parts = urlsplit(html.unescape(url))
    # Empty sources and site-relative ServiceNow files can never load.
    if not url.strip() or (not parts.netloc and parts.path.startswith("/sys_attachment.do")):
        return None, "image"
    remote = bool(parts.scheme or parts.netloc)
    if remote and not is_trusted_confluence_host(parts.hostname):
        return None
    pattern = (
        r"/download/(?:attachments|thumbnails)/(\d+)/([^/]+)$"
        if remote
        else r"(?:^|/)assets/(\d+)/([^/]+)$"
    )
    match = re.search(pattern, parts.path)
    if match:
        return match.group(1), safe_attachment_filename(match.group(2))
    if remote and re.search(r"/(?:modules/file/icons|plugins/servlet)/", parts.path):
        return None, "image"
    return None


def recover_attachment(
    assets: Path, page_id: str, filename: str, overrides: Path
) -> bool:
    """Ensure assets/<page_id>/<filename> exists, using a local source if needed."""
    destination = assets / page_id / filename
    if destination.is_file():
        return True
    source = overrides / page_id / filename
    if not source.is_file():
        if not COPY_SAFE_NAME.search(filename):
            return False
        copies = sorted(p for p in assets.glob("*/*") if p.name == filename)
        if not copies or len({p.read_bytes() for p in copies}) != 1:
            return False
        source = copies[0]
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)
    return True


def localize_attachments(
    docs: Path, overrides: Path, sources: dict[str, str] | None = None
) -> list[str]:
    """Point every Confluence attachment reference at a file under assets/.

    Files that cannot be provided keep the address given in ``sources``, so
    readers with Confluence access still see them.
    Returns the "<page_id>/<filename>" entries that could not be provided.
    ``sources`` is updated with every address that was kept.
    """
    sources = {} if sources is None else sources
    root = docs / "confluence"
    assets = root / "assets"
    missing: set[str] = set()

    def resolve(
        target: tuple[str | None, str], image: bool, url: str
    ) -> Path | str | None:
        page_id, filename = target
        if page_id:
            if recover_attachment(assets, page_id, filename, overrides):
                return assets / page_id / filename
            key = f"{page_id}/{filename}"
            missing.add(key)
            source = sources.get(key) or (url if urlsplit(url).netloc else "")
            if source:
                sources[key] = source
                return source
        if not image:
            return None
        assets.mkdir(parents=True, exist_ok=True)
        placeholder = assets / UNAVAILABLE_IMAGE
        placeholder.write_text(UNAVAILABLE_IMAGE_SVG, encoding="utf-8")
        return placeholder

    def link(path: Path | str, base: Path) -> str:
        if isinstance(path, str):
            return path
        return quote(os.path.relpath(path, base).replace("\\", "/"), safe="/")

    for page in sorted(root.rglob("*.md")):
        # MkDocs rewrites Markdown links but not raw HTML, which is resolved
        # against the page's directory URL (page.md is served from page/).
        rendered = page.parent if page.name == "index.md" else page.with_suffix("")

        def markdown_target(match: re.Match[str]) -> str:
            target = attachment_target(match.group("url"))
            if not target or not (match.group("url") or match.group("bang")):
                return match.group(0)
            label = match.group("label")
            image = bool(match.group("bang"))
            path = resolve(target, image, match.group("url"))
            if path is None:
                return f"{label or target[1]} (not available)"
            if image and not label:
                label = target[1]
            title = match.group("title") or ""
            return f"{match.group('bang')}[{label}]({link(path, page.parent)}{title})"

        def html_target(match: re.Match[str]) -> str:
            target = attachment_target(match.group("url"))
            if not target:
                return match.group(0)
            image = match.group("tag").lower() == "img"
            image = image or Path(target[1]).suffix.lower() in IMAGE_SUFFIXES
            path = resolve(target, image, match.group("url"))
            tag = match.group(0)
            start = match.start("url") - match.start()
            end = match.end("url") - match.start()
            if path is None:
                return f'{tag[:start - 6]}title="Attachment not available"{tag[end + 1:]}'
            return f"{tag[:start]}{link(path, rendered)}{tag[end:]}"

        text = page.read_text(encoding="utf-8")
        updated = HTML_TARGET.sub(html_target, MARKDOWN_TARGET.sub(markdown_target, text))
        if updated != text:
            page.write_text(updated, encoding="utf-8")
    return sorted(missing)


def summarize_unavailable(failures: list[dict[str, str]]) -> list[str]:
    """One line per Confluence page holding files the sync could not download."""
    pages: dict[str, list[dict[str, str]]] = {}
    for failure in failures:
        pages.setdefault(failure["page_id"], []).append(failure)
    lines = []
    for page_id, files in sorted(pages.items(), key=lambda item: -len(item[1])):
        site = files[0]["source_url"].split("/download/")[0]
        statuses = "/".join(sorted({f["status"] for f in files}))
        lines.append(
            f"WARNING: {len(files)} file(s) unavailable (HTTP {statuses}): "
            f"{site}/pages/viewpageattachments.action?pageId={page_id}"
        )
    return lines


def anchor_key(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", unquote(text).casefold())


def page_anchors(markdown: str) -> list[str]:
    """Return the anchor IDs MkDocs will generate or preserve for a page."""
    anchors = re.findall(r'<(?:span|a)\s+(?:id|name)="([^"]+)"', markdown)
    seen: set[str] = set()
    for title in re.findall(r"^\s*#{1,6}\s+(.+?)\s*#*\s*$", markdown, re.M):
        title = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", title)
        title = html.unescape(re.sub(r"<[^>]*>|[*`~]|\\", "", title))
        slug = base = toc_slugify(title.strip(), "-")
        count = 0
        while slug in seen:
            count += 1
            slug = f"{base}_{count}"
        seen.add(slug)
        anchors.append(slug)
    return anchors


def fix_cross_references(
    docs: Path, aliases: dict[str, str] | None = None
) -> list[str]:
    """Repair in-page anchors and raw HTML page links.

    Returns the "<page>#<fragment>" entries that have no identifiable target.
    """
    unresolved: list[str] = []
    for page in sorted((docs / "confluence").rglob("*.md")):
        original = text = page.read_text(encoding="utf-8")
        rendered = page.parent if page.name == "index.md" else page.with_suffix("")

        def page_link(match: re.Match[str]) -> str:
            parts = urlsplit(match.group(2))
            target = page.parent / unquote(parts.path)
            if parts.scheme or parts.netloc or target.suffix != ".md" or not target.is_file():
                return match.group(0)
            folder = target.parent if target.name == "index.md" else target.with_suffix("")
            url = quote(os.path.relpath(folder, rendered).replace("\\", "/"), safe="/") + "/"
            fragment = f"#{parts.fragment}" if parts.fragment else ""
            if fragment and target.samefile(page):
                return f"{match.group(1)}{fragment}{match.group(3)}"
            return f"{match.group(1)}{url}{fragment}{match.group(3)}"

        text = re.sub(r'(<a\b[^>]*?\shref=")([^"]+)(")', page_link, text)
        # A link to this page's own section is an in-page anchor.
        text = text.replace('href="./#', 'href="#')
        text = text.replace(f"]({quote(page.name)}#", "](#")

        for broken, target in (aliases or {}).items():
            if broken not in page_anchors(text):
                text = text.replace(f"](#{broken})", f"](#{target})")
                text = text.replace(f'href="#{broken}"', f'href="#{target}"')

        anchors = page_anchors(text)
        fragments = dict.fromkeys(
            a or b for a, b in re.findall(r'\]\(#([^)\s]+)\)|href="#([^"]+)"', text)
        )
        for fragment in fragments:
            if unquote(fragment) in anchors:
                continue
            key = anchor_key(fragment)
            match = next((a for a in anchors if key and anchor_key(a) == key), None)
            if match:
                new = quote(match, safe="-_")
                text = text.replace(f"](#{fragment})", f"](#{new})")
                text = text.replace(f'href="#{fragment}"', f'href="#{new}"')
                continue
            # No heading: anchor the first line that begins with the same words.
            lines = text.split("\n")
            for index, line in enumerate(lines):
                if f"#{fragment}" in line:
                    continue
                visible = anchor_key(html.unescape(re.sub(r"<[^>]*>", "", line)))
                if key and visible.startswith(key):
                    lines[index:index] = [f'<span id="{html.escape(unquote(fragment))}"></span>', ""]
                    text = "\n".join(lines)
                    break
            else:
                unresolved.append(f"{page.relative_to(docs).as_posix()}#{fragment}")

        if text != original:
            page.write_text(text, encoding="utf-8")
    return unresolved


def confluence_page_id(parts) -> str | None:
    page_id = parse_qs(parts.query).get("pageId", [None])[0]
    if page_id:
        return page_id
    match = re.search(r"/pages/(?:[^/]+/)?(\d+)(?:[/?]|$)", parts.path)
    return match.group(1) if match else None


def is_trusted_confluence_host(host: str | None) -> bool:
    return bool(
        host
        and (
            host.casefold().endswith(".atlassian.net")
            or host.casefold() in TRUSTED_CONFLUENCE_HOSTS
        )
    )


def confluence_site_base(parts) -> str:
    origin = f"{parts.scheme}://{parts.netloc}"
    if (parts.hostname or "").casefold().endswith(".atlassian.net"):
        return f"{origin}/wiki"
    for prefix in ("/wiki/", "/confluence/"):
        if parts.path.startswith(prefix):
            return f"{origin}{prefix[:-1]}"
    return origin


def is_confluence_page_url(parts) -> bool:
    if parts.hostname and not is_trusted_confluence_host(parts.hostname):
        return False
    return bool(
        re.search(
            r"/(?:wiki/)?(?:spaces/[^/]+/pages/\d+|pages/viewpage\.action|display/[^/]+(?:/|$))",
            parts.path,
            re.I,
        )
    )


class Confluence:
    def __init__(self, base: str, email: str, token: str):
        self.base = base.rstrip("/")
        self.gateway_bases: dict[str, str] = {}
        self.attachment_download_urls: dict[tuple[str, str], dict[str, str]] = {}
        self.child_order_available = True
        self.s = requests.Session()
        self.s.auth = (email, token)
        self.s.headers["Accept"] = "application/json"

    def _gateway_base(self, site_base: str | None = None) -> str:
        site_base = (site_base or self.base).rstrip("/")
        if site_base in self.gateway_bases:
            return self.gateway_bases[site_base]

        site = site_base[:-5] if site_base.endswith("/wiki") else site_base
        response = requests.get(
            f"{site}/_edge/tenant_info",
            headers={"Accept": "application/json"},
            timeout=30,
        )
        response.raise_for_status()
        cloud_id = response.json().get("cloudId")
        if not cloud_id:
            raise RuntimeError("Could not determine the Confluence cloud ID")

        gateway_base = f"https://api.atlassian.com/ex/confluence/{cloud_id}"
        self.gateway_bases[site_base] = gateway_base
        return gateway_base

    def _request(self, path: str, **kwargs):
        absolute = path.startswith("http")
        url = path if absolute else f"{self.base}{path}"
        r = self.s.get(url, **kwargs)
        if r.status_code in (401, 403, 404):
            if absolute:
                parts = urlsplit(url)
                if not parts.hostname:
                    r.raise_for_status()
                site_base = confluence_site_base(parts)
                gateway_path = parts.path
                if parts.query:
                    gateway_path = f"{gateway_path}?{parts.query}"
            else:
                site_base = self.base
                gateway_path = path
            if (
                site_base.rstrip("/").endswith("/wiki")
                and not gateway_path.startswith("/wiki/")
            ):
                gateway_path = f"/wiki{gateway_path}"
            r = self.s.get(
                f"{self._gateway_base(site_base)}{gateway_path}",
                **kwargs,
            )
        if r.status_code == 401:
            raise requests.HTTPError(
                "Confluence returned 401 Unauthorized. Verify the Atlassian "
                "account email and active API token. Scoped API tokens require "
                "the Atlassian API gateway.",
                response=r,
            )
        r.raise_for_status()
        return r

    def get(self, path: str, **params):
        return self._request(path, params=params, timeout=60)

    def search(self, cql: str, site_base: str | None = None, **params) -> list[dict]:
        """Return every content item matching a CQL query.

        Atlassian returns 410 Gone for the older v1 content listing endpoints.
        """
        site = (site_base or "").rstrip("/")
        path = f"{site}/rest/api/content/search"
        params = {"cql": cql, "limit": 100, **params}
        out: list[dict] = []
        while True:
            data = self.get(path, **params).json()
            out.extend(data["results"])
            # The server may return fewer than the limit, so follow the cursor.
            next_link = data.get("_links", {}).get("next")
            if not next_link:
                return out
            cursor = parse_qs(urlsplit(next_link).query).get("cursor")
            if not cursor or cursor[0] == params.get("cursor"):
                raise RuntimeError(f"Cannot follow Confluence pagination: {next_link}")
            params["cursor"] = cursor[0]

    def page(self, pid: str) -> dict:
        results = self.search(f"id={int(pid)}", expand="body.storage,version,ancestors")
        if not results:
            raise RuntimeError(f"Confluence page {pid} was not found")
        return results[0]

    def children(self, pid: str) -> list[dict]:
        def position(page: dict) -> tuple[bool, int]:
            value = page.get("extensions", {}).get("position")
            return (not isinstance(value, int), value if isinstance(value, int) else 0)

        results = self.search(
            f"parent={int(pid)} and type=page", expand="extensions.position"
        )
        return sorted(results, key=position)

    def child_order(self, pid: str) -> list[str]:
        """Return child page IDs in menu order, or [] if the token cannot list it."""
        if not self.child_order_available:
            return []
        params: dict = {"limit": 250}
        found: list[dict] = []
        try:
            while True:
                data = self.get(f"/api/v2/pages/{int(pid)}/children", **params).json()
                found.extend(data["results"])
                next_link = data.get("_links", {}).get("next")
                cursor = parse_qs(urlsplit(next_link or "").query).get("cursor")
                if not cursor or cursor[0] == params.get("cursor"):
                    break
                params["cursor"] = cursor[0]
        except requests.HTTPError as exc:
            status = exc.response.status_code if exc.response is not None else None
            if status not in (401, 403, 404, 410):
                raise
            if status != 404:
                self.child_order_available = False
                print(
                    f"WARNING: Page order unavailable (HTTP {status}); "
                    "keeping the previous menu order"
                )
            return []
        found.sort(key=lambda page: page.get("childPosition") or 0)
        return [str(page["id"]) for page in found]

    def space_pages(self, space: str) -> list[dict]:
        pages = self.search(
            f'space="{space}" and type=page', expand="body.storage,ancestors"
        )
        # A stable order keeps page addresses the same from one sync to the next.
        return sorted(pages, key=lambda page: int(page["id"]))

    def attachments(self, pid: str, site_base: str | None = None) -> dict[str, str]:
        results = self.search(f"container={int(pid)} and type=attachment", site_base)
        # Search results can omit the download link; the ID endpoint still works.
        return {
            a["title"]: a.get("_links", {}).get("download")
            or f"/rest/api/content/{pid}/child/attachment/{a['id']}/download"
            for a in results
        }

    def attachment_api_download_url(
        self, pid: str, filename: str, site_base: str | None = None
    ) -> str | None:
        site = (site_base or self.base).rstrip("/")
        cache_key = (site, pid)
        if cache_key not in self.attachment_download_urls:
            try:
                results = self.search(
                    f"container={int(pid)} and type=attachment", site
                )
            except requests.HTTPError as exc:
                status = exc.response.status_code if exc.response is not None else None
                if status not in (403, 404, 410):
                    raise
                results = []
            self.attachment_download_urls[cache_key] = {
                safe_attachment_filename(attachment["title"]): (
                    f"{site}/rest/api/content/{pid}/child/attachment/"
                    f"{attachment['id']}/download"
                )
                for attachment in results
            }
        return self.attachment_download_urls[cache_key].get(filename)

    def download(self, rel: str, dest: Path, site_base: str | None = None):
        if site_base and not rel.startswith("http"):
            rel = absolute_attachment_url(rel, site_base)
        r = self._request(rel, timeout=120, stream=True)
        dest.parent.mkdir(parents=True, exist_ok=True)
        with open(dest, "wb") as f:
            shutil.copyfileobj(r.raw, f)


EMOTICONS = {
    "smile": "\U0001F642", "sad": "\U0001F641", "cheeky": "\U0001F61B",
    "laugh": "\U0001F603", "wink": "\U0001F609", "thumbs-up": "\U0001F44D",
    "thumbs-down": "\U0001F44E", "information": "\u2139\ufe0f", "tick": "\u2705",
    "cross": "\u274c", "warning": "\u26a0\ufe0f", "plus": "\u2795",
    "minus": "\u2796", "question": "\u2753", "light-on": "\U0001F4A1",
    "yellow-star": "\u2b50",
}


def render_confluence_elements(soup, child_links: list[tuple[str, str]]) -> None:
    """Render elements Confluence generates at view time."""
    for placeholder in soup.find_all("ac:placeholder"):
        placeholder.decompose()
    for time in soup.find_all("time", attrs={"datetime": True}):
        if not time.get_text(strip=True):
            time.string = time["datetime"]
    for emoticon in soup.find_all("ac:emoticon"):
        symbol = emoticon.get("ac:emoji-fallback") or EMOTICONS.get(
            emoticon.get("ac:name", ""), ""
        )
        # html.parser can nest following content inside a self-closing tag.
        emoticon.insert_before(symbol)
        emoticon.unwrap()
    for tasks in soup.find_all("ac:task-list"):
        items = soup.new_tag("ul")
        for task in tasks.find_all("ac:task", recursive=False):
            status = task.find("ac:task-status")
            done = status and status.get_text(strip=True) == "complete"
            item = soup.new_tag("li")
            item.append("\u2611 " if done else "\u2610 ")
            body = task.find("ac:task-body")
            if body:
                item.extend(list(body.contents))
            items.append(item)
        tasks.replace_with(items)

    headings = soup.find_all(re.compile(r"^h[1-6]$"))
    for macro in soup.find_all("ac:structured-macro", attrs={"ac:name": "toc"}):
        limit = macro.find("ac:parameter", attrs={"ac:name": "maxLevel"})
        limit = limit.get_text(strip=True) if limit else ""
        wanted = [
            h for h in headings
            if int(h.name[1]) <= (int(limit) if limit.isdigit() else 6)
            and h.get_text(strip=True)
        ]
        contents = soup.new_tag("ul")
        for heading in wanted:
            text = heading.get_text(" ", strip=True)
            item = soup.new_tag("li")
            link = soup.new_tag("a", href=f"#{toc_slugify(text, '-')}")
            link.string = text
            item.append(link)
            contents.append(item)
        macro.replace_with(contents) if wanted else macro.decompose()
    for macro in soup.find_all("ac:structured-macro", attrs={"ac:name": "children"}):
        contents = soup.new_tag("ul")
        for title, path in child_links:
            item = soup.new_tag("li")
            link = soup.new_tag("a", href=path)
            link.string = title
            item.append(link)
            contents.append(item)
        macro.replace_with(contents) if child_links else macro.decompose()


def preprocess(
    html: str,
    pid: str,
    atts: dict[str, str],
    page_paths: dict[str, str],
    page_ids: dict[str, str] | None = None,
    attachment_refs: dict[tuple[str, str, str], str] | None = None,
    confluence_base: str | None = None,
    attachment_fallbacks: dict[tuple[str, str, str], str] | None = None,
    child_links: list[tuple[str, str]] | None = None,
):
    """Rewrite Confluence storage-format XML into plain HTML. Returns (soup, files)."""
    soup = BeautifulSoup(html, "html.parser")
    files: dict[str, str] = {}  # filename -> download link
    page_ids = page_ids or {}
    attachment_refs = attachment_refs if attachment_refs is not None else {}
    attachment_fallbacks = (
        attachment_fallbacks if attachment_fallbacks is not None else {}
    )

    def matching_attachment(filename: str) -> str | None:
        filename_key = unquote(filename).casefold()
        for title in atts:
            if title.casefold() == filename_key:
                return title
        for title in atts:
            title_without_query = unquote(title).split("?", 1)[0]
            if Path(title_without_query).name.casefold() == filename_key:
                return title
        return None
    heading_slugs = {
        heading_key(h.get_text(" ", strip=True)): heading_slug(
            h.get_text(" ", strip=True)
        )
        for h in soup.find_all(re.compile(r"^h[1-6]$"))
    }
    table_slugs = {}
    for table in soup.find_all("table"):
        first_row = table.find("tr")
        if not first_row:
            continue
        for header in first_row.find_all(["th", "td"], recursive=False):
            text = header.get_text(" ", strip=True)
            if text:
                table_slugs.setdefault(heading_key(text), heading_slug(text))
        for header in table.find_all(["th", "td"]):
            text = header.get_text(" ", strip=True)
            if text:
                table_slugs.setdefault(heading_key(text), heading_slug(text))
        for text in dict.fromkeys(
            header.get_text(" ", strip=True)
            for header in first_row.find_all(["th", "td"])
        ):
            if text:
                table.insert_before(
                    soup.new_tag("span", id=table_slugs[heading_key(text)])
                )
    service_now_origin = next(
        (
            f"{parts.scheme}://{parts.netloc}"
            for link in soup.find_all("a", href=True)
            if (parts := urlsplit(link["href"])).hostname
            and parts.hostname.endswith("service-now.com")
        ),
        None,
    )

    def find_original_site_base() -> tuple[str, bool]:
        fallback = None
        for link in soup.find_all("a", href=True):
            parts = urlsplit(link["href"])
            host = parts.hostname or ""
            if not is_trusted_confluence_host(host):
                continue
            page_id = confluence_page_id(parts)
            parent_text = link.parent.get_text(" ", strip=True) if link.parent else ""
            if page_id == pid or re.search(r"\boriginal\b", parent_text, re.I):
                return confluence_site_base(parts), True
            if fallback is None and is_confluence_page_url(parts):
                fallback = confluence_site_base(parts)
        return fallback or (confluence_base or ""), False

    source_site_base, source_site_is_explicit = find_original_site_base()

    def resolve_service_now_url(url: str) -> str:
        if (
            service_now_origin
            and urlsplit(url).path.lstrip("/").startswith("sys_attachment.do")
        ):
            return urljoin(f"{service_now_origin}/", url.lstrip("/"))
        return url

    def local_attachment_url(url: str) -> str | None:
        parts = urlsplit(url)
        filename = unquote(Path(parts.path).name)
        asset_match = re.search(r"(?:^|/)assets/(\d+)/([^/]+)$", parts.path)
        if asset_match:
            attachment_page_id = asset_match.group(1)
            attachment_filename = unquote(asset_match.group(2))
            title = (
                matching_attachment(attachment_filename)
                if attachment_page_id == pid
                else None
            )
            if title:
                files[title] = atts[title]
            else:
                site_base = source_site_base
                safe_name = safe_attachment_filename(attachment_filename)
                source_url = (
                    f"{site_base.rstrip('/')}/download/attachments/"
                    f"{attachment_page_id}/{quote(attachment_filename, safe='')}"
                )
                attachment_refs[(site_base, attachment_page_id, safe_name)] = source_url
            return (
                f"../assets/{attachment_page_id}/"
                f"{quote(safe_attachment_filename(attachment_filename), safe='')}"
            )

        attachment_match = re.search(
            r"/download/attachments/(\d+)/(.+)$",
            parts.path,
            re.I,
        )
        if attachment_match:
            attachment_page_id = attachment_match.group(1)
            attachment_filename = unquote(
                attachment_match.group(2).rstrip("/").rsplit("/", 1)[-1]
            )
            # A copy attached to this page also covers files that live on
            # another (possibly restricted) page.
            if attachment_page_id == pid or is_trusted_confluence_host(parts.hostname):
                title = matching_attachment(attachment_filename)
                if title:
                    files[title] = atts[title]
                    return (
                        f"../assets/{pid}/"
                        f"{quote(safe_attachment_filename(title), safe='')}"
                    )
            site_base = (
                confluence_site_base(parts)
                if is_trusted_confluence_host(parts.hostname)
                else (confluence_base or "")
            )
            source_url = url
            original_link_base = next(
                (
                    confluence_site_base(urlsplit(link["href"]))
                    for link in soup.find_all("a", href=True)
                    if is_trusted_confluence_host(
                        urlsplit(link["href"]).hostname
                    )
                    and (
                        confluence_page_id(urlsplit(link["href"])) == pid
                        or re.search(
                            r"\boriginal\b",
                            (
                                link.parent.get_text(" ", strip=True)
                                if link.parent
                                else ""
                            ),
                            re.I,
                        )
                    )
                ),
                "",
            )
            if (
                not is_trusted_confluence_host(parts.hostname)
                and original_link_base
            ):
                site_base = original_link_base
                source_url = (
                    f"{site_base.rstrip('/')}/download/attachments/"
                    f"{attachment_page_id}/{quote(attachment_filename, safe='')}"
                )
            if (
                is_trusted_confluence_host(parts.hostname)
                and source_site_is_explicit
                and (urlsplit(source_site_base).hostname or "").casefold()
                != (parts.hostname or "").casefold()
            ):
                if (parts.hostname or "").casefold() in TRUSTED_CONFLUENCE_HOSTS:
                    site_base = source_site_base
                    source_url = (
                        f"{site_base.rstrip('/')}/download/attachments/"
                        f"{attachment_page_id}/{quote(attachment_filename, safe='')}"
                    )
                else:
                    fallback_url = (
                    f"{source_site_base.rstrip('/')}/download/attachments/"
                    f"{attachment_page_id}/{quote(attachment_filename, safe='')}"
                )
                    if parts.query:
                        fallback_url = f"{fallback_url}?{parts.query}"
                    ref_key = (
                        site_base,
                        attachment_page_id,
                        safe_attachment_filename(attachment_filename),
                    )
                    attachment_fallbacks[ref_key] = fallback_url
            safe_name = safe_attachment_filename(attachment_filename)
            attachment_refs[(site_base, attachment_page_id, safe_name)] = source_url
            return (
                f"../assets/{attachment_page_id}/"
                f"{quote(safe_name, safe='')}"
            )

        title = matching_attachment(filename)
        if title:
            files[title] = atts[title]
            return (
                f"../assets/{pid}/"
                f"{quote(safe_attachment_filename(title), safe='')}"
            )

        sys_id = parse_qs(parts.query).get("sys_id", [None])[0]
        if sys_id:
            matches = [
                title for title in atts
                if re.search(
                    rf"(?:^|[-_]){re.escape(sys_id)}(?:[-_.]|$)",
                    Path(title).stem,
                    re.IGNORECASE,
                )
            ]
            if len(matches) == 1:
                filename = matches[0]
                files[filename] = atts[filename]
                return f"../assets/{pid}/{quote(filename, safe='')}"
        return None

    def local_ri_attachment(att) -> str:
        filename = att.get("ri:filename")
        if not filename:
            return f"../assets/{pid}/attachment"

        page_ref = att.find("ri:page")
        attachment_page_id = (
            page_ref.get("ri:content-id") if page_ref else None
        ) or pid
        safe_name = safe_attachment_filename(filename)
        title = matching_attachment(filename)
        if title:
            files[title] = atts[title]
            attachment_page_id = pid
            safe_name = safe_attachment_filename(title)
        else:
            site_base = source_site_base or (confluence_base or "")
            source_url = (
                f"{site_base.rstrip('/')}/download/attachments/"
                f"{attachment_page_id}/{quote(filename, safe='')}"
            )
            attachment_refs[(site_base, attachment_page_id, safe_name)] = source_url
        return (
            f"../assets/{attachment_page_id}/{quote(safe_name, safe='')}"
        )

    def page_url_title(parts):
        path_parts = [p for p in parts.path.split("/") if p]
        if not path_parts:
            return None
        title = unquote(path_parts[-1]).replace("+", " ").strip()
        title = re.sub(r"\.(md|html)$", "", title, flags=re.I)
        return title or None

    def resolve_page_title(title: str) -> str | None:
        if not title:
            return None
        normalized_title = heading_key(title.replace("+", " "))
        exact = [
            path for label, path in page_paths.items()
            if heading_key(label) == normalized_title
        ]
        if exact:
            return exact[0]
        title_slug = slugify(title)
        for label, path in page_paths.items():
            if slugify(label) == title_slug:
                return path
        return None

    render_confluence_elements(soup, child_links or [])

    # Code blocks
    for m in soup.find_all("ac:structured-macro", attrs={"ac:name": "code"}):
        lang = m.find("ac:parameter", attrs={"ac:name": "language"})
        body = m.find("ac:plain-text-body")
        pre = soup.new_tag("pre")
        code = soup.new_tag("code")
        if lang:
            code["class"] = f"language-{lang.get_text(strip=True)}"
        code.string = body.get_text() if body else ""
        pre.append(code)
        m.replace_with(pre)

    # Panels -> admonition marker paragraphs
    for m in soup.find_all("ac:structured-macro"):
        name = m.get("ac:name")
        if name == "expand":
            title_param = next(
                (
                    p.get_text(" ", strip=True)
                    for p in m.find_all("ac:parameter")
                    if p.get("ac:name") in ("title", None)
                ),
                "Details",
            ) or "Details"
            body = m.find("ac:rich-text-body")
            details = soup.new_tag("details", attrs={"class": "confluence-expand"})
            summary = soup.new_tag("summary")
            summary.string = title_param
            details.append(summary)
            if body:
                for child in list(body.contents):
                    details.append(child.extract())
            m.replace_with(details)
        elif name in ADMONITIONS:
            body = m.find("ac:rich-text-body")
            # The class styles panels that stay as raw HTML inside tables.
            div = soup.new_tag(
                "div",
                attrs={
                    "data-admonition": ADMONITIONS[name],
                    "class": f"admonition {ADMONITIONS[name]}",
                },
            )
            title_param = next(
                (
                    p.get_text(" ", strip=True)
                    for p in m.find_all("ac:parameter")
                    if p.get("ac:name") == "title"
                ),
                "",
            )
            if title_param:
                div["data-title"] = title_param
            if body:
                div.extend(list(body.contents))
            m.replace_with(div)
        elif name == "excerpt" and m.find("ac:rich-text-body"):
            m.replace_with(*list(m.find("ac:rich-text-body").contents))
        elif name == "excerpt":
            m.decompose()
        elif name == "anchor":
            params = m.find_all("ac:parameter")
            anchor = next(
                (p.get_text(strip=True) for p in params if p.get_text(strip=True)),
                None,
            )
            if anchor:
                m.replace_with(soup.new_tag("span", id=anchor))
            else:
                m.decompose()
        else:
            body = m.find("ac:rich-text-body")
            if body:
                m.replace_with(*list(body.contents))
            else:
                m.decompose()

    for heading in soup.find_all(re.compile(r"^h[1-6]$")):
        heading_id = heading.get("id")
        if heading_id:
            heading.insert_before(soup.new_tag("span", id=heading_id))
    for anchor in soup.find_all("a"):
        anchor_id = anchor.get("id") or anchor.get("name")
        if anchor_id:
            anchor.insert_before(soup.new_tag("span", id=anchor_id))

    # Images / attachments
    for im in soup.find_all("ac:image"):
        att = im.find("ri:attachment")
        url = im.find("ri:url")
        img = soup.new_tag("img")
        if att:
            fn = att.get("ri:filename")
            safe_fn = safe_attachment_filename(fn or "attachment")
            img["src"] = local_ri_attachment(att)
            img["alt"] = fn or safe_fn
        elif url:
            image_url = url.get("ri:value", "")
            img["src"] = (
                local_attachment_url(image_url)
                or resolve_service_now_url(image_url)
            )
        for attribute in ("width", "height"):
            value = im.get(f"ac:{attribute}", "")
            if value.isdigit() and attribute == "width":
                img[attribute] = value
        im.replace_with(img)

    # Internal page links
    for link in soup.find_all("ac:link"):
        ref = link.find("ri:page")
        att = link.find("ri:attachment")
        text = link.find("ac:plain-text-link-body") or link.find("ac:link-body")
        label = text.get_text() if text else None
        a = soup.new_tag("a")
        if ref:
            title = ref.get("ri:content-title", "")
            page_id = ref.get("ri:content-id", "")
            target = (
                page_ids.get(page_id)
                or page_paths.get(title)
            )
            if not target:
                if label or title:
                    link.replace_with(label or title)
                else:
                    link.decompose()
                continue
            a["href"] = target
            a.string = label or title
        elif att:
            fn = att.get("ri:filename")
            safe_fn = safe_attachment_filename(fn or "attachment")
            a["href"] = local_ri_attachment(att)
            a.string = label or fn or safe_fn
        elif link.get("ac:anchor"):
            a["href"] = f"#{quote(link['ac:anchor'])}"
            a.string = label or link["ac:anchor"]
        else:
            if label:
                link.replace_with(label)
            else:
                link.decompose()
            continue
        if ref and link.get("ac:anchor"):
            a["href"] = f"{a['href']}#{quote(link['ac:anchor'])}"
        link.replace_with(a)

    # Plain HTML images used by some Confluence exports are not ac:image elements.
    for img in soup.find_all("img", src=True):
        image_url = img["src"]
        local_url = local_attachment_url(image_url)
        if local_url:
            img["src"] = local_url

    for link in soup.find_all("a", href=True):
        href = link.get("href", "")
        source_label = link.find_previous_sibling("strong")
        if (
            source_label
            and source_label.get_text(" ", strip=True).rstrip(":").casefold()
            == "original"
        ):
            link["href"] = "./"
            continue
        resolved_url = local_attachment_url(href)
        if resolved_url is None:
            parts = urlsplit(href)
            if is_confluence_page_url(parts):
                page_id = confluence_page_id(parts)
                if page_id:
                    resolved_url = page_ids.get(page_id)
                if resolved_url and parts.fragment:
                    resolved_url = f"{resolved_url}#{parts.fragment}"
                if resolved_url is None:
                    resolved_url = resolve_page_title(page_url_title(parts))
                if resolved_url is None:
                    link.replace_with(link.get_text(" ", strip=True))
                    continue
        if resolved_url is None:
            resolved_url = resolve_service_now_url(href)
        if resolved_url != href:
            link["href"] = resolved_url
        elif href.startswith("#"):
            if href[1:].casefold().startswith("mcetoc_"):
                target = heading_slugs.get(
                    heading_key(link.get_text(" ", strip=True))
                )
                if target:
                    link["href"] = f"#{quote(target, safe='-')}"
                continue
            target = heading_slugs.get(heading_key(href[1:]))
            if not target:
                target = heading_slugs.get(
                    heading_key(link.get_text(" ", strip=True))
                )
            if not target:
                target = table_slugs.get(heading_key(href[1:]))
            if not target:
                target = table_slugs.get(
                    heading_key(link.get_text(" ", strip=True))
                )
            if target:
                link["href"] = f"#{quote(target, safe='-')}"

    return soup, files


class MD(MarkdownConverter):
    def convert_img(self, el, text, *args, **kw):
        markdown = super().convert_img(el, text, *args, **kw)
        width = el.get("width", "")
        return f'{markdown}{{ width="{width}" }}' if width.isdigit() and markdown.startswith("!") else markdown

    def convert_details(self, el, text, **kw):
        return "\n\n" + str(el) + "\n\n"

    def convert_table(self, el, text, **kw):
        return "\n\n" + str(el) + "\n\n"

    def convert_span(self, el, text, **kw):
        anchor = el.get("id")
        if anchor:
            return f'<span id="{html.escape(str(anchor), quote=True)}"></span>{text}'
        return text

    def convert_div(self, el, text, **kw):
        kind = el.get("data-admonition")
        if not kind:
            return text
        body = "\n".join("    " + l if l else "" for l in text.strip().splitlines())
        title = el.get("data-title")
        title_suffix = f' "{str(title).replace(chr(34), chr(39))}"' if title else ""
        return f"\n\n!!! {kind}{title_suffix}\n{body}\n\n"

    def convert_pre(self, el, text, **kw):
        code = el.find("code")
        lang = ""
        if code and code.get("class"):
            lang = str(code["class"][0] if isinstance(code["class"], list) else code["class"]).replace("language-", "")
        return f"\n\n```{lang}\n{el.get_text().rstrip()}\n```\n\n"


def to_markdown(soup) -> str:
    md = MD(heading_style="ATX", bullets="-").convert_soup(soup)
    md = re.sub(r"\n{3,}", "\n\n", md).strip() + "\n"
    md = restore_attachment_placeholders(md)
    return ensure_fragment_targets(preserve_toc_anchors(md))


def restore_attachment_placeholders(markdown: str) -> str:
    pattern = re.compile(
        r"\*?\[attachment not copied:\s*(?P<name>[^\]]+)\]\*?\s*"
        r"\[open the file\]\((?P<url>[^)\s]+)(?:\s+[^)]*)?\)",
        re.I,
    )
    image_extensions = {".avif", ".bmp", ".gif", ".jpeg", ".jpg", ".png", ".svg", ".webp"}

    def replace(match: re.Match[str]) -> str:
        name = re.sub(r"\\([\\_*`\[\]])", r"\1", match.group("name")).strip()
        link = f"[{name}]({match.group('url')})"
        if Path(name).suffix.casefold() in image_extensions:
            return f"![{name}]({match.group('url')})"
        return link

    return pattern.sub(replace, markdown)


def normalize_markdown_heading_links(markdown: str) -> str:
    lines = markdown.splitlines()
    headings = {}
    for line in lines:
        match = re.match(r"^\s*#{1,6}\s+(.+?)\s*#*\s*$", line)
        if not match:
            continue
        title = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", match.group(1))
        title = re.sub(r"[*`_~]", "", title).strip()
        headings.setdefault(heading_key(title), heading_slug(title))

    link_pattern = re.compile(r"\[([^\]]+)\]\(#([^)]+)\)")
    for index, line in enumerate(lines):
        def normalize_link(match):
            label, fragment = match.groups()
            if fragment.casefold().startswith("mcetoc_"):
                return match.group(0)
            target = headings.get(heading_key(fragment)) or headings.get(
                heading_key(label)
            )
            return f"[{label}](#{quote(target, safe='-')})" if target else match.group(0)

        lines[index] = link_pattern.sub(normalize_link, line)
    return "\n".join(lines).strip() + "\n"


def preserve_toc_anchors(markdown: str) -> str:
    """Keep legacy Confluence TOC fragments attached to their content."""
    markdown = normalize_markdown_heading_links(markdown)
    lines = markdown.splitlines()
    link_pattern = re.compile(r"\[([^\]]+)\]\(#(mcetoc_[^)]+)\)", re.IGNORECASE)
    references = [
        (index, label, anchor)
        for index, line in enumerate(lines)
        for label, anchor in link_pattern.findall(line)
    ]
    if not references:
        return markdown

    existing_ids = set(
        re.findall(r'<span\s+id=["\']([^"\']+)["\']', markdown, re.IGNORECASE)
    )

    def text_key(text: str) -> str:
        text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
        text = re.sub(r"<[^>]*>", "", text)
        return re.sub(r"[^a-z0-9]+", "", html.unescape(text).casefold())

    content_lines = [
        index for index, line in enumerate(lines)
        if not link_pattern.search(line) and line.strip()
    ]
    resolved: dict[int, int] = {}
    for ref_index, (_, label, anchor) in enumerate(references):
        if anchor in existing_ids:
            continue
        key = text_key(label)
        if not key:
            continue

        headings = [
            index for index in content_lines
            if lines[index].lstrip().startswith("#")
            and text_key(lines[index]) == key
        ]
        matches = headings or [
            index for index in content_lines
            if key in text_key(lines[index])
        ]
        if matches:
            resolved[ref_index] = matches[0]

    anchors_before: dict[int, list[str]] = {}
    scheduled_ids = set(existing_ids)
    for ref_index, (_, _, anchor) in enumerate(references):
        if anchor in scheduled_ids:
            continue
        target_index = resolved.get(ref_index)
        if target_index is None:
            target_index = next(
                (resolved[i] for i in range(ref_index + 1, len(references))
                 if i in resolved),
                None,
            )
        if target_index is None:
            target_index = next(
                (resolved[i] for i in range(ref_index - 1, -1, -1)
                 if i in resolved),
                len(lines),
            )

        if target_index < len(lines) and lines[target_index].lstrip().startswith("|"):
            while (
                target_index > 0
                and lines[target_index - 1].lstrip().startswith("|")
            ):
                target_index -= 1
        elif target_index < len(lines) and re.search(
            r"<(?:tr|th|td)\b", lines[target_index], re.IGNORECASE
        ):
            table_start = next(
                (
                    index
                    for index in range(target_index, -1, -1)
                    if re.search(r"<table\b", lines[index], re.IGNORECASE)
                ),
                None,
            )
            if table_start is not None:
                target_index = table_start
        anchors_before.setdefault(target_index, []).append(anchor)
        scheduled_ids.add(anchor)

    output = []
    for index, line in enumerate(lines):
        for anchor in anchors_before.get(index, []):
            output.append(
                f'<span id="{html.escape(anchor, quote=True)}"></span>'
            )
            output.append("")
        output.append(line)
    if len(lines) in anchors_before:
        for anchor in anchors_before[len(lines)]:
            output.extend((
                f'<span id="{html.escape(anchor, quote=True)}"></span>',
                "",
            ))
    return "\n".join(output).strip() + "\n"


def ensure_fragment_targets(markdown: str) -> str:
    lines = markdown.splitlines()
    targets = set(
        re.findall(r'<(?:span|a)\s+(?:id|name)=["\']([^"\']+)', markdown, re.I)
    )
    heading_counts: dict[str, int] = {}
    for line in lines:
        match = re.match(r"^\s*#{1,6}\s+(.+?)\s*#*\s*$", line)
        if match:
            title = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", match.group(1))
            slug = heading_slug(re.sub(r"[*`_~]", "", title).strip())
            count = heading_counts.get(slug, 0)
            targets.add(f"{slug}-{count}" if count else slug)
            heading_counts[slug] = count + 1

    missing = []
    for fragment in re.findall(r"\]\(#([^)]+)\)", markdown):
        decoded = unquote(fragment)
        if decoded not in targets and decoded not in missing:
            missing.append(decoded)
    if not missing:
        return markdown

    anchors = [
        f'<span id="{html.escape(fragment, quote=True)}"></span>'
        for fragment in missing
    ]
    return "\n".join([*anchors, "", *lines]).strip() + "\n"


def collect(cf: Confluence, pid: str, depth=0, parent=None, out=None) -> list[dict]:
    out = [] if out is None else out
    p = cf.page(pid)
    node = {"id": p["id"], "title": p["title"], "parent": parent, "depth": depth,
            "html": p["body"]["storage"]["value"]}
    out.append(node)
    for c in cf.children(pid):
        collect(cf, c["id"], depth + 1, p["id"], out)
    return out


def assign_paths(nodes: list[dict]) -> None:
    """Folder per page that has children: parent/index.md, leaf: name.md."""
    by_id = {n["id"]: n for n in nodes}
    has_kids = {n["parent"] for n in nodes if n["parent"]}
    hierarchies = {}
    for n in nodes:
        parts, cur = [], n
        while cur:
            parts.append(cur)
            cur = by_id.get(cur["parent"])
        hierarchies[n["id"]] = list(reversed(parts))

    max_depth = max((len(parts) for parts in hierarchies.values()), default=1)
    max_segment = min(
        48,
        max(1, (180 - len("confluence/") - len("index.html") - max_depth) // max_depth),
    )
    segments: dict[str, str] = {}
    siblings: dict[str | None, set[str]] = {}
    for n in nodes:
        parent = n["parent"]
        used = siblings.setdefault(parent, set())
        title = slugify(n["title"])
        segment = title[:max_segment].rstrip("-") or "page"
        if segment in used:
            suffix = f"-{n['id']}"
            segment = f"{title[:max(1, max_segment - len(suffix))].rstrip('-')}{suffix}"
        used.add(segment)
        segments[n["id"]] = segment

    for n in nodes:
        parts = [segments[parent["id"]] for parent in hierarchies[n["id"]]]
        n["path"] = "/".join(parts) + (
            "/index.md" if n["id"] in has_kids else ".md"
        )


def nav_ranks(nav: list) -> dict[str, int]:
    """Rank page titles by where they appear in an existing MkDocs menu."""
    ranks: dict[str, int] = {}

    def visit(entries: list) -> None:
        for entry in entries:
            for title, value in entry.items():
                ranks.setdefault(title, len(ranks))
                if isinstance(value, list):
                    visit(value)

    visit(nav)
    return ranks


def order_like_confluence(
    cf: Confluence, nodes: list[dict], previous: dict[str, int] | None = None
) -> list[dict]:
    previous = previous or {}
    by_id = {str(n["id"]): n for n in nodes}
    children: dict[str, list[dict]] = {}
    for node in nodes:
        parent = str(node["parent"]) if node["parent"] is not None else ""
        children.setdefault(parent, []).append(node)

    def last_known(node: dict) -> int:
        return previous.get(node.get("title"), len(previous))

    seen: set[str] = set()
    ordered: list[dict] = []

    def visit(node: dict) -> None:
        pid = str(node["id"])
        if pid in seen:
            return
        seen.add(pid)
        ordered.append(node)
        siblings = sorted(children.get(pid, []), key=last_known)
        if siblings:
            try:
                positions = {child: i for i, child in enumerate(cf.child_order(pid))}
                siblings = sorted(
                    siblings,
                    key=lambda p: positions.get(str(p["id"]), len(positions)),
                )
            except requests.RequestException as exc:
                print(f"WARNING: Unable to fetch child order for {pid}: {exc}")
        for child in siblings:
            visit(child)

    for node in sorted(nodes, key=last_known):
        if not node["parent"] or str(node["parent"]) not in by_id:
            visit(node)
    for node in nodes:
        visit(node)
    return ordered


def build_nav(nodes: list[dict]):
    kids: dict = {}
    for n in nodes:
        kids.setdefault(n["parent"], []).append(n)

    def rec(n):
        c = kids.get(n["id"])
        if not c:
            return {n["title"]: n["path"]}
        return {n["title"]: [{"Overview": n["path"]}] + [rec(k) for k in c]}

    top_ids = {n["id"] for n in nodes}
    return [rec(n) for n in nodes if n["parent"] not in top_ids]


def relpath(src: str, dst: str) -> str:
    return os.path.relpath(dst, os.path.dirname(src)).replace("\\", "/")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", help="YAML with pages: [ids], root_pages: [ids], space: KEY")
    ap.add_argument("--root-page", action="append", default=[], help="page id (with descendants)")
    ap.add_argument("--space", help="migrate every page of this space")
    ap.add_argument("--docs-dir", default="docs")
    ap.add_argument("--mkdocs", default="mkdocs.yml")
    ap.add_argument(
        "--overrides-dir",
        default="attachments",
        help="hand-supplied files, as <page_id>/<filename>, for unavailable attachments",
    )
    ap.add_argument("--clean", action="store_true", help="remove previously migrated pages first")
    a = ap.parse_args()

    if a.config:
        with open(a.config, encoding="utf-8") as f:
            cfg = yaml.safe_load(f) or {}
    else:
        cfg = {}
    roots = [str(x) for x in cfg.get("root_pages", [])] + a.root_page
    space = a.space or cfg.get("space")
    base, email, token = (os.environ.get(k) for k in
                          ("CONFLUENCE_BASE_URL", "CONFLUENCE_EMAIL", "CONFLUENCE_API_TOKEN"))
    if not (base and email and token):
        sys.exit("Set CONFLUENCE_BASE_URL, CONFLUENCE_EMAIL and CONFLUENCE_API_TOKEN")
    cf = Confluence(base, email, token)

    nodes: list[dict] = []
    if space:
        pages = cf.space_pages(space)
        if not pages:
            # An empty result would otherwise publish an empty site.
            sys.exit(f"No pages found in space {space}; keeping existing documentation")
        for p in pages:
            ancestors = p.get("ancestors", [])
            nodes.append({
                "id": p["id"],
                "title": p["title"],
                "parent": ancestors[-1]["id"] if ancestors else None,
                "depth": len(ancestors),
                "html": p["body"]["storage"]["value"],
            })
    if not roots:
        if not space:
            sys.exit("No pages selected: use --root-page, --space or --config")

    for r in roots:
        collect(cf, r, out=nodes)
    seen, uniq = set(), []
    for n in nodes:
        if n["id"] not in seen:
            seen.add(n["id"]); uniq.append(n)
    mk = Path(a.mkdocs)
    conf = yaml.safe_load(mk.read_text(encoding="utf-8")) if mk.exists() else {}
    # Addresses depend only on the pages themselves, never on menu order.
    assign_paths(uniq)
    nodes = order_like_confluence(cf, uniq, nav_ranks(conf.get("nav", [])))
    for n in nodes:
        n["path"] = f"confluence/{n['path']}"

    docs = Path(a.docs_dir)
    if a.clean:
        shutil.rmtree(docs / "confluence", ignore_errors=True)

    title_to_path = {n["title"]: n["path"] for n in nodes}
    downloaded_refs: set[tuple[str, str, str]] = set()
    failed_attachments: list[dict[str, str]] = []

    def safe_download(
        url: str,
        dest: Path,
        page_id: str,
        site_base: str | None = None,
        fallback_url: str | None = None,
    ) -> bool:
        try:
            cf.download(url, dest, site_base)
            return True
        except requests.HTTPError as exc:
            status = exc.response.status_code if exc.response is not None else None
            if status not in (403, 404, 410):
                raise
            if fallback_url:
                try:
                    cf.download(fallback_url, dest)
                    print(
                        f"Recovered attachment {dest.name} on {page_id} "
                        f"from {urlsplit(fallback_url).hostname}"
                    )
                    return True
                except requests.HTTPError as fallback_exc:
                    status = (
                        fallback_exc.response.status_code
                        if fallback_exc.response is not None
                        else None
                    )
                    if status not in (403, 404, 410):
                        raise
            api_url = cf.attachment_api_download_url(page_id, dest.name, site_base)
            if api_url and api_url not in (url, fallback_url):
                try:
                    cf.download(api_url, dest)
                    print(
                        f"Recovered attachment {dest.name} on {page_id} "
                        "through the Confluence attachment API"
                    )
                    return True
                except requests.HTTPError as api_exc:
                    status = (
                        api_exc.response.status_code
                        if api_exc.response is not None
                        else None
                    )
                    if status not in (403, 404, 410):
                        raise
            failed_attachments.append({
                "page_id": page_id,
                "filename": dest.name,
                "source_url": absolute_attachment_url(url, site_base or cf.base),
                "status": str(status),
            })
            return False

    for n in nodes:
        atts = cf.attachments(n["id"])
        links = {t: relpath(n["path"], p) for t, p in title_to_path.items()}
        page_links = {
            target["id"]: relpath(n["path"], target["path"])
            for target in nodes
        }
        attachment_refs: dict[tuple[str, str, str], str] = {}
        attachment_fallbacks: dict[tuple[str, str, str], str] = {}
        soup, _ = preprocess(
            n["html"],
            n["id"],
            atts,
            links,
            page_links,
            attachment_refs,
            cf.base,
            attachment_fallbacks,
            [
                (child["title"], page_links[child["id"]])
                for child in nodes
                if child["parent"] == n["id"]
            ],
        )
        # Download every attachment for the page, not only files explicitly
        # referenced in rendered storage HTML.
        for fn, dl in atts.items():
            if not dl:
                failed_attachments.append({
                    "page_id": n["id"],
                    "filename": fn,
                    "source_url": "",
                    "status": "missing download URL",
                })
                continue
            safe_download(
                dl,
                docs / "confluence" / "assets" / n["id"]
                / safe_attachment_filename(fn),
                n["id"],
            )
        for (site_base, attachment_page_id, filename), url in attachment_refs.items():
            site_base = site_base or cf.base
            source_host = urlsplit(url).hostname
            if source_host and not is_trusted_confluence_host(source_host):
                raise RuntimeError(
                    f"Refusing to fetch Confluence attachment from {source_host}"
                )
            ref_key = (site_base, attachment_page_id, filename)
            if ref_key in downloaded_refs:
                continue
            if safe_download(
                url,
                docs / "confluence" / "assets" / attachment_page_id / filename,
                attachment_page_id,
                site_base,
                attachment_fallbacks.get(ref_key),
            ):
                downloaded_refs.add(ref_key)
        # assets are referenced as ../assets from page dir; fix depth
        md = to_markdown(soup)
        depth = n["path"].count("/") - 1
        md = md.replace("../assets/", "../" * depth + "assets/") if depth else md.replace("../assets/", "assets/")
        out = docs / n["path"]
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(f"# {n['title']}\n\n{md}", encoding="utf-8")
        print(f"migrated: {n['title']} -> {n['path']}")

    sources = {
        f"{f['page_id']}/{f['filename']}": f["source_url"] for f in failed_attachments
    }
    missing = set(localize_attachments(docs, Path(a.overrides_dir), sources))
    known = {f"{f['page_id']}/{f['filename']}" for f in failed_attachments}
    # Addresses found only in page content still belong in the report.
    for key in sorted(missing - known):
        if key in sources:
            page_id, filename = key.split("/", 1)
            failed_attachments.append({
                "page_id": page_id,
                "filename": filename,
                "source_url": html.unescape(sources[key]),
                "status": "not downloaded",
            })
    for line in summarize_unavailable(failed_attachments):
        print(line)
    for anchor in fix_cross_references(docs, cfg.get("anchor_aliases")):
        print(f"WARNING: No target for anchor {anchor}")
    failed_attachments = list({
        (f["page_id"], f["filename"]): f
        for f in failed_attachments
        if f"{f['page_id']}/{f['filename']}" in missing
    }.values())

    report = docs / "confluence" / "migration-attachment-report.json"
    report.parent.mkdir(parents=True, exist_ok=True)
    report.write_text(
        json.dumps({"failed_attachments": failed_attachments}, indent=2),
        encoding="utf-8",
    )
    print(
        f"Attachment failures: {len(failed_attachments)}; report: {report}"
    )

    nav = [{"Home": "index.md"}, {"Confluence Docs": build_nav(nodes)}]
    conf["nav"] = nav
    mk.write_text(yaml.dump(conf, sort_keys=False, allow_unicode=True), encoding="utf-8")
    print(f"Done: {len(nodes)} pages. nav updated in {mk}")


if __name__ == "__main__":
    main()
