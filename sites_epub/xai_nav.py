"""Grok / xAI: the shared documentation host plus the product sites.

xAI reorganised its web properties in December 2026 (lessons §44 / §48):

==========================================  ==========================================
old                                        now
==========================================  ==========================================
``docs.x.ai/**``                           ``docs.grok.com/**`` (301)
``cursor.com/docs/**``                    ``docs.grok.com/build/agents-window/**``
``x.ai/news/<slug>``                      ``grok.com/news/<slug>`` or ``spacexsi.com/news/<slug>``
``x.ai/guides/bot/<slug>``                ``grok.com/guides/bot/<slug>``
``x.ai/product/...``                       ``grok.com/product/...``
``x.ai/help/...``                          ``spacexsi.com/help/...``
==========================================  ==========================================

Two books now share the documentation host: ``build/agents-window/**`` is
Cursor's and the cursor book collects it; everything else is xAI's own. The
split is decided by **URL prefix**, never by the llms.txt section title —
upstream renames those sections often enough that a title-based rule silently
mis-files whole sub-trees (lessons §43.1). The section title is only used to
name the TOC group.

**范围铁律 (product book, not API book).** The open-platform trees are cut out
of the book: ``developers/**`` (API quickstart, REST reference, model API),
``cookbook/**`` (API recipes) and ``console/**`` (billing console). They used
to reach the book through the primary llms index, which has no policy layer of
its own — the policy lives in ``gap_fill.DENY`` and only ever guarded the
second-source pass. Whatever is cut out is reported in the daily report.
"""

from __future__ import annotations

import re
from urllib.parse import urlparse

from bs4 import BeautifulSoup

from .http import fetch_text
from .models import IndexEntry

# ---------------------------------------------------------------- surfaces

#: The documentation index. Titles live here, so it is the primary surface.
DOCS_LLMS = "https://docs.grok.com/llms.txt"

#: The documentation sitemap — the second surface. It lists pages the llms
#: index omits (lessons §17/§20: one surface is never enough).
DOCS_SITEMAP = "https://docs.grok.com/sitemap.xml"

#: The product site sitemap.
GROK_SITEMAP = "https://grok.com/sitemap.xml"

#: The corporate/news host. It carries the older half of the news archive.
SPACEXSI_SITEMAP = "https://spacexsi.com/sitemap.xml"

#: Listing pages that carry articles the sitemaps omit. grok.com's own
#: sitemap lists 34 of the 39 bot guides — the other five (design, legal,
#: product, recruiting, support) are only linked from the hub page.
GROK_GUIDES_HUB = "https://grok.com/guides/bot"
SPACEXSI_NEWS = "https://spacexsi.com/news"

#: Cursor's subtree on the shared documentation host (the cursor book owns it).
CURSOR_PREFIX = "build/agents-window/"

# ------------------------------------------------------------------- policy

#: docs.grok.com top-level page -> TOC group.
DOC_EXACT_GROUPS = {
    "overview": "Overview",
    "build": "Build",
    "grok": "Grok",
    "grok-bot": "Grok Bot",
    "x-subscription": "X Subscription",
}

#: docs.grok.com subtree prefix -> TOC group. Longest match wins.
DOC_GROUPS: tuple[tuple[str, str], ...] = (
    ("grok-bot/", "Grok Bot"),
    ("grok/", "Grok"),
    ("x-subscription/", "X Subscription"),
    ("build/", "Build"),
)

#: Open-platform and account trees — out of the book (范围铁律).
DOC_DENY_EXACT = frozenset({
    "developers",
    "cookbook",
    "console",
    "api",
    "integrations",
    "openapi",
})
DOC_DENY_PREFIX = (
    "developers/",
    "cookbook/",
    "console/",
    "api/",
    ".well-known/",
)

#: News announcements that are not product documentation.
NEWS_DENY = frozenset({
    "api",            # API 公测公告（调 API）
    "government",     # xAI for Government 销售公告
})

LLMS_LINK = re.compile(r"^\s*-\s+\[([^\]]+)\]\(([^)]+)\)")
LOC_RE = re.compile(r"<loc>([^<]+)</loc>")

#: A sitemap **index** lists child sitemaps instead of pages. Upstream switched
#: ``grok.com/sitemap.xml`` to that shape on 2026-12-23: the top level now
#: holds two ``<sitemap>`` entries and none of the pages. Reading only the
#: top-level ``<loc>`` elements therefore found zero product pages, and the
#: whole help centre (157 chapters) plus the product tree (21) silently
#: dropped out of the book while ``fetch`` still reported ``ok:true``
#: (lessons §54).
SITEMAP_INDEX_RE = re.compile(
    r"<sitemap>\s*<loc>\s*([^<\s]+)\s*</loc>\s*</sitemap>", re.I
)


def _path_of(url: str) -> str | None:
    """Path of ``url`` without the ``.md`` twin suffix."""
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https"):
        return None
    path = parsed.path.lstrip("/")
    if path.endswith(".md"):
        path = path[:-3]
    return path or None


def _doc_group(path: str) -> str | None:
    """TOC group for a docs.grok.com path, or None when it is not ours.

    Cursor's subtree returns None so the grok book never absorbs it, and the
    open-platform trees return None because they are not product documentation.
    """
    if path.startswith(CURSOR_PREFIX):
        return None
    if path in DOC_DENY_EXACT or path.startswith(DOC_DENY_PREFIX):
        return None
    if path.endswith((".json", ".xml", ".txt", ".yaml", ".yml")):
        return None
    if path in DOC_EXACT_GROUPS:
        return DOC_EXACT_GROUPS[path]
    for prefix, group in DOC_GROUPS:
        if path.startswith(prefix):
            return group
    return None


def _site_route(path: str) -> tuple[str, str, str] | None:
    """(group, route, kind) for a grok.com / spacexsi.com path.

    The route names are the ones the book used before the move, so unchanged
    pages keep their fingerprint entry and are not downloaded again.
    """
    if path.startswith("/news/"):
        slug = path[len("/news/"):].strip("/")
        if not slug or "/" in slug or slug in NEWS_DENY:
            return None
        return ("News", f"news/{slug}", "blog")
    if path == "/guides/bot":
        return ("Bot Guides", "bot/guides", "doc")
    if path.startswith("/guides/bot/"):
        slug = path[len("/guides/bot/"):].strip("/")
        if not slug:
            return None
        return ("Bot Guides", f"bot-guides/{slug}", "doc")
    if path.startswith("/product/"):
        tail = path[len("/product/"):].strip("/")
        if not tail:
            return None
        if tail == "api" or tail.startswith("api/"):
            # grok.com/product/api/* is the open-platform API product page
            # ("调这个厂商的 API"), which is out of the book per the scope rule.
            return None
        return ("Grok Product", f"product/{tail}", "doc")
    if path.startswith("/help/"):
        tail = path[len("/help/"):].strip("/")
        if not tail:
            return None
        return ("Grok Help Center", f"help/{tail}", "doc")
    return None


def _title_from_path(path: str) -> str:
    slug = path.rstrip("/").rsplit("/", 1)[-1]
    return slug.replace("-", " ").replace("_", " ").strip() or slug


# ------------------------------------------------------------------ parsing


def parse_grok_docs_llms(text: str) -> list[IndexEntry]:
    """xAI's own documentation pages, from the llms index."""
    out: list[IndexEntry] = []
    seen: set[str] = set()
    for line in text.splitlines():
        match = LLMS_LINK.match(line)
        if not match:
            continue
        title = match.group(1).strip()
        url = match.group(2).strip()
        path = _path_of(url)
        if not path:
            continue
        group = _doc_group(path)
        if not group or path in seen:
            continue
        seen.add(path)
        html_url = url[:-3] if url.endswith(".md") else url
        out.append(
            IndexEntry(
                group=group,
                title=title or _title_from_path(path),
                md_url=url if url.endswith(".md") else url + ".md",
                html_url=html_url,
                route=path,
                kind="doc",
            )
        )
    return out


def parse_grok_docs_sitemap(text: str) -> list[IndexEntry]:
    """xAI's own documentation pages, from the sitemap (second surface)."""
    out: list[IndexEntry] = []
    seen: set[str] = set()
    for loc in LOC_RE.findall(text):
        path = _path_of(loc)
        if not path:
            continue
        group = _doc_group(path)
        if not group or path in seen:
            continue
        seen.add(path)
        out.append(
            IndexEntry(
                group=group,
                title=_title_from_path(path),
                md_url=f"https://docs.grok.com/{path}.md",
                html_url=f"https://docs.grok.com/{path}",
                route=path,
                kind="doc",
            )
        )
    return out


def _sitemap_index_children(text: str) -> list[str]:
    """Child sitemap URLs of a ``<sitemapindex>`` document.

    An empty list means the document is a plain ``<urlset>`` and needs no
    expansion.
    """
    if not text or "<sitemapindex" not in text.lower():
        return []
    return SITEMAP_INDEX_RE.findall(text)


def _expand_sitemap(text: str) -> str:
    """The sitemap body, with every child sitemap of an index appended.

    Upstream may serve ``/sitemap.xml`` as a sitemap **index**: a list of
    child sitemaps rather than the pages themselves. A parser that only reads
    the top-level ``<loc>`` elements then sees the child sitemap URLs and no
    pages at all, and the corresponding chapters disappear from the book
    without any error (lessons §54). Fetching the children and appending
    their bodies keeps one code path for both shapes.
    """
    children = _sitemap_index_children(text)
    if not children:
        return text
    parts = [text]
    for child in children:
        try:
            body = fetch_text(child)
        except Exception:
            continue
        if body:
            parts.append(body)
    return "\n".join(parts)


def parse_grok_site(text: str, origin: str) -> list[IndexEntry]:
    """Product-site pages from a sitemap body or a listing page.

    ``origin`` is the host the URLs must belong to, so the news archive can be
    read from both grok.com and spacexsi.com without mixing the two.
    """
    out: list[IndexEntry] = []
    seen: set[str] = set()

    def add(path: str) -> None:
        mapped = _site_route(path)
        if not mapped:
            return
        group, route, kind = mapped
        if route in seen:
            return
        seen.add(route)
        url = f"https://{origin}{path}"
        out.append(
            IndexEntry(
                group=group,
                title=_title_from_path(path),
                # Neither host publishes a .md twin: the article lives in the
                # rendered page, so the HTML page is both sources.
                md_url=url,
                html_url=url,
                route=route,
                kind=kind,
            )
        )

    for loc in LOC_RE.findall(text):
        parsed = urlparse(loc)
        if parsed.netloc != origin:
            continue
        add(parsed.path)

    # A listing page links articles the sitemap may not carry yet. A pure
    # sitemap has no anchors, so it is skipped rather than parsed as HTML. The
    # crawl pipeline hands over the listing *and* the sitemap in one blob, so
    # only a document without any markup is treated as a pure sitemap.
    if "<loc>" in text and "<html" not in text.lower():
        return out
    soup = BeautifulSoup(text, "lxml")
    for anchor in soup.find_all("a", href=True):
        absolute = urlparse(anchor["href"])
        if absolute.netloc and absolute.netloc != origin:
            continue
        add(absolute.path)
    return out


# ----------------------------------------------------------------- assembly


def grok_docs_entries() -> list[IndexEntry]:
    """Every xAI documentation page that belongs in the grok book."""
    entries = parse_grok_docs_llms(fetch_text(DOCS_LLMS))
    known = {e.route for e in entries}
    for entry in parse_grok_docs_sitemap(fetch_text(DOCS_SITEMAP)):
        if entry.route in known:
            continue
        known.add(entry.route)
        entries.append(entry)
    return entries


def grok_site_entries(blog_html: str = "") -> list[IndexEntry]:
    """Every product-site page that belongs in the grok book.

    The news archive is split across two hosts: the newer posts live on
    grok.com, the older half on spacexsi.com. Both are read, and the route
    (``news/<slug>``) is the same for both, so a post keeps its chapter.

    Every sitemap surface is expanded first: ``grok.com/sitemap.xml`` is a
    sitemap **index** since 2026-12-23, and reading only its top-level
    ``<loc>`` elements found no pages at all, which silently emptied the
    help centre and product groups (lessons §54).
    """
    entries = parse_grok_site(_expand_sitemap(blog_html), "grok.com")
    known = {e.route for e in entries}
    for text, origin in (
        (_expand_sitemap(fetch_text(SPACEXSI_SITEMAP)), "spacexsi.com"),
        (_expand_sitemap(fetch_text(SPACEXSI_NEWS)), "spacexsi.com"),
        (_expand_sitemap(fetch_text(GROK_GUIDES_HUB)), "grok.com"),
        (_expand_sitemap(fetch_text(GROK_SITEMAP)), "grok.com"),
    ):
        for entry in parse_grok_site(text, origin):
            if entry.route in known:
                continue
            known.add(entry.route)
            entries.append(entry)
    return entries
