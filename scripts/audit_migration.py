#!/usr/bin/env python3
"""Check migrated Markdown for missing local page and asset targets."""

from __future__ import annotations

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


def main() -> int:
    missing: list[str] = []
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
                resolved = (source.parent / path).resolve()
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
