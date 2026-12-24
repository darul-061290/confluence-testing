#!/usr/bin/env python3
"""Check migrated Markdown for missing local page and asset targets."""

from __future__ import annotations

import html
import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


DOCS = Path("docs")
LINK_PATTERN = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+[^)]*)?\)")
HTML_LINK_PATTERN = re.compile(r"""(?:href|src)=["']([^"']+)["']""", re.I)
CONFLUENCE_URL_PATTERN = re.compile(
    r"^https?://[^)\s\]]*(?:atlassian\.net|confluence\.[^/]+)/"
    r"(?:wiki/)?"
    r"(?:spaces/[^/?#]+/pages/\d+|pages/viewpage\.action|display/[^/?#]+(?:/|$))",
    re.I,
)


CONFLUENCE_FILE_PATTERN = re.compile(
    r"^https?://(?:[^/]*\.atlassian\.net|confluence\.analog\.com)/"
    r".*(?:download/|modules/file/icons|plugins/servlet)",
    re.I,
)


def main() -> int:
    missing: list[str] = []
    report = DOCS / "confluence" / "migration-attachment-report.json"
    # Files the sync account cannot download stay on their Confluence address.
    unavailable = {
        failure["source_url"]
        for failure in (
            json.loads(report.read_text(encoding="utf-8"))["failed_attachments"]
            if report.exists() else []
        )
    }
    for source in sorted(DOCS.rglob("*.md")):
        text = source.read_text(encoding="utf-8")
        confluence_targets = [
            target
            for target in LINK_PATTERN.findall(text) + HTML_LINK_PATTERN.findall(text)
            if CONFLUENCE_URL_PATTERN.match(target.strip("<>"))
        ]
        if confluence_targets:
            missing.append(
                f"{source.as_posix()}: contains "
                f"{len(confluence_targets)} Confluence-hosted page link(s)"
            )
        targets = LINK_PATTERN.findall(text) + HTML_LINK_PATTERN.findall(text)
        if any(
            CONFLUENCE_FILE_PATTERN.match(t.strip("<>"))
            and html.unescape(t.strip("<>")) not in unavailable
            for t in targets
        ):
            missing.append(f"{source.as_posix()}: loads files from Confluence")
        # Raw HTML is not rewritten by MkDocs, so its paths are relative
        # to the page's directory URL rather than to the Markdown file.
        html_only = set(HTML_LINK_PATTERN.findall(text)) - set(LINK_PATTERN.findall(text))
        rendered = source.parent if source.name == "index.md" else source.with_suffix("")
        for raw_target in targets:
            target = raw_target.strip("<>")
            if not target or target.startswith(("#", "data:", "mailto:", "tel:", "javascript:")):
                continue
            parts = urlsplit(target)
            if parts.scheme or parts.netloc:
                continue
            path = unquote(parts.path)
            if not path:
                continue
            if path.startswith(("/sys_attachment.do", "/wiki/", "/pages/")):
                continue
            if path.startswith("/"):
                resolved = DOCS / path.lstrip("/")
            else:
                base = rendered if raw_target in html_only else source.parent
                resolved = Path(os.path.normpath(base / path))
                # A directory URL stands for name.md or name/index.md.
                if raw_target in html_only and path.endswith("/"):
                    page = resolved / "index.md"
                    resolved = page if page.exists() else Path(f"{resolved}.md")
            if not resolved.exists():
                missing.append(f"{source.as_posix()}: missing {path}")

    if missing:
        print("Migration link audit failed:")
        for item in sorted(set(missing)):
            print(f"- {item}")
        return 1

    print("Migration link audit passed: all local page and asset links exist.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
