"""Compile a vendor (docs nav + optional blog last) into one EPUB, incrementally."""

from __future__ import annotations

import json
import re
from pathlib import Path

from urllib.parse import urljoin, urlparse

from .epub_pack import pack_epub
from .fingerprint import content_hash, load_fingerprints, save_fingerprints
from .http import fetch_bytes, fetch_text
from .images import collect_source_image_urls, guess_ext, local_name_for_url
from .mdx import looks_like_runtime_source, merge_explorer_into_html
from .models import CompileResult, FetchResult, IndexEntry, Vendor
from .page import DocPage, extract_page

ROOT = Path(__file__).resolve().parents[1]


def _looks_missing(text: str) -> bool:
    stripped = (text or "").strip()
    if not stripped or len(stripped) < 20:
        return True
    if stripped.lower() in {"not found", "not found."}:
        return True
    return False


#: Vendors whose primary adapter reads a single nav surface and therefore misses
#: whole sub-trees; gap_fill re-enumerates them from sitemap/llms/product pages.
#:
#: grok is deliberately absent: its pages live on two hosts (docs.grok.com for
#: the documentation, grok.com / spacexsi.com for the product site) and the
#: xai adapter reads all of them directly. The old gap_fill sources pointed at
#: docs.x.ai, which now serves the merged index — including Cursor's tree.
GAP_FILL_VENDORS = frozenset({"codex", "cursor", "manus", "zencoder"})


def discover_entries(
    vendor: Vendor,
    *,
    docs_html: str | None = None,
    docs_llms: str | None = None,
    blog_html: str | None = None,
) -> list[IndexEntry]:
    docs: list[IndexEntry] = []
    if vendor.adapter == "codex":
        from .codex_nav import parse_nav_html

        if not docs_html:
            raise ValueError("codex adapter needs docs HTML")
        from .codex_nav import canonicalize, docs_index_paths

        docs = canonicalize(parse_nav_html(docs_html), docs_index_paths(docs_llms or ""))
    elif vendor.adapter == "claude":
        from .claude_nav import parse_llms_txt

        if not docs_llms:
            raise ValueError("claude adapter needs llms.txt")
        docs = parse_llms_txt(docs_llms)
    elif vendor.adapter == "xai":
        # xAI moved its docs to docs.grok.com and merged Cursor's tree into
        # the same host (lessons §44/§48). The adapter reads the new host
        # itself and keeps Cursor's subtree out of this book.
        from .xai_nav import grok_docs_entries

        docs = grok_docs_entries()
    elif vendor.adapter == "kimi":
        from .kimi_nav import parse_kimi_docs

        if not docs_html:
            raise ValueError("kimi adapter needs docs HTML")
        docs = parse_kimi_docs(docs_html)
    elif vendor.adapter == "minimax":
        from .minimax_nav import parse_minimax_docs

        docs = parse_minimax_docs()
    elif vendor.adapter == "tencent":
        from .tencent_nav import parse_tencent_docs

        docs = parse_tencent_docs()
    elif vendor.adapter == "zencoder":
        from .zencoder_nav import parse_zencoder_docs

        docs = parse_zencoder_docs()
    elif vendor.adapter == "zhipu":
        from .zhipu_nav import parse_zhipu_docs

        docs = parse_zhipu_docs()
    elif vendor.adapter == "gemini":
        from .gemini_nav import parse_gemini_docs

        docs = parse_gemini_docs()
    elif vendor.adapter == "muse":
        from .muse_nav import parse_muse_docs

        if not docs_html:
            raise ValueError("muse adapter needs docs HTML")
        docs = parse_muse_docs(docs_html, vendor.docs_url)
    elif vendor.adapter == "cursor":
        # xAI moved Cursor's docs onto docs.grok.com/build/agents-window/**
        # (lessons §44/§48). cursor.com/docs now 308s there, so the old
        # cursor.com llms.txt read the *merged* xAI index and Cursor's own
        # routes disappeared from the book.
        from .cursor_nav import cursor_entries

        docs = cursor_entries()
    else:
        from .generic_nav import parse_docs_html, parse_llms_generic

        if vendor.adapter == "generic_i18n":
            # Locale-prefixed primary tree (help.aliyun.com/zh/lingma,
            # docs.bigmodel.cn/cn): keep the locale, scope to docs_url's path.
            scope = urlparse(vendor.docs_url).path.rstrip("/")
            if docs_llms:
                docs = parse_llms_generic(
                    docs_llms, vendor.docs_url, keep_i18n=True, scope_path=scope
                )
            if not docs and docs_html:
                docs = parse_docs_html(docs_html, vendor.docs_url)
        else:
            if docs_llms:
                docs = parse_llms_generic(docs_llms, vendor.docs_url)
            if not docs and docs_html:
                docs = parse_docs_html(docs_html, vendor.docs_url)
    blog: list[IndexEntry] = []
    if vendor.blog_url and blog_html:
        if vendor.adapter == "kimi":
            from .kimi_nav import parse_kimi_blog

            blog = parse_kimi_blog(blog_html, vendor.blog_url)
        elif vendor.adapter == "gemini":
            from .gemini_nav import parse_gemini_blog

            blog = parse_gemini_blog()
        elif vendor.adapter == "minimax":
            from .minimax_nav import parse_minimax_blog

            blog = parse_minimax_blog(blog_html, vendor.blog_url)
        elif vendor.adapter == "xai":
            # The product site moved from x.ai to grok.com, and the older half
            # of the news archive to spacexsi.com (lessons §44/§48).
            from .xai_nav import grok_site_entries

            blog = grok_site_entries(blog_html)
        elif "claude.com/blog" in vendor.blog_url:
            from .blog_listing import (
                ENGINEERING_BLOG_SITEMAP,
                extract_blog_urls,
            )

            urls = extract_blog_urls(blog_html, base="https://claude.com")
            # The engineering blog lives on claude.dev and is absent from both
            # the claude.com listing and the claude.com sitemap, so it needs its
            # own sitemap as a second enumeration source.
            try:
                from .http import fetch_text as _fetch_text

                urls += extract_blog_urls(
                    _fetch_text(ENGINEERING_BLOG_SITEMAP), base=ENGINEERING_BLOG_SITEMAP
                )
            except Exception:
                pass
            seen_routes: set[str] = set()
            for url in dict.fromkeys(urls):
                slug = url.rstrip("/").rsplit("/", 1)[-1]
                route = f"blog/{slug}"
                # The engineering sitemap and the claude.com listing both link the
                # newest posts, so the union can name one post twice — once per
                # host spelling. Route is the dedupe key, not URL.
                if route in seen_routes:
                    continue
                seen_routes.add(route)
                # Only claude.com serves a .md twin; the claude.dev engineering
                # posts are HTML-only, so pointing md_url at the HTML page avoids
                # a guaranteed 404 fetch per post.
                md_url = url + ".md" if url.startswith("https://claude.com/") else url
                blog.append(
                    IndexEntry(
                        group="Blog",
                        title=slug.replace("-", " "),
                        md_url=md_url,
                        html_url=url,
                        route=f"blog/{slug}",
                        kind="blog",
                    )
                )
        else:
            from .generic_blog import parse_blog_html

            blog = parse_blog_html(blog_html, vendor.blog_url)
    # Second-source pass: pages the primary nav missed (see sites_epub/gap_fill.py).
    if vendor.id in GAP_FILL_VENDORS:
        from .gap_fill import drop_retired, supplement

        taken = {e.route for e in docs} | {e.route for e in blog}
        docs = docs + supplement(vendor.id, taken)
    else:
        from .gap_fill import drop_retired

    docs = drop_retired(vendor.id, docs)
    blog = drop_retired(vendor.id, blog)
    # SKILL.md 不变量：Blog 恒为最后一个大章节。补抓来源（gap_fill）按 URL
    # 字典序产出条目，会把博客页排到中间（zencoder 的 424 条 Blog 全部来自补抓），
    # 这里做一次稳定分组：非 blog 在前、blog 在后，各自保持原有相对顺序。
    entries = list(docs) + list(blog)
    return [e for e in entries if e.kind != "blog"] + [e for e in entries if e.kind == "blog"]


def compile_from_sources(
    entries: list[IndexEntry],
    sources: dict[str, str],
    output: Path,
    *,
    fingerprints: dict[str, str] | None = None,
    image_files: dict[str, Path] | None = None,
    title: str = "Docs",
    author: str = "",
    cover_image: Path | None = None,
    work_dir: Path | None = None,
) -> CompileResult:
    """Shipped incremental entry: skip routes whose content hash is unchanged."""
    prev = fingerprints or {}
    fetched: list[str] = []
    skipped: list[str] = []
    new_fp: dict[str, str] = {}
    pages: list[DocPage] = []
    for entry in entries:
        text = sources.get(entry.route)
        if text is None:
            continue
        digest = content_hash(text)
        new_fp[entry.route] = digest
        if prev.get(entry.route) == digest:
            skipped.append(entry.route)
        else:
            fetched.append(entry.route)
        kind = "html" if text.lstrip().lower().startswith("<!") else "md"
        page = None
        if entry.kind == "blog" and kind == "html":
            try:
                from .blog_article import extract_article
                from .page import DocPage as DP

                art = extract_article(text, url=entry.html_url)
                if art.body_text and len(art.body_text) >= 20:
                    page = DP(
                        title=art.title or entry.title,
                        body_html=art.body_html,
                        body_text=art.body_text,
                        image_urls=art.image_urls,
                        route=entry.route,
                        group=entry.group,
                        url=entry.html_url,
                    )
            except Exception:
                page = None
        if page is None:
            page = extract_page(
                text,
                route=entry.route,
                group=entry.group,
                url=entry.html_url,
                kind=kind,
            )
        page.group = entry.group
        page.route = entry.route
        if (not page.title or page.title == "Untitled") and entry.title:
            page.title = entry.title
        pages.append(page)
    if not pages:
        raise ValueError("no pages to pack")
    imgs = image_files or {}
    if not imgs:
        # map any local sample by url if provided as Path values later
        imgs = {}
        url_to_rel = {}
    else:
        url_to_rel = {url: f"images/{path.name}" for url, path in imgs.items()}
    pack_epub(
        pages,
        output,
        images={f"images/{p.name}": p for p in imgs.values()},
        entries=entries,
        url_to_rel=url_to_rel,
        title=title,
        author=author,
        work_dir=work_dir,
        cover_image=cover_image,
    )
    return CompileResult(
        output=str(output),
        fetched_routes=fetched,
        skipped_routes=skipped,
        fingerprints=new_fp,
        chapters=len(pages),
    )


def _has_image_markup(text: str) -> bool:
    return "![" in text or "<img" in text.lower()


def _html_body_has_content_images(html: str) -> bool:
    """渲染页主容器内有正文图且文本量正常时返回 True。"""
    from bs4 import BeautifulSoup

    try:
        soup = BeautifulSoup(html, "lxml")
    except Exception:
        return False
    body = soup.find("main") or soup.find("article") or soup.body
    if body is None:
        return False
    if len(body.get_text(" ", strip=True)) < 200:
        return False
    for img in body.find_all("img"):
        src = img.get("src") or img.get("data-src")
        if src and not src.startswith(("data:",)):
            return True
        # 懒加载站点常用空 src + CSS 背景图;保守跳过这类页面。
    return False


SCRIPT_RE = re.compile(r"<(script|style|noscript)\b.*?</\1>", re.I | re.S)
CHROME_RE = re.compile(r"<(nav|header|footer)\b[^>]*>.*?</\1>", re.I | re.S)
TAG_RE = re.compile(r"<[^>]+>")
MD_NOISE_RE = re.compile(r"[#*_>`\[\]()!|]|^\s*[-=]{3,}\s*$", re.M)
MD_LINK_TARGET_RE = re.compile(r"\]\([^)]*\)")
ARTICLE_RE = re.compile(r"<(article|main)\b[^>]*>(.*?)</\1>", re.I | re.S)


def _html_text_size(raw: str) -> int:
    """Visible text of the richest article/main block of an HTML page.

    The whole page would count the chrome -- claude's docs page carries 117k
    characters of navigation around an 11k article -- so the comparison would
    always pick the HTML.  The packer makes the same choice of root
    (``page._richest_root``); this is the cheap version of it: drop the
    chrome, then take the largest article/main block, else the whole page.
    """
    body = CHROME_RE.sub(" ", raw)
    best = 0
    for match in ARTICLE_RE.finditer(body):
        chunk = SCRIPT_RE.sub(" ", match.group(2))
        chunk = TAG_RE.sub(" ", chunk)
        size = len(re.sub(r"\s+", " ", chunk).strip())
        best = max(best, size)
    if best:
        return best
    chunk = SCRIPT_RE.sub(" ", body)
    chunk = TAG_RE.sub(" ", chunk)
    return len(re.sub(r"\s+", " ", chunk).strip())


def _md_text_size(raw: str) -> int:
    """Visible text of a markdown source, with link targets removed."""
    text = MD_LINK_TARGET_RE.sub("]", raw)
    text = MD_NOISE_RE.sub(" ", text)
    return len(re.sub(r"\s+", " ", text).strip())


def _text_size(raw: str) -> int:
    """Cheap text size of a source.

    Deliberately *not* the packer's ``extract_page``: that runs pandoc for
    every markdown page (9s for a 17KB document on this machine), and the
    comparison below runs on every fetched route.  Both sides are measured the
    same way, so the ratio stays meaningful.
    """
    if not raw:
        return 0
    if raw.lstrip().lower().startswith("<!"):
        return _html_text_size(raw)
    return _md_text_size(raw)


#: A .md twin is kept only when it carries at least this fraction of the HTML
#: article's body text.  Below it the twin is an abridgement and the live
#: article is the faithful source (issue #2: cursor shipped 2334 of 4850
#: characters, and 6361 of 12908, because the switch condition only looked at
#: *images* and never at *text*).
MD_TWIN_MIN_RATIO = 0.7

#: A .md twin shorter than this share of the vendor's median page is *suspect*
#: and gets compared against the live article.  The comparison costs one extra
#: request, so it must not run on every page: on claude, 26 of 514 pages are
#: below half the median, and those are the ones worth checking.
SUSPECT_RATIO = 0.5


def corpus_median_size(pages_dir: Path, limit: int = 300) -> int:
    """Median text size of the committed pages (0 when the corpus is empty)."""
    sizes: list[int] = []
    for path in sorted(pages_dir.glob("**/*.md"))[:limit]:
        try:
            sizes.append(_text_size(path.read_text(encoding="utf-8", errors="replace")))
        except OSError:
            continue
    if not sizes:
        return 0
    sizes.sort()
    return sizes[len(sizes) // 2]


def _exact_body_length(text: str, url: str) -> int:
    """Body-text length as the packer measures it (pandoc for markdown)."""
    if not text:
        return 0
    kind = "html" if text.lstrip().lower().startswith("<!") else "md"
    try:
        page = extract_page(text, url=url, kind=kind)
    except Exception:
        return 0
    return len((page.body_text or "").strip())


def fetch_source(entry: IndexEntry, *, suspect_below: int = 0) -> str:
    """Prefer readable HTML when the .md twin loses content.

    Three known losses on md twins: (1) Mintlify "View as Markdown" / rel=alternate
    points at MDX runtime source (claude-directory.md is export const + useMemo);
    (2) some markdown exports strip every illustration (codex quickstart renders
    7 screenshots the .md simply omits); (3) some markdown exports are an
    abridgement of the live article and carry less than half its text.
    In all three cases the live HTML article is what the reader sees.

    ``suspect_below`` is the text size under which a .md twin is considered
    suspect and is compared against the live article: the comparison costs one
    extra request, so it must not run on every page.  It is 0 when the vendor
    has no corpus yet, in which case only the classic rules apply.

    The comparison uses ``_text_size`` -- the *article* block of the HTML, not
    the whole page.  Two traps make the packer's own measure wrong here:
    pandoc costs 9s per markdown page, and a responsive layout prints the same
    article twice (cursor's help pages), which doubles the HTML body text and
    makes a faithful twin look abridged.
    """
    md = ""
    try:
        md = fetch_text(entry.md_url)
    except Exception:
        md = ""
    html = ""
    same_url = entry.md_url == entry.html_url
    md_missing = _looks_missing(md)
    runtime = looks_like_runtime_source(md)
    md_size = 0 if md_missing else _text_size(md)
    suspect = suspect_below > 0 and 0 < md_size < suspect_below
    need_html = (
        md_missing
        or runtime
        or not _has_image_markup(md)
        or suspect
    )
    if need_html:
        try:
            # A twin that lives at the same address as the article is the
            # article: fetch it once, and retry once if that attempt failed.
            html = md if (same_url and md) else fetch_text(entry.html_url)
        except Exception:
            html = ""
    if runtime and html and not _looks_missing(html):
        return merge_explorer_into_html(html, md, entry.html_url)
    if not md_missing:
        if html and not _looks_missing(html):
            # 正文量比对(issue #2 根因 1):此前只比「有没有图」,从不比「有多少字」。
            # md 孪生页若是删节版,正文只有 HTML 的 ~48%,却被原样交了出去。
            if suspect:
                html_size = _text_size(html)
                if html_size and html_size > md_size / MD_TWIN_MIN_RATIO:
                    return html
            # md 本身可读但完全没有图:若 HTML 版正文确有插图,保真优先选 HTML。
            if _html_body_has_content_images(html) and not _has_image_markup(md):
                return html
        return md
    return html


def _entry_dict(e: IndexEntry) -> dict:
    return {
        "group": e.group,
        "title": e.title,
        "md_url": e.md_url,
        "html_url": e.html_url,
        "route": e.route,
        "kind": e.kind,
    }


def _entry_from_dict(d: dict) -> IndexEntry:
    return IndexEntry(
        group=d["group"],
        title=d["title"],
        md_url=d["md_url"],
        html_url=d["html_url"],
        route=d["route"],
        kind=d.get("kind") or "doc",
    )


def corpus_dir(vendor: Vendor, root: Path | None = None) -> Path:
    base = Path(root) if root else ROOT
    return base / "vendors" / vendor.id / "corpus"


def _origin(url: str) -> str:
    p = urlparse(url)
    return f"{p.scheme}://{p.netloc}"


MAX_IMAGE_BYTES = 2_500_000


def downscale_image_bytes(data: bytes, *, max_width: int = 1600) -> bytes:
    """把过大位图等比降到 max_width 宽并压回阈值内。

    优先 macOS 自带 sips;不可用(Windows/Linux)时退回 PIL。
    工具都不可用或压缩无效时返回空 bytes,由调用方按「放弃该图」处理。
    """
    import io
    import shutil
    import subprocess
    import tempfile

    sips = shutil.which("sips")
    if sips:
        suffix = ".png"
        for attempt in (max_width, 1100, 800):
            try:
                with tempfile.TemporaryDirectory() as td:
                    src = Path(td) / f"in{suffix}"
                    out = Path(td) / f"out{suffix}"
                    src.write_bytes(data)
                    proc = subprocess.run(
                        [sips, "--resampleWidth", str(attempt), "-Z", str(attempt * 4),
                         "-o", str(out), str(src)],
                        capture_output=True,
                        timeout=30,
                    )
                    if proc.returncode != 0 or not out.is_file():
                        continue
                    shrunk = out.read_bytes()
                    if len(shrunk) < MAX_IMAGE_BYTES:
                        return shrunk
            except Exception:
                continue
        return b""
    try:
        from PIL import Image
    except ImportError:
        return b""
    for attempt in (max_width, 1100, 800):
        try:
            im = Image.open(io.BytesIO(data))
            im.load()
        except Exception:
            return b""
        if im.width > attempt:
            im = im.resize((attempt, round(im.height * attempt / im.width)), Image.LANCZOS)
        buf = io.BytesIO()
        if im.mode in ("RGBA", "LA", "P"):
            im = im.convert("RGBA")
            base = Image.new("RGB", im.size, (255, 255, 255))
            base.paste(im, mask=im.split()[-1])
            im = base
        elif im.mode != "RGB":
            im = im.convert("RGB")
        im.save(buf, "JPEG", quality=80, optimize=True)
        shrunk = buf.getvalue()
        if len(shrunk) < MAX_IMAGE_BYTES:
            return shrunk
    return b""


def ensure_vendor_icon(vendor: Vendor, vdir: Path, docs_html: str = "") -> None:
    dest = vdir / "icon.png"
    if dest.is_file() and dest.stat().st_size > 200:
        return
    candidates: list[str] = []
    if docs_html:
        from bs4 import BeautifulSoup

        soup = BeautifulSoup(docs_html, "lxml")
        for tag in soup.find_all("link"):
            rel = " ".join(tag.get("rel") or []).lower()
            href = tag.get("href") or ""
            if href and "icon" in rel and not href.endswith(".ico"):
                candidates.append(urljoin(vendor.docs_url, href))
    origin = _origin(vendor.docs_url)
    host = urlparse(vendor.docs_url).netloc
    candidates.extend(
        [
            f"{origin}/docs-static/icon-192x192.png",
            f"{origin}/apple-touch-icon.png",
            f"https://www.google.com/s2/favicons?domain={host}&sz=128",
        ]
    )
    for url in candidates:
        try:
            data, _ctype = fetch_bytes(url)
        except Exception:
            continue
        if not data or len(data) < 200 or data[:32].lstrip().lower().startswith(b"<!do"):
            continue
        dest.write_bytes(data)
        return


def fetch_vendor(
    vendor: Vendor,
    *,
    root: Path | None = None,
    workers: int = 12,
    refetch: bool = False,
) -> FetchResult:
    """Local incremental crawl. Writes corpus/ (pages, images, routes). No EPUB."""
    from concurrent.futures import ThreadPoolExecutor, as_completed

    base = Path(root) if root else ROOT
    vdir = base / "vendors" / vendor.id
    vdir.mkdir(parents=True, exist_ok=True)
    corpus = corpus_dir(vendor, base)
    pages_dir = corpus / "pages"
    image_dir = corpus / "images"
    pages_dir.mkdir(parents=True, exist_ok=True)
    image_dir.mkdir(exist_ok=True)
    fp_path = vdir / "fingerprints.json"
    prev = load_fingerprints(fp_path)

    docs_html = fetch_text(vendor.docs_url)
    (corpus / "docs.html").write_text(docs_html, encoding="utf-8")
    docs_llms = ""
    for llms in (
        vendor.docs_url.rstrip("/") + "/llms.txt",
        vendor.docs_url.rsplit("/docs", 1)[0] + "/llms.txt" if "/docs" in vendor.docs_url else "",
        _origin(vendor.docs_url) + "/llms.txt" if vendor.adapter == "generic_i18n" else "",
        "https://code.claude.com/docs/llms.txt" if vendor.adapter == "claude" else "",
        "https://learn.chatgpt.com/llms.txt" if vendor.adapter == "codex" else "",
        "https://docs.grok.com/llms.txt" if vendor.adapter == "xai" else "",
    ):
        if not llms:
            continue
        try:
            docs_llms = fetch_text(llms)
            if docs_llms and not _looks_missing(docs_llms):
                (corpus / "llms.txt").write_text(docs_llms, encoding="utf-8")
                break
        except Exception:
            continue
    blog_html = ""
    if vendor.blog_url:
        try:
            blog_html = fetch_text(vendor.blog_url)
            if "claude.com/blog" in vendor.blog_url:
                from .blog_listing import extract_pagination, listing_page_url

                pag = extract_pagination(blog_html)
                parts = [blog_html]
                if pag.collection_id and pag.total and pag.total > 1:
                    for page in range(2, min(pag.total, 60) + 1):
                        page_url = listing_page_url(
                            page, pag.collection_id, listing=vendor.blog_url.split("?")[0]
                        )
                        parts.append(fetch_text(page_url))
                blog_html = "\n".join(parts)
            if vendor.adapter == "kimi":
                # /blog/<slug> 302s to /en/blog/<slug>; the i18n listing is the
                # canonical blog index, so read it explicitly instead of relying
                # on whatever the root listing happens to embed.
                try:
                    blog_html = blog_html + "\n" + fetch_text("https://www.kimi.com/en/blog")
                except Exception:
                    pass
            if vendor.adapter == "minimax":
                # www.minimax.io/sitemap.xml lists zero blog/news URLs, so the
                # announcements live only on their own listing page.
                try:
                    blog_html = blog_html + "\n" + fetch_text("https://www.minimax.io/news")
                except Exception:
                    pass
            try:
                sitemap = fetch_text(_origin(vendor.blog_url) + "/sitemap.xml")
                if sitemap and "<loc>" in sitemap:
                    blog_html = (blog_html or "") + "\n" + sitemap
            except Exception:
                pass
        except Exception:
            blog_html = blog_html or ""
        if blog_html:
            (corpus / "blog.html").write_text(blog_html, encoding="utf-8")
    ensure_vendor_icon(vendor, vdir, docs_html)

    entries = discover_entries(
        vendor, docs_html=docs_html, docs_llms=docs_llms, blog_html=blog_html
    )
    if not entries:
        raise RuntimeError(f"no routes discovered for {vendor.id}")
    (corpus / "routes.json").write_text(
        json.dumps([_entry_dict(e) for e in entries], indent=2), encoding="utf-8"
    )

    fetched: list[str] = []
    skipped: list[str] = []
    sources: dict[str, str] = {}

    # Pages whose .md twin is far below the vendor's median are the ones that
    # may be abridged copies of the live article; they get compared against it.
    median_size = corpus_median_size(pages_dir)
    suspect_below = int(median_size * SUSPECT_RATIO)

    def load_one(entry: IndexEntry) -> tuple[str, str, bool]:
        dest = pages_dir / f"{entry.route}.md"
        dest.parent.mkdir(parents=True, exist_ok=True)
        cached = dest.read_text(encoding="utf-8", errors="replace") if dest.is_file() else ""
        if not refetch and (
            cached
            and prev.get(entry.route) == content_hash(cached)
            and not _looks_missing(cached)
            and not looks_like_runtime_source(cached)
        ):
            return entry.route, cached, False
        # refetch 绕过指纹缓存,让存量页面吃到新的 fetch_source 判定
        # (如「md 无图回退 HTML」);默认增量模式仍直读缓存。
        text = fetch_source(entry, suspect_below=suspect_below)
        if not text.strip():
            # 空正文 = 源站没给出内容(403 挑战页 / 死链 / 临时故障)。
            # 既有缓存若是好的就保留它,别用空文件覆盖;否则该路由没有正文,
            # 交给上层从路由表里剔掉(0 字节章节会让打包门禁永远红)。
            if cached.strip():
                return entry.route, cached, False
            dest.unlink(missing_ok=True)
            return entry.route, "", True
        dest.write_text(text, encoding="utf-8")
        return entry.route, text, True

    with ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
        futs = [pool.submit(load_one, e) for e in entries]
        for fut in as_completed(futs):
            route, text, did_fetch = fut.result()
            sources[route] = text
            (fetched if did_fetch else skipped).append(route)

    # Routes whose body came back empty (site blocked / Cloudflare challenge /
    # dead URL) are not chapters. A 0-byte page would fail the pack gate with
    # "doc body is empty" on every run, so drop the route instead of shipping
    # an empty chapter.
    empty_routes = [e for e in entries if not (sources.get(e.route) or "").strip()]
    if empty_routes:
        dropped = {e.route for e in empty_routes}
        entries = [e for e in entries if e.route not in dropped]
        for e in empty_routes:
            sources.pop(e.route, None)
        fetched[:] = [r for r in fetched if r not in dropped]
        skipped[:] = [r for r in skipped if r not in dropped]
        for e in empty_routes:
            stale = pages_dir / f"{e.route}.md"
            if stale.is_file() and not stale.read_text(
                encoding="utf-8", errors="replace"
            ).strip():
                stale.unlink()
        (corpus / "routes.json").write_text(
            json.dumps([_entry_dict(e) for e in entries], indent=2), encoding="utf-8"
        )
        print(
            f"{vendor.id}: dropped {len(empty_routes)} route(s) with empty body: "
            + ", ".join(sorted(e.route for e in empty_routes))
        )

    new_fp = {route: content_hash(text) for route, text in sources.items()}
    save_fingerprints(fp_path, new_fp)

    # Images for every route (including skipped pages) so incremental fetch
    # still backfills missing corpus/images.
    urls: list[str] = []
    seen: set[str] = set()
    for entry in entries:
        text = sources.get(entry.route) or ""
        kind = "html" if text.lstrip().lower().startswith("<!") else "md"
        img_list: list[str] = []
        try:
            if entry.kind == "blog" and kind == "html":
                from .blog_article import extract_article

                img_list = extract_article(text, url=entry.html_url).image_urls
            else:
                img_list = extract_page(
                    text, route=entry.route, group=entry.group, url=entry.html_url, kind=kind
                ).image_urls
        except Exception:
            img_list = []
        extra = collect_source_image_urls(text, entry.html_url)
        for item in extra:
            if item not in img_list:
                img_list.append(item)
        for u in img_list:
            if u not in seen:
                seen.add(u)
                urls.append(u)

    image_map: dict[str, str] = {}
    map_path = corpus / "image-map.json"
    if map_path.is_file():
        image_map = json.loads(map_path.read_text(encoding="utf-8"))

    def one_img(url: str) -> tuple[str, str | None]:
        from .images import is_chrome_image

        if is_chrome_image(url):
            return url, None
        name = local_name_for_url(url)
        mapped = image_map.get(url)
        cached = image_dir / mapped if mapped else image_dir / name
        if cached.is_file() and cached.stat().st_size > 0:
            return url, cached.name
        try:
            data, ctype = fetch_bytes(url)
        except Exception:
            return url, None
        if not data:
            return url, None
        if len(data) > 2_500_000:
            # EPUB 全量内嵌:超限大图先降采样压缩,能进阈值的照常入包,
            # 避免「太大被拒」变成书里缺图。
            data = downscale_image_bytes(data)
            if not data or len(data) > 2_500_000:
                return url, None
        if not Path(name).suffix:
            name = name + guess_ext(ctype, url)
        (image_dir / name).write_bytes(data)
        return url, name

    with ThreadPoolExecutor(max_workers=min(12, workers)) as pool:
        futs = [pool.submit(one_img, u) for u in urls]
        for fut in as_completed(futs):
            url, name = fut.result()
            if name:
                image_map[url] = name
    map_path.write_text(json.dumps(image_map, indent=2), encoding="utf-8")

    return FetchResult(
        fetched_routes=sorted(fetched),
        skipped_routes=sorted(skipped),
        fingerprints=new_fp,
        entries=len(entries),
    )


def pack_vendor(
    vendor: Vendor,
    output: Path,
    *,
    root: Path | None = None,
) -> CompileResult:
    """Offline pack from committed corpus. No network."""
    base = Path(root) if root else ROOT
    corpus = corpus_dir(vendor, base)
    routes_path = corpus / "routes.json"
    if not routes_path.is_file():
        raise FileNotFoundError(f"missing corpus for {vendor.id}: {routes_path}")
    entries = [_entry_from_dict(d) for d in json.loads(routes_path.read_text(encoding="utf-8"))]
    pages_dir = corpus / "pages"
    sources: dict[str, str] = {}
    for e in entries:
        p = pages_dir / f"{e.route}.md"
        if p.is_file():
            sources[e.route] = p.read_text(encoding="utf-8", errors="replace")
    image_files: dict[str, Path] = {}
    map_path = corpus / "image-map.json"
    image_dir = corpus / "images"
    if map_path.is_file():
        mapping = json.loads(map_path.read_text(encoding="utf-8"))
        for url, name in mapping.items():
            path = image_dir / name
            if path.is_file():
                image_files[url] = path
    icon = base / vendor.icon
    if not icon.is_file():
        icon = base / "vendors" / vendor.id / "icon.png"
    vdir = base / "vendors" / vendor.id
    prev = load_fingerprints(vdir / "fingerprints.json")
    result = compile_from_sources(
        entries,
        sources,
        output,
        fingerprints=prev,
        image_files=image_files,
        title=vendor.name,
        author=vendor.author,
        cover_image=icon if icon.is_file() else None,
        work_dir=vdir / "work" / "epub-build",
    )
    from .walk import blocking_defects, walk_chapters

    report = walk_chapters(output)
    broken = [c for c in report.chapters if blocking_defects(c.defects)]
    if broken:
        sample = blocking_defects(broken[0].defects)[:3]
        raise RuntimeError(f"broken images or unlinked titles in {vendor.id} epub: {sample}")
    return result


def compile_vendor_live(
    vendor: Vendor,
    output: Path,
    *,
    root: Path | None = None,
    workers: int = 12,
) -> CompileResult:
    """Fetch locally then pack. GitHub Actions should call pack_vendor only."""
    fetch_vendor(vendor, root=root, workers=workers)
    return pack_vendor(vendor, output, root=root)
