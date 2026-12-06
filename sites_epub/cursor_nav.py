"""Cursor vendor: docs that xAI moved onto its own documentation host.

Background (lessons §44 / §48, 2026-12-02 .. 2026-12-07): xAI acquired Cursor
and moved Cursor's documentation onto ``docs.grok.com``:

============================  ==========================================
old entry                     now
============================  ==========================================
``cursor.com/docs``           308 -> ``docs.grok.com/build``
``cursor.com/docs/<slug>``    308 -> ``docs.grok.com/build/agents-window/<slug>``
``cursor.com/llms.txt``       308 -> ``docs.grok.com/llms.txt``
``cursor.com/docs/sitemap.xml`` 308 -> ``docs.grok.com/sitemap.xml``
============================  ==========================================

The content is still there — only the *enumeration* broke. The old cursor
adapter read ``cursor.com/llms.txt``, which now serves the merged xAI index
(``## Grok Build — ...`` sections that belong to Cursor plus ``## API`` /
``## API Reference`` sections that belong to the open platform), so two things
went wrong at once:

* Cursor's own doc routes disappeared — every ``Cursor: *`` group vanished and
  only the blog / workflows / guides survived.
* xAI's adapter swallowed Cursor's pages into the grok book (``Grok Product``
  grew from 7 to 391).

This module re-enumerates Cursor's documentation from the two surfaces that
still describe it:

* ``https://docs.grok.com/build/agents-window/llms.txt`` — Cursor's own
  sub-index (323 links, ``## Agents Window`` / ``## Cloud Agents`` / ...).
* ``https://docs.grok.com/sitemap.xml`` — the second enumeration surface, used
  for pages the llms index omits (lessons §17/§20: one surface is never
  enough).

``build/agents-window/**`` belongs to Cursor; the sibling ``build/**`` subtree
is xAI's own Terminal UI documentation and belongs to the grok book. The two
are disjoint, so the split is unambiguous.

Route names are preserved. Cursor's page tails did not change (``/help/...``,
``/learn/...`` and the rest keep their old paths under the new prefix), so
re-deriving the route from the tail keeps the old route name — which keeps the
fingerprint entry valid and avoids re-fetching 300+ unchanged pages. Only
genuinely new pages are fetched.
"""

from __future__ import annotations

import re
from urllib.parse import urlparse

from .http import fetch_text
from .models import IndexEntry

#: Cursor's subtree on the merged documentation host.
CURSOR_PREFIX = "build/agents-window/"

#: Cursor's own sub-index: the llms file for the Agents Window surface.
CURSOR_LLMS = "https://docs.grok.com/build/agents-window/llms.txt"

#: The merged host's sitemap — Cursor's second enumeration surface.
CURSOR_SITEMAP = "https://docs.grok.com/sitemap.xml"

LLMS_LINK = re.compile(r"^\s*-\s+\[([^\]]+)\]\(([^)]+)\)", re.M)
SITEMAP_LOC = re.compile(r"<loc>([^<]+)</loc>")

#: Cursor's release-notes index. xAI moved the *documentation* to
#: docs.grok.com, but the release notes stayed on cursor.com and are still
#: served there (probed 2026-12-07: /docs/release-notes/ide answers 200 with
#: the full "Cursor IDE release notes" page). The index page links each
#: product's page, so it is the enumeration surface for that sub-tree.
RELEASE_NOTES_INDEX = "https://cursor.com/docs/release-notes"

#: Cursor's own product-site sitemap. The documentation moved to
#: docs.grok.com, but the workflow recipes, the guides and the changelog
#: stayed on cursor.com (probed 2026-12-07: /workflows/autonomous-agents/
#: add-test-coverage and /guides/ai-code-review both answer 200 there).
#: Without this surface those three groups vanish from the book.
CURSOR_SITE_SITEMAP = "https://cursor.com/sitemap.xml"

#: cursor.com paths that stay on cursor.com, as (path prefix, group).
CURSOR_SITE_GROUPS: tuple[tuple[str, str], ...] = (
    ("/workflows/", "Cursor: Workflows"),
    ("/guides/", "Cursor: Guides"),
    ("/changelog", "Cursor: Changelog"),
)

#: The workflow hub is a client-rendered shell with no body of its own; its
#: children carry the content. Same reason as the retired entry in
#: gap_fill.RETIRED — kept here so the route is not re-created.
CURSOR_SITE_SKIP = frozenset({
    "/workflows/autonomous-agents",
})

#: llms.txt section -> the TOC group name Cursor's book used before the move.
#: The old llms.txt (captured in git history at HEAD) had ``## Get Started``,
#: ``## Agent``, ``## Account`` … and the packer turned those into
#: ``Cursor: <section>`` groups.
SECTION_GROUPS = {
    "Agents Window": "Cursor: Agents Window",
    "Cloud Agents": "Cursor: Cloud Agents",
    "Code review": "Cursor: Code review",
    "Origin": "Cursor: Origin",
    "SDK and API": "Cursor: SDK and API",
    "Admin & Ent": "Cursor: Admin & Ent",
    "Models & pricing": "Cursor: Models & pricing",
    "Learn": "Cursor: Learn",
    "Help": "Cursor: Help Center",
}

#: Fallback group for pages that carry no section header.
DEFAULT_GROUP = "Cursor: Docs"


def route_for_tail(tail: str) -> str:
    """Old cursor route name for a path tail below ``build/agents-window/``.

    Cursor's page tails survived the move unchanged, so the old route name is
    recovered from the tail: ``help/...`` and ``learn/...`` keep their own
    namespace, everything else lived under ``docs/``.
    """
    if tail.startswith("help/"):
        return "help/" + tail[len("help/"):]
    if tail.startswith("learn/"):
        return "learn/" + tail[len("learn/"):]
    return "docs/" + tail


def _clean_path(url: str) -> str | None:
    """Path of ``url`` relative to the documentation host, without ``.md``."""
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https"):
        return None
    path = parsed.path.lstrip("/")
    if path.endswith(".md"):
        path = path[:-3]
    return path or None


def _is_cursor_path(path: str) -> bool:
    return path.startswith(CURSOR_PREFIX)


def _route_and_group(path: str, section: str | None) -> tuple[str, str] | None:
    """(route, group) for a cursor path, or None when it is not Cursor's."""
    if path == CURSOR_PREFIX.rstrip("/"):
        # The Agents Window index. The book used to open on cursor.com/docs
        # under the route "docs"; keep that route so the entry page survives.
        return "docs", SECTION_GROUPS.get(section or "", DEFAULT_GROUP)
    if not _is_cursor_path(path):
        return None
    tail = path[len(CURSOR_PREFIX):]
    if not tail:
        return None
    group = SECTION_GROUPS.get(section or "", DEFAULT_GROUP)
    return route_for_tail(tail), group


def parse_cursor_llms(text: str) -> list[IndexEntry]:
    """Cursor's pages from the merged host's ``agents-window`` llms index."""
    out: list[IndexEntry] = []
    seen: set[str] = set()
    section: str | None = None
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("## "):
            section = stripped[3:].strip()
            continue
        if stripped.startswith("# "):
            section = None
            continue
        match = LLMS_LINK.match(line)
        if not match:
            continue
        title = match.group(1).strip()
        url = match.group(2).strip()
        path = _clean_path(url)
        if not path:
            continue
        mapped = _route_and_group(path, section)
        if not mapped:
            continue
        route, group = mapped
        if route in seen:
            continue
        seen.add(route)
        out.append(
            IndexEntry(
                group=group,
                title=title or route.rsplit("/", 1)[-1],
                md_url=url if url.endswith(".md") else url + ".md",
                html_url=url[:-3] if url.endswith(".md") else url,
                route=route,
                kind="doc",
            )
        )
    return out


def parse_cursor_sitemap(text: str) -> list[IndexEntry]:
    """Cursor's pages from the merged host's sitemap (second surface)."""
    out: list[IndexEntry] = []
    seen: set[str] = set()
    for loc in SITEMAP_LOC.findall(text):
        path = _clean_path(loc)
        if not path:
            continue
        mapped = _route_and_group(path, None)
        if not mapped:
            continue
        route, group = mapped
        if route in seen:
            continue
        seen.add(route)
        out.append(
            IndexEntry(
                group=group,
                title=route.rsplit("/", 1)[-1].replace("-", " ").title(),
                md_url=f"https://docs.grok.com/{path}.md",
                html_url=f"https://docs.grok.com/{path}",
                route=route,
                kind="doc",
            )
        )
    return out


def parse_release_notes(html: str) -> list[IndexEntry]:
    """Cursor's release-notes pages, which stayed on cursor.com.

    The index page links each product's release history
    (``/docs/release-notes/ide``, ``.../web`` …). The route names match the
    ones the book used before the move, so their fingerprint entries stay
    valid.
    """
    out: list[IndexEntry] = []
    seen: set[str] = set()
    for href in re.findall(r'href="(/docs/release-notes[^"]*)"', html):
        if href.endswith(".xml"):
            continue
        slug = href[len("/docs/release-notes"):].strip("/")
        route = "docs/release-notes" if not slug else f"docs/release-notes/{slug}"
        if route in seen:
            continue
        seen.add(route)
        url = f"https://cursor.com{route}"
        out.append(
            IndexEntry(
                group="Cursor: Release Notes",
                title=(slug.replace("-", " ").title() if slug else "Release notes"),
                md_url=url + ".md",
                html_url=url,
                route=route,
                kind="doc",
            )
        )
    return out


def parse_cursor_site_sitemap(text: str) -> list[IndexEntry]:
    """Cursor's pages that stayed on cursor.com (workflows, guides, changelog).

    The route names are the ones the book used before the move, so these pages
    keep their fingerprint entry and are not downloaded again.
    """
    out: list[IndexEntry] = []
    seen: set[str] = set()
    for loc in SITEMAP_LOC.findall(text):
        parsed = urlparse(loc)
        if parsed.netloc != "cursor.com":
            continue
        path = parsed.path
        if path in CURSOR_SITE_SKIP:
            continue
        group = None
        for prefix, name in CURSOR_SITE_GROUPS:
            if path.startswith(prefix):
                group = name
                break
        if group is None:
            continue
        route = path.strip("/")
        if not route or route in seen:
            continue
        seen.add(route)
        url = f"https://cursor.com{path}"
        out.append(
            IndexEntry(
                group=group,
                title=route.rsplit("/", 1)[-1].replace("-", " ").title(),
                # cursor.com publishes no .md twin for these pages.
                md_url=url,
                html_url=url,
                route=route,
                kind="doc",
            )
        )
    return out


def cursor_entries() -> list[IndexEntry]:
    """Every Cursor documentation page the live surfaces describe."""
    entries = parse_cursor_llms(fetch_text(CURSOR_LLMS))
    known = {e.route for e in entries}
    for entry in parse_cursor_sitemap(fetch_text(CURSOR_SITEMAP)):
        if entry.route in known:
            continue
        known.add(entry.route)
        entries.append(entry)
    for entry in parse_release_notes(fetch_text(RELEASE_NOTES_INDEX)):
        if entry.route in known:
            continue
        known.add(entry.route)
        entries.append(entry)
    for entry in parse_cursor_site_sitemap(fetch_text(CURSOR_SITE_SITEMAP)):
        if entry.route in known:
            continue
        known.add(entry.route)
        entries.append(entry)
    return entries
