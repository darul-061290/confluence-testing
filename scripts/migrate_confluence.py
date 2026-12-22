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
from markdownify import MarkdownConverter

ADMONITIONS = {"info": "info", "note": "note", "warning": "warning", "tip": "tip"}


def slugify(text: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return s or "page"


def heading_slug(text: str) -> str:
    return slugify(re.sub(r"['\u2019]", "", text))


def heading_key(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", unquote(text).casefold()).strip()


class Confluence:
    def __init__(self, base: str, email: str, token: str):
        self.base = base.rstrip("/")
        self.gateway_base: str | None = None
        self.s = requests.Session()
        self.s.auth = (email, token)
        self.s.headers["Accept"] = "application/json"

    def _gateway_base(self) -> str:
        if self.gateway_base:
            return self.gateway_base

        site = self.base[:-5] if self.base.endswith("/wiki") else self.base
        response = requests.get(
            f"{site}/_edge/tenant_info",
            headers={"Accept": "application/json"},
            timeout=30,
        )
        response.raise_for_status()
        cloud_id = response.json().get("cloudId")
        if not cloud_id:
            raise RuntimeError("Could not determine the Confluence cloud ID")

        self.gateway_base = f"https://api.atlassian.com/ex/confluence/{cloud_id}"
        return self.gateway_base

    def _request(self, path: str, **kwargs):
        absolute = path.startswith("http")
        url = path if absolute else f"{self.base}{path}"
        r = self.s.get(url, **kwargs)
        if r.status_code == 401 and not absolute:
            r = self.s.get(f"{self._gateway_base()}{path}", **kwargs)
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

    def page(self, pid: str) -> dict:
        return self.get(
            f"/rest/api/content/{pid}", expand="body.storage,version,ancestors"
        ).json()

    def children(self, pid: str) -> list[dict]:
        out, start = [], 0
        while True:
            d = self.get(
                f"/rest/api/content/{pid}/child/page", limit=100, start=start
            ).json()
            out += d["results"]
            if len(d["results"]) < 100:
                return out
            start += 100

    def space_pages(self, space: str) -> list[dict]:
        out, start = [], 0
        while True:
            results = self.get(
                "/rest/api/content",
                spaceKey=space,
                type="page",
                expand="body.storage,ancestors",
                limit=100,
                start=start,
            ).json()["results"]
            out.extend(results)
            if len(results) < 100:
                return out
            start += len(results)

    def attachments(self, pid: str) -> dict[str, str]:
        out, start = {}, 0
        while True:
            d = self.get(
                f"/rest/api/content/{pid}/child/attachment", limit=100, start=start
            ).json()
            for a in d["results"]:
                out[a["title"]] = a["_links"]["download"]
            if len(d["results"]) < 100:
                return out
            start += 100

    def download(self, rel: str, dest: Path):
        r = self._request(rel, timeout=120, stream=True)
        dest.parent.mkdir(parents=True, exist_ok=True)
        with open(dest, "wb") as f:
            shutil.copyfileobj(r.raw, f)


def preprocess(
    html: str,
    pid: str,
    atts: dict[str, str],
    page_paths: dict[str, str],
    page_ids: dict[str, str] | None = None,
):
    """Rewrite Confluence storage-format XML into plain HTML. Returns (soup, files)."""
    soup = BeautifulSoup(html, "html.parser")
    files: dict[str, str] = {}  # filename -> download link
    page_ids = page_ids or {}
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
        if filename in atts:
            files[filename] = atts[filename]
            return f"../assets/{pid}/{quote(filename, safe='')}"
        attachment_match = re.search(
            r"/download/attachments/(\d+)/([^/?#]+)",
            parts.path,
            re.I,
        )
        if attachment_match:
            attachment_page_id = attachment_match.group(1)
            attachment_filename = unquote(attachment_match.group(2))
            files[attachment_filename] = atts.get(attachment_filename, "")
            return (
                f"../assets/{attachment_page_id}/"
                f"{quote(attachment_filename, safe='')}"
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
        if name in ADMONITIONS:
            body = m.find("ac:rich-text-body")
            div = soup.new_tag("div", attrs={"data-admonition": ADMONITIONS[name]})
            if body:
                div.extend(list(body.contents))
            m.replace_with(div)
        elif name in ("toc", "children", "excerpt"):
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
            if fn:
                files[fn] = atts.get(fn, "")
            img["src"] = f"../assets/{pid}/{quote(fn, safe='')}"
            img["alt"] = fn
        elif url:
            image_url = url.get("ri:value", "")
            img["src"] = (
                local_attachment_url(image_url)
                or resolve_service_now_url(image_url)
            )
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
            a["href"] = (
                page_ids.get(page_id)
                or page_paths.get(title)
                or "#"
            )
            a.string = label or title
        elif att:
            fn = att.get("ri:filename")
            files[fn] = atts.get(fn, "")
            a["href"] = f"../assets/{pid}/{quote(fn, safe='')}"
            a.string = label or fn
        else:
            link.decompose()
            continue
        link.replace_with(a)

    # Plain HTML images used by some Confluence exports are not ac:image elements.
    for img in soup.find_all("img", src=True):
        image_url = img["src"]
        local_url = local_attachment_url(image_url)
        if local_url:
            img["src"] = local_url

    for link in soup.find_all("a", href=True):
        href = link.get("href", "")
        resolved_url = local_attachment_url(href)
        if resolved_url is None:
            parts = urlsplit(href)
            page_id = parse_qs(parts.query).get("pageId", [None])[0]
            if not page_id:
                match = re.search(r"/pages/(?:[^/]+/)?(\d+)(?:[/?]|$)", parts.path)
                if match:
                    page_id = match.group(1)
            if page_id:
                resolved_url = page_ids.get(page_id)
                if resolved_url and parts.fragment:
                    resolved_url = f"{resolved_url}#{parts.fragment}"
            if resolved_url is None:
                resolved_url = resolve_page_title(page_url_title(parts))

        if (
            resolved_url is None
            and urlsplit(href).hostname
            and urlsplit(href).hostname.endswith("atlassian.net")
            and "/wiki/" in urlsplit(href).path
        ):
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
        return f"\n\n!!! {kind}\n{body}\n\n"

    def convert_pre(self, el, text, **kw):
        code = el.find("code")
        lang = ""
        if code and code.get("class"):
            lang = str(code["class"][0] if isinstance(code["class"], list) else code["class"]).replace("language-", "")
        return f"\n\n```{lang}\n{el.get_text().rstrip()}\n```\n\n"


def to_markdown(soup) -> str:
    md = MD(heading_style="ATX", bullets="-").convert_soup(soup)
    md = re.sub(r"\n{3,}", "\n\n", md).strip() + "\n"
    return preserve_toc_anchors(md)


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
        for p in cf.space_pages(space):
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
    nodes = uniq
    assign_paths(nodes)
    for n in nodes:
        n["path"] = f"confluence/{n['path']}"

    docs = Path(a.docs_dir)
    if a.clean:
        shutil.rmtree(docs / "confluence", ignore_errors=True)

    title_to_path = {n["title"]: n["path"] for n in nodes}
    for n in nodes:
        atts = cf.attachments(n["id"])
        links = {t: relpath(n["path"], p) for t, p in title_to_path.items()}
        page_links = {
            target["id"]: relpath(n["path"], target["path"])
            for target in nodes
        }
        soup, files = preprocess(n["html"], n["id"], atts, links, page_links)
        # Download every attachment for the page, not only files explicitly
        # referenced in rendered storage HTML.
        for fn, dl in atts.items():
            if dl:
                cf.download(dl, docs / "confluence" / "assets" / n["id"] / fn)
        # assets are referenced as ../assets from page dir; fix depth
        md = to_markdown(soup)
        depth = n["path"].count("/") - 1
        md = md.replace("../assets/", "../" * depth + "assets/") if depth else md.replace("../assets/", "assets/")
        out = docs / n["path"]
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(f"# {n['title']}\n\n{md}", encoding="utf-8")
        print(f"migrated: {n['title']} -> {n['path']}")

    mk = Path(a.mkdocs)
    conf = yaml.safe_load(mk.read_text(encoding="utf-8")) if mk.exists() else {}
    nav = [{"Home": "index.md"}, {"Confluence Docs": build_nav(nodes)}]
    conf["nav"] = nav
    mk.write_text(yaml.dump(conf, sort_keys=False, allow_unicode=True), encoding="utf-8")
    print(f"Done: {len(nodes)} pages. nav updated in {mk}")


if __name__ == "__main__":
    main()
