"""Gemini vendor: multi-root docs (six origins) + blog.google, merged into one book.

Sources, discovered by probing each official host (2026-08-31, scope 2):
- ai.google.dev      Gemini API / AI Studio guides  (/gemini-api/*, devsite HTML nav)
- ai.google.dev      Gemini API reference           (/api/*,       devsite HTML nav)
- antigravity.google Antigravity docs incl. agy CLI (llms.txt [title](/docs/*) rows)
- jules.google       Jules docs + changelog         (llms.txt listing real .md files)
- docs.cloud.google.com  Gemini Code Assist         (/gemini/docs/codeassist|code-review/*)
- support.google.com Gemini App help center         (/gemini/answer/*, 88 SSR articles;
     covers the web app, Canvas, Deep Research, Flow and Whisk usage)
- support.google.com NotebookLM help center         (/gemininotebook/answer/*, 24 articles)
- blog.google        Gemini product blog            (en-us sitemap, gemini sections)

Gemini CLI (geminicli.com) and Firebase Studio were dropped 2026-08-31: consumer
Gemini CLI stopped serving AI Pro/Ultra/free accounts on 2026-06-18 (official
transition to Antigravity CLI, binary `agy`), and Firebase Studio is outside the
membership-centered scope. Routes are namespaced per source so same-named paths
from different origins cannot overwrite each other in corpus/pages.
"""

from __future__ import annotations

import re
import time
from urllib.parse import urljoin, urlparse

from bs4 import BeautifulSoup

from .http import fetch_text
from .models import IndexEntry

LLMS_LINK = re.compile(r"^\s*-\s+\[([^\]]+)\]\(([^)]+)\)", re.M)

SKIP_SUFFIX = (
    ".png", ".svg", ".jpg", ".jpeg", ".gif", ".webp", ".ico",
    ".zip", ".pdf", ".json", ".xml", ".yaml", ".yml", ".txt", ".css", ".js",
)

BLOG_SECTIONS = (
    "products-and-platforms/products/gemini/",
    "innovation-and-ai/products/gemini-app/",
    "innovation-and-ai/models-and-research/gemini-models/",
)

# AI Studio got its own site with its own llms.txt (2026-11-04). The devsite nav
# at ai.google.dev/gemini-api/docs stopped listing the AI Studio product pages,
# which silently dropped six live chapters from the book (lessons §17/§20: a
# single enumeration face collapsing loses pages while `fetch` still reports ok).
#
# The llms.txt reshaped itself a second time (2026-12-01): the AI Studio pages
# moved out of the "## Optional" section into their own "## Google AI Studio"
# section and the "Google AI Studio — " title prefix disappeared. The old
# title-prefix filter then matched nothing and 11 live chapters fell out of the
# book. The section heading decides now; the legacy prefix is still accepted so
# an older snapshot of the file keeps working.
AISTUDIO_LLMS = "https://aistudio.google.com/llms.txt"
AISTUDIO_TITLE_PREFIX = "Google AI Studio"
AISTUDIO_SECTION = "Google AI Studio"

BLOG_SITEMAP = "https://blog.google/en-us/sitemap.xml"

# support.google.com renders a global promo banner on every help-centre page
# ("Learn how to manage your Gemini App").  The banner links to a real article,
# but its anchor text is a generic call-to-action, NOT that article's title.
# The landing page's anchors are scanned before the topic pages and the old
# `setdefault` kept whichever text came first, so the banner text won and the
# chapter shipped titled "Learn how" instead of "Use Gemini Apps" (2026-11-27).
#
# Promo anchors now go to a lower-priority tier: they can still contribute a
# route the nav never links, but they never override a real article title.
PROMO_CLASS_RE = re.compile(r"(?:^|[-_ ])(?:notification|info-bar)(?:$|[-_ ])", re.I)


def _in_promo_banner(anchor) -> bool:
    """True when the anchor sits inside a support.google.com promo banner."""
    node = anchor.parent
    for _ in range(6):
        if node is None or getattr(node, "name", None) == "body":
            return False
        classes = node.get("class") or []
        if isinstance(classes, str):
            classes = [classes]
        if any(PROMO_CLASS_RE.search(c) for c in classes):
            return True
        node = node.parent
    return False


def _clean_href(href: str, base: str) -> str | None:
    href = href.split("#", 1)[0].split("?", 1)[0].strip()
    if not href or href.startswith(("mailto:", "javascript:", "tel:")):
        return None
    absolute = urljoin(base, href)
    p = urlparse(absolute)
    if p.scheme not in {"http", "https"}:
        return None
    path = p.path
    if not path or path == "/":
        return None
    if path.lower().endswith(SKIP_SUFFIX):
        return None
    return p.scheme + "://" + p.netloc + path.rstrip("/")


def nav_entries(
    html: str,
    base_url: str,
    keep,
    group: str,
    prefix: str,
    root_title: str,
    strip: str = "",
) -> list[IndexEntry]:
    """Collect in-site links matching `keep`, namespaced under `prefix`.

    `strip` is the site-path prefix removed before namespacing, so
    /gemini-api/docs/quickstart under prefix "gemini-api/" becomes route
    "gemini-api/docs/quickstart" instead of "gemini-api/gemini-api/docs/quickstart".
    """
    soup = BeautifulSoup(html, "lxml")
    seen: set[str] = set()
    out: list[IndexEntry] = []
    for a in soup.find_all("a", href=True):
        clean = _clean_href(a["href"], base_url)
        if not clean:
            continue
        p = urlparse(clean)
        if not keep(p.path):
            continue
        tail = p.path[len(strip) :] if strip and p.path.startswith(strip) else p.path
        route = prefix + tail.strip("/")
        if route in seen:
            continue
        seen.add(route)
        title = " ".join(a.get_text(" ", strip=True).split())
        out.append(
            IndexEntry(
                group=group,
                title=title or route.rsplit("/", 1)[-1].replace("-", " "),
                md_url=clean + ".md",
                html_url=clean,
                route=route,
                kind="doc",
            )
        )
    # The landing page itself is the book's section opener; skip if the
    # sidebar already links it (duplicate URL must not become two chapters).
    root_url = base_url.split("#")[0].split("?")[0]
    if not any(e.html_url.rstrip("/") == root_url.rstrip("/") for e in out):
        out.insert(
            0,
            IndexEntry(
                group=group,
                title=root_title,
                md_url=root_url + ".md",
                html_url=root_url,
                route=prefix.rstrip("/"),
                kind="doc",
            ),
        )
    return out


def help_center_entries(
    landing: str,
    product: str,
    group: str,
    prefix: str,
    fetch_text_fn=None,
) -> list[IndexEntry]:
    """support.google.com help center: flat SSR landing links, expand topics once."""
    # Resolved at call time (not as a default argument) so tests can patch the
    # module-level fetch_text and still drive this function.
    fetch = fetch_text_fn or fetch_text
    html = fetch(landing)
    soup = BeautifulSoup(html, "lxml")
    answers: dict[str, str] = {}
    promo: dict[str, str] = {}
    topics: set[str] = set()
    for a in soup.find_all("a", href=True):
        absu = urljoin(landing, a["href"]).split("#")[0].split("?")[0]
        m = re.search(rf"/{product}/(topic|answer)/[A-Za-z0-9]+", absu)
        if not m:
            continue
        if m.group(1) == "topic":
            topics.add(m.group(0))
        else:
            text = " ".join(a.get_text(" ", strip=True).split())
            # A promo banner link is a real route but its text is a call-to-action.
            if _in_promo_banner(a):
                promo.setdefault(m.group(0), text)
            else:
                answers.setdefault(m.group(0), text)
    for tp in sorted(topics):
        try:
            thtml = fetch(tp)
        except Exception:  # noqa: BLE001
            continue
        for a in BeautifulSoup(thtml, "lxml").find_all("a", href=True):
            absu = urljoin(tp, a["href"]).split("#")[0].split("?")[0]
            m = re.search(rf"/{product}/answer/[A-Za-z0-9]+", absu)
            if m:
                answers.setdefault(
                    m.group(0), " ".join(a.get_text(" ", strip=True).split())
                )
    # Promo titles only fill routes that the nav never linked on its own.
    for path, title in promo.items():
        answers.setdefault(path, title)
    out: list[IndexEntry] = []
    for path, title in sorted(answers.items()):
        clean = f"https://support.google.com{path}"
        out.append(
            IndexEntry(
                group=group,
                title=title or f"article {path.rsplit('/', 1)[-1]}",
                md_url=clean,
                html_url=clean,
                route=prefix + path.rsplit("/", 1)[-1],
                kind="doc",
            )
        )
    return out


def ai_studio_llms_entries(fetch_text_fn) -> list[IndexEntry]:
    """AI Studio product pages from aistudio.google.com/llms.txt.

    Scope rule (SKILL.md 范围铁律): that llms.txt also lists the whole Gemini
    API surface (keys, endpoints, pricing, rate limits, API reference) which is
    OUT of scope for this product-book series. Only the rows that belong to the
    AI Studio section are kept; the API rows live in sibling sections and are
    dropped.

    Two upstream layouts are accepted (see the constants above):
      * "## Google AI Studio" section with plain titles (current, since
        2026-12-01),
      * "## Optional" section with "Google AI Studio — " titles (2026-11-04).

    Routes stay under the historical "gemini-api/docs/<slug>" namespace so the
    chapters keep their corpus file identity across the site's move (only the
    URL changes, the route/group do not — lessons §16).
    """
    text = fetch_text_fn(AISTUDIO_LLMS)
    out: list[IndexEntry] = []
    seen: set[str] = set()
    section = ""
    for line in text.splitlines():
        heading = re.match(r"^##\s+(.*\S)\s*$", line)
        if heading:
            section = heading.group(1).strip()
            continue
        link = LLMS_LINK.match(line)
        if not link:
            continue
        title = link.group(1).strip()
        href = link.group(2)
        legacy = title.startswith(AISTUDIO_TITLE_PREFIX)
        if not legacy and section.casefold() != AISTUDIO_SECTION.casefold():
            continue
        clean = _clean_href(href, AISTUDIO_LLMS)
        if not clean:
            continue
        p = urlparse(clean)
        if p.netloc != "aistudio.google.com" or not p.path.startswith("/docs/"):
            continue
        slug = re.sub(r"\.md$", "", p.path[len("/docs/"):]).strip("/")
        if not slug or slug in seen:
            continue
        seen.add(slug)
        if legacy:
            title = title[len(AISTUDIO_TITLE_PREFIX):].lstrip("—- ").strip()
        out.append(
            IndexEntry(
                group="AI Studio",
                title=title or slug,
                md_url=clean,
                html_url=re.sub(r"\.md$", "", clean),
                route="gemini-api/docs/" + slug,
                kind="doc",
            )
        )
    return out


def parse_gemini_docs() -> list[IndexEntry]:
    docs: list[IndexEntry] = []

    def fetch(url: str) -> str:
        # support.google.com rate-limits bursts with 429 even after http.py's
        # own retries, which would abort the whole six-root vendor on one
        # help-centre root. Back off and retry here, then let it raise: a root
        # that stays unreachable must fail the vendor loudly rather than
        # silently dropping its routes out of routes.json.
        last: Exception | None = None
        for delay in (0, 20, 60):
            if delay:
                time.sleep(delay)
            try:
                return fetch_text(url)
            except Exception as exc:
                last = exc
                if "429" not in str(exc):
                    raise
        raise last  # type: ignore[misc]

    # 1. AI Studio product pages (ai.google.dev devsite nav). Scope rule
    #    (SKILL.md 范围铁律): product pages only — Gemini API usage docs
    #    (api keys, endpoints, models, pricing) and the API reference are
    #    OUT of scope for this product-book series.
    html = fetch("https://ai.google.dev/gemini-api/docs")
    docs += nav_entries(
        html,
        "https://ai.google.dev/gemini-api/docs",
        lambda p: "/aistudio" in p or "/ai-studio" in p,
        "AI Studio",
        "gemini-api/",
        "AI Studio",
        strip="/gemini-api",
    )
    # 1b. AI Studio product pages from their new home. Two enumeration faces
    #     are unioned (devsite nav + aistudio llms.txt) so neither collapse can
    #     silently drop chapters again (lessons §17/§20).
    docs += ai_studio_llms_entries(fetch)
    # 2. Antigravity incl. the agy CLI (llms.txt; keep only the /docs/ section)
    text = fetch("https://antigravity.google/llms.txt")
    seen: set[str] = set()
    for title, href in LLMS_LINK.findall(text):
        clean = _clean_href(href, "https://antigravity.google/llms.txt")
        if not clean:
            continue
        p = urlparse(clean)
        if not p.netloc.endswith("antigravity.google") or not p.path.startswith("/docs/"):
            continue
        route = "antigravity/" + p.path[len("/docs/") :].strip("/")
        if route in seen:
            continue
        seen.add(route)
        docs.append(
            IndexEntry(
                group="Antigravity",
                title=title.strip(),
                md_url=clean + ".md",
                html_url=clean,
                route=route,
                kind="doc",
            )
        )
    # 4. Jules (llms.txt lists real .md files)
    text = fetch("https://jules.google/docs/llms.txt")
    seen = set()
    for title, href in LLMS_LINK.findall(text):
        clean = _clean_href(href, "https://jules.google/docs/llms.txt")
        if not clean:
            continue
        p = urlparse(clean)
        if not p.netloc.endswith("jules.google"):
            continue
        tail = re.sub(r"\.md$", "", p.path.strip("/"))
        if tail.startswith("docs/"):
            tail = tail[len("docs/") :]
        route = "jules/" + tail
        if route in seen:
            continue
        seen.add(route)
        docs.append(
            IndexEntry(
                group="Jules",
                title=title.strip(),
                md_url=clean,
                html_url=re.sub(r"\.md$", "", clean),
                route=route,
                kind="doc",
            )
        )
    # 5. Gemini Code Assist (cloud docs platform; consumer IDE access stopped
    #    2026-06-18 but the Standard/Enterprise product line is still documented)
    html = fetch("https://docs.cloud.google.com/gemini/docs/codeassist/overview")
    docs += nav_entries(
        html,
        "https://docs.cloud.google.com/gemini/docs/codeassist/overview",
        lambda p: p.startswith(("/gemini/docs/codeassist/", "/gemini/docs/code-review/")),
        "Gemini Code Assist",
        "code-assist/",
        "Gemini Code Assist",
        strip="/gemini/docs",
    )
    # 6. Gemini App help center — web app, Canvas, Deep Research, Flow, Whisk
    docs += help_center_entries(
        "https://support.google.com/gemini/", "gemini", "Gemini App Help", "gemini-app/"
    )
    # 7. NotebookLM help center (renamed Gemini Notebook; support path gemininotebook)
    docs += help_center_entries(
        "https://support.google.com/notebooklm/",
        "gemininotebook",
        "NotebookLM Help",
        "notebooklm/",
    )
    # Two enumeration faces can now yield the same route; keep the first.
    deduped: list[IndexEntry] = []
    seen_routes: set[str] = set()
    for entry in docs:
        if entry.route in seen_routes:
            continue
        seen_routes.add(entry.route)
        deduped.append(entry)
    return deduped


def parse_gemini_blog() -> list[IndexEntry]:
    """blog.google Gemini sections from the en-us sitemap; Blog is the last TOC parent."""
    sitemap = fetch_text(BLOG_SITEMAP)
    out: list[IndexEntry] = []
    seen: set[str] = set()
    for loc in re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", sitemap, flags=re.I):
        p = urlparse(loc)
        path = p.path.rstrip("/")
        if not any(f"/{section}" in path + "/" for section in BLOG_SECTIONS):
            continue
        route = "blog/" + path.strip("/")
        if route in seen:
            continue
        seen.add(route)
        title = path.rsplit("/", 1)[-1].replace("-", " ")
        # blog.google serves every article only at the trailing-slash form;
        # the slash-less spelling 308s there (verified across all Gemini
        # sections 2026-10-09). The sitemap emits both spellings.
        canonical = f"https://blog.google{path}/"
        out.append(
            IndexEntry(
                group="Blog",
                title=title,
                md_url=canonical,
                html_url=canonical,
                route=route,
                kind="blog",
            )
        )
    return out
