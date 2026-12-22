#!/usr/bin/env python3
"""Scope + structure gate for the daily sites-epub refresh.

Checks, per vendor:
  1. route count vs HEAD (silent shrinkage detection, lessons §17/§20)
  2. Blog group must be the last TOC parent (SKILL.md scope rule)
  3. newly added routes that look like open-platform API docs (scope rule:
     "product book, not API book")
  4. zero-byte corpus pages (lessons §21)

Usage: scope_gate.py [vendor_id ...]
"""
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]

API_ROUTE_PAT = re.compile(
    r"(api[-_]?reference|api[-_]?docs|/api/|openapi|platform[-_]?api|"
    r"developer[-_]?api|api[-_]?platform|rest[-_]?api|api[-_]?quickstart)",
    re.I,
)
BLOG_WORD = re.compile(r"blog|news|resource|article|公告|博客|新闻", re.I)

#: Routes deliberately dropped from the book, each after a live check.
#:
#: The shrinkage check exists because a shrinking book usually means a page was
#: lost without anyone deciding so (lessons §29: minimax lost its whole "MiniMax
#: Code" group because the product changed domain and the seed URL was never
#: updated). But some removals ARE decisions, and a gate that cannot tell the
#: two apart blocks the whole refresh for a non-defect.
#:
#: So each reviewed removal is written down here with its evidence. An
#: unreviewed removal still fails the gate; a reviewed one is reported and
#: accepted. Nothing here is a guess — each entry was probed live first.
#:
#: Format: vendor id -> {route: why it left the book}.
REVIEWED_REMOVALS: dict[str, dict[str, str]] = {
    "kimi": {
        # Both are client-rendered shells that never carried a document body:
        # the corpus page fetched on 2026-11-25 holds 116KB/169KB of markup but
        # only 75/124 characters of text, and that text is site chrome
        # ("新建会话 / 我的 Kimi / 插件 / 定时任务 / 灵感库"). Live probe on
        # 2026-11-26 returns 200 with the same shell (text_size 35/27, under
        # the 40-char stub threshold). Kimi's own sitemap omits them, the
        # homepage no longer links them, and no product hub does either — the
        # adapter's comment says the homepage anchors used to keep them. So the
        # book loses two empty chapters, not two pages of documentation.
        "inspiration": "client-rendered shell, no body text (75 chars in HEAD corpus, 35 live); unlinked by the site",
        "make3d": "client-rendered shell, no body text (124 chars in HEAD corpus, 27 live); unlinked by the site",
        # https://www.kimi.com/academy/sre-incident-agent — probed 2026-12-17.
        # Kimi's /academy hub is the enumeration surface for these tutorials
        # (lessons §17), and the hub still links EVERY sibling tutorial
        # (game-advisor-agent, mini-game-studio, financial-modeling-agent,
        # hk-ipo-scan-agent, and the newly added kimi-build-mobile-apps all
        # appear once in the hub payload) but this one appears ZERO times —
        # upstream unlinked it. The article URL itself is a SPA catch-all:
        # /academy/sre-incident-agent and /academy/this-page-does-not-exist
        # both redirect to /academy/ and return the byte-identical index
        # (3302 chars of text), so there is no individual article left to
        # fetch. Unlike the 11 academy tutorials that came BACK on 2026-12-16,
        # this one is no longer published.
        "academy/sre-incident-agent": "upstream unlinked it from the /academy hub (the hub still lists every sibling tutorial but not this one) and the URL is an SPA catch-all that serves the academy index, so the article is no longer published",
        # NOTE (2026-12-16): the 11 /academy/* tutorials that were registered
        # here on 2026-12-08 are BACK in the book — upstream re-published them
        # (the /academy hub crawl surfaces all 11 again; kimi's academy group
        # went 16 -> 27 routes), and live probes on 2026-12-16 show each of
        # them serving a real article again, not the 2026-12-08 soft-404 to the
        # academy index:
        #   mini-game-studio            200  729277b  "AI 小游戏制作与运营智能体设计：定时交接与三个人工审核关卡配置指南"
        #   game-advisor-agent          200  464670b  "游戏顾问智能体设计：两类数据、防剧透策略与搭建指南"
        #   hk-ipo-scan-agent           200  407867b  "港股 IPO 扫描智能体设计：每周监测新增申请与 A/H 股对比"
        #   financial-modeling-agent    200  408172b  "财务建模智能体设计：从数据获取到估值的标准流程与搭建指南"
        # So the 2026-12-08 entries were deleted: they recorded a retirement
        # that upstream has since undone, and keeping them would record a
        # falsehood. The two entries above (inspiration / make3d) are still
        # valid — both remain absent from the book.
    },
    "zhipu": {
        # https://zcode.z.ai/cn/docs/repo-wiki — dropped from the ZCode docs nav
        # (zhipu_nav.py enumerates the links on /cn/docs/welcome, and the link is
        # gone). Live probe on 2026-11-26 answers 404, but so does a random
        # non-existent path (zcode.z.ai is a soft-404 SPA), so the page is
        # unreachable rather than moved: no other URL in the nav points at a
        # replacement. zcode-workflow and zcode-computer-use replaced it.
        "zcode-repo-wiki": "unlinked from the ZCode docs nav; unreachable upstream (soft-404 SPA)",
    },
    "claude": {
        # https://claude.com/blog/how-anthropics-marketing-operations-team-uses-claude-cowork-to-automate-reporting-and-campaign-builds
        # — upstream renamed the post and moved the whole blog under
        # /resources/articles/. The old URL still answers 308 and lands on the
        # SAME article at its new slug (verified 2026-12-01:
        # claude.com/blog/<old> -> 308 -> claude.com/resources/articles/
        # how-anthropics-marketing-operations-team-uses-claude-to-automate-
        # reporting-and-campaign-builds, 200). The chapter is not lost, it is
        # the same post under the new slug, so the book keeps one route for it.
        "blog/how-anthropics-marketing-operations-team-uses-claude-cowork-to-automate-reporting-and-campaign-builds": "upstream renamed the post and moved the blog under /resources/articles/; old URL 308s to the same article at its new slug",
        # https://code.claude.com/docs/en/slack — "Claude Code in Slack". The page
        # still answers 200 (probed 2026-12-03, both /docs/en/slack and
        # /docs/en/slack.md), so this is NOT a dead link and NOT an enumeration
        # break -- but the product itself was retired: the page body now opens
        # with "The earlier Claude Code in Slack is retired. In a workspace that
        # isn't connected to Claude Tag, @Claude replies that the CMI isn't set
        # up for Claude Tag", and upstream dropped the entry from its own index.
        # In code.claude.com/docs/llms.txt line 41 was
        # "[Claude Code in Slack](.../slack.md)" and is now
        # "[Claude Tag](.../claude-tag.md)". The successor is already in the book
        # as route "claude-tag" (its .md twin 307s to claude.com/docs/claude-tag),
        # so the topic keeps its chapter and the retired notice does not need a
        # second one.
        "slack": "product retired upstream and dropped from the docs index; page still 200 but is now only a migration notice pointing at Claude Tag, which is already in the book",
        # https://code.claude.com/docs/en/communications-kit — "Communications
        # kit" (Administration group). Probed 2026-12-16: the route is gone
        # from BOTH docs surfaces — code.claude.com/docs/llms.txt has never
        # listed it, and the current docs nav payload (corpus/docs.html)
        # carries 0 occurrences of "communications-kit" or "Communications";
        # code.claude.com/sitemap.xml (3.0MB) lists 0 matches either. The old
        # URL still answers 200, but it no longer serves the docs page: it
        # 308-redirects to a different host, the Help Center article
        # https://support.claude.com/en/articles/14555877-claude-code-communications-kit
        # (353261 bytes). So the content was MOVED OFF the docs site, not
        # deleted, and the book's docs adapter enumerates code.claude.com/docs
        # only — the Help Center host is a separate site. There is no
        # replacement route in the book either: no other claude route matches
        # "commun*". Unlike the coze CozeLoop case (lessons §52) this route is
        # NOT in the upstream sitemap, so it is an upstream relocation and not
        # an enumeration break; the cached copy (136195 bytes) is dropped on
        # purpose. Whether the Help Center copy deserves its own chapter is a
        # scope decision for a human, not for the daily incremental run.
        "communications-kit": "upstream moved the page off the docs site to the Help Center (code.claude.com/docs/en/communications-kit now 308s to support.claude.com/en/articles/14555877-claude-code-communications-kit); dropped from the docs nav payload and from code.claude.com/sitemap.xml, so the docs adapter can no longer enumerate it",
    },
    "gemini": {
        # https://support.google.com/gemini/answer/16802014 — "Create & manage AI
        # mini-apps or custom workflows as Gems from Google Labs". Google retired
        # the article and REUSED the id for an unrelated product's FAQ: the URL
        # now answers 200 with the title "Frequently asked questions | Opal |
        # Google for Developers". Keeping the chapter would have left a page
        # whose "view original" link opens a completely different document.
        # The topic itself is still covered by gemini-app/15146780 ("Use Gems in
        # Gemini Apps") and gemini-app/15236321 ("Get started with Gems").
        "gemini-app/16802014": "article retired upstream; its id was reused for an unrelated Opal FAQ",
        # https://antigravity.google/docs/pay-as-you-go — probed 2026-12-17: the
        # URL now 308-redirects to https://antigravity.google/docs/gemini-api/,
        # i.e. upstream moved the page onto the Gemini API docs index. The
        # successor is IN the book as the new route "antigravity/gemini-api"
        # (added by the same fetch), so the topic keeps its chapter. A bogus
        # path on the same host answers a real 404 (3097 chars of markup), so
        # the redirect is a deliberate upstream move, not a soft-404 SPA.
        "antigravity/pay-as-you-go": "upstream moved the page: the URL now 308s to antigravity.google/docs/gemini-api/, and that successor is in the book as the new route antigravity/gemini-api",
        # https://aistudio.google.com/docs/google-ai-ultra-coding-app-interest —
        # probed 2026-12-18: the URL now answers 301 and its Location header
        # points at https://aistudio.google.com/docs/google-ai-ultra-coding-agent-interest,
        # i.e. upstream RENAMED the slug ("coding-app" -> "coding-agent"). The
        # successor is IN the book as the new route
        # "gemini-api/docs/google-ai-ultra-coding-agent-interest" (added by the
        # same fetch), so the topic keeps its chapter. Both URLs serve the same
        # page: "AI Ultra in 3P coding agents: Partner interest form | Gemini
        # API | Google AI Studio" (title confirmed on the successor, 76618 bytes
        # of markup, 3440 characters of body text).
        "gemini-api/docs/google-ai-ultra-coding-app-interest": "upstream renamed the slug: the URL now 301s to aistudio.google.com/docs/google-ai-ultra-coding-agent-interest, and that successor is in the book as the new route gemini-api/docs/google-ai-ultra-coding-agent-interest",
    },
    # ------------------------------------------------------------------
    # 2026-12-07: xAI 收购 Cursor + 站点搬家（lessons §44/§48）
    #
    # 上游把 Cursor 文档搬到 docs.grok.com/build/agents-window/**，把 x.ai 的
    # 产品页搬到 grok.com/product/**，把 x.ai 的新闻分成 grok.com/news 与
    # spacexsi.com/news。枚举面因此重建，两本书的路由集合相应变化：
    #
    # * grok 剔出 134 条开放平台 API 路由（developers/ + cookbook/）。这些页面
    #   此前经由主 llms 索引直接进书 —— 主枚举没有策略层，范围铁律只守住了
    #   补抓那一路。本次在 xai_nav 里补上策略层，逐条记入本表。
    # * grok 的 bot 指南去重：bot/guides/<slug> 与 bot-guides/<slug> 指向同一篇
    #   页面，保留后者。
    # * grok 的产品页路由随新路径改名（product/<...>），页面本身仍在。
    # * cursor 的逐模型页被上游合并为单页；独立 CLI 文档树被上游删除；
    #   账号与订阅类帮助条目被搬到 x-subscription（已在 grok 书中收录）。
    # ------------------------------------------------------------------
    "cursor": {
        "docs": "the Agents Window index took over this route (docs.grok.com/build/agents-window), same purpose",
        "docs/models/gpt-5-6-sol": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/gpt-5-6-terra": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/gpt-5-6-luna": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/cli/overview": "upstream removed the standalone Cursor CLI tree (cursor.com/docs/cli/overview now 308s to docs.grok.com/build/overview, the Grok Build Terminal UI docs); the page no longer exists",
        "docs/cli/installation": "upstream removed the standalone Cursor CLI tree (cursor.com/docs/cli/overview now 308s to docs.grok.com/build/overview, the Grok Build Terminal UI docs); the page no longer exists",
        "docs/cli/using": "upstream removed the standalone Cursor CLI tree (cursor.com/docs/cli/overview now 308s to docs.grok.com/build/overview, the Grok Build Terminal UI docs); the page no longer exists",
        "docs/cli/changelog": "upstream removed the standalone Cursor CLI tree (cursor.com/docs/cli/overview now 308s to docs.grok.com/build/overview, the Grok Build Terminal UI docs); the page no longer exists",
        "docs/cli/shell-mode": "upstream removed the standalone Cursor CLI tree (cursor.com/docs/cli/overview now 308s to docs.grok.com/build/overview, the Grok Build Terminal UI docs); the page no longer exists",
        "docs/cli/acp": "upstream removed the standalone Cursor CLI tree (cursor.com/docs/cli/overview now 308s to docs.grok.com/build/overview, the Grok Build Terminal UI docs); the page no longer exists",
        "docs/cli/headless": "upstream removed the standalone Cursor CLI tree (cursor.com/docs/cli/overview now 308s to docs.grok.com/build/overview, the Grok Build Terminal UI docs); the page no longer exists",
        "docs/cli/reference/slash-commands": "upstream removed the standalone Cursor CLI tree (cursor.com/docs/cli/overview now 308s to docs.grok.com/build/overview, the Grok Build Terminal UI docs); the page no longer exists",
        "docs/cli/reference/parameters": "upstream removed the standalone Cursor CLI tree (cursor.com/docs/cli/overview now 308s to docs.grok.com/build/overview, the Grok Build Terminal UI docs); the page no longer exists",
        "docs/cli/reference/authentication": "upstream removed the standalone Cursor CLI tree (cursor.com/docs/cli/overview now 308s to docs.grok.com/build/overview, the Grok Build Terminal UI docs); the page no longer exists",
        "docs/cli/reference/permissions": "upstream removed the standalone Cursor CLI tree (cursor.com/docs/cli/overview now 308s to docs.grok.com/build/overview, the Grok Build Terminal UI docs); the page no longer exists",
        "docs/cli/reference/configuration": "upstream removed the standalone Cursor CLI tree (cursor.com/docs/cli/overview now 308s to docs.grok.com/build/overview, the Grok Build Terminal UI docs); the page no longer exists",
        "docs/cli/github-actions": "upstream removed the standalone Cursor CLI tree (cursor.com/docs/cli/overview now 308s to docs.grok.com/build/overview, the Grok Build Terminal UI docs); the page no longer exists",
        "docs/cli/reference/output-format": "upstream removed the standalone Cursor CLI tree (cursor.com/docs/cli/overview now 308s to docs.grok.com/build/overview, the Grok Build Terminal UI docs); the page no longer exists",
        "docs/cli/reference/terminal-setup": "upstream removed the standalone Cursor CLI tree (cursor.com/docs/cli/overview now 308s to docs.grok.com/build/overview, the Grok Build Terminal UI docs); the page no longer exists",
        "docs/api/origin/llms-full.txt": "machine-readable exports, not pages (llms-full.txt / llms.txt / openapi.yaml)",
        "docs/api/origin/llms.txt": "machine-readable exports, not pages (llms-full.txt / llms.txt / openapi.yaml)",
        "docs/api/origin/openapi.yaml": "machine-readable exports, not pages (llms-full.txt / llms.txt / openapi.yaml)",
        # ------------------------------------------------------------------
        # 2026-12-08: upstream consolidated Cursor's per-product release-notes
        # pages into ONE merged changelog (the same "Grok Build changelog" page
        # the grok book already collects as product/build/changelog).
        #
        # Evidence (probed 2026-12-08):
        # * https://cursor.com/docs/release-notes used to be an index whose
        #   anchors pointed at one page per product (/docs/release-notes/ide,
        #   /bugbot, /cloud-agents, /agents-window, /mobile, /origin,
        #   /origin-cli, /sdk, /web). It now answers 200 with the title
        #   "Grok Build changelog | Grok" and its embedded payload lists the
        #   surfaces Terminal UI / Agents Window / Web / Origin / iOS instead
        #   of linking to separate pages.
        # * Every one of the ten old URLs still answers 200, but the response
        #   is BYTE-IDENTICAL to the merged index (sha 5551fc8d… / 1cc0800d…,
        #   266075b / 266118b) -- i.e. they are soft-redirects to the one
        #   merged page. The old Cursor-specific text is gone from them:
        #   probes for "Cursor IDE", "3.23", "Plan & Usage", "Bugbot",
        #   "Cloud Agents" and the old bullets all come back absent.
        # * cursor.com/docs/release-notes/rss.xml is now the merged feed
        #   (215 titles: 213 "Grok Build <ver>", 1 "Agents Window 3.31",
        #   1 "Origin, week of Nov 9") and no longer carries the per-product
        #   Cursor history either.
        # * The merged page is already in the grok book (product/build/changelog,
        #   108KB corpus page, same title and same body). Keeping ten copies
        #   of it under cursor.com/docs/release-notes/* would put the same
        #   Grok changelog into the book ten times.
        #
        # So the ten release-notes routes leave the book on purpose: the
        # per-product pages are retired and the one surviving page is already
        # collected where it belongs (the grok book's Build changelog).
        # ------------------------------------------------------------------
        "docs/release-notes": "upstream consolidated Cursor's per-product release-notes pages into one merged 'Grok Build changelog' page (all old URLs now serve it byte-identically); that page is already in the grok book as product/build/changelog",
        "docs/release-notes/agents-window": "upstream consolidated Cursor's per-product release-notes pages into one merged 'Grok Build changelog' page (all old URLs now serve it byte-identically); that page is already in the grok book as product/build/changelog",
        "docs/release-notes/bugbot": "upstream consolidated Cursor's per-product release-notes pages into one merged 'Grok Build changelog' page (all old URLs now serve it byte-identically); that page is already in the grok book as product/build/changelog",
        "docs/release-notes/cloud-agents": "upstream consolidated Cursor's per-product release-notes pages into one merged 'Grok Build changelog' page (all old URLs now serve it byte-identically); that page is already in the grok book as product/build/changelog",
        "docs/release-notes/ide": "upstream consolidated Cursor's per-product release-notes pages into one merged 'Grok Build changelog' page (all old URLs now serve it byte-identically); that page is already in the grok book as product/build/changelog",
        "docs/release-notes/mobile": "upstream consolidated Cursor's per-product release-notes pages into one merged 'Grok Build changelog' page (all old URLs now serve it byte-identically); that page is already in the grok book as product/build/changelog",
        "docs/release-notes/origin": "upstream consolidated Cursor's per-product release-notes pages into one merged 'Grok Build changelog' page (all old URLs now serve it byte-identically); that page is already in the grok book as product/build/changelog",
        "docs/release-notes/origin-cli": "upstream consolidated Cursor's per-product release-notes pages into one merged 'Grok Build changelog' page (all old URLs now serve it byte-identically); that page is already in the grok book as product/build/changelog",
        "docs/release-notes/sdk": "upstream consolidated Cursor's per-product release-notes pages into one merged 'Grok Build changelog' page (all old URLs now serve it byte-identically); that page is already in the grok book as product/build/changelog",
        "docs/release-notes/web": "upstream consolidated Cursor's per-product release-notes pages into one merged 'Grok Build changelog' page (all old URLs now serve it byte-identically); that page is already in the grok book as product/build/changelog",
        "docs/account/regions": "upstream removed the page; the account/enterprise content is covered by the Admin & Ent chapter",
        "docs/cli/mcp": "upstream removed the standalone Cursor CLI tree (cursor.com/docs/cli/overview now 308s to docs.grok.com/build/overview, the Grok Build Terminal UI docs); the page no longer exists",
        "docs/models/claude-4-5-sonnet": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/claude-4-6-sonnet": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/claude-4-sonnet": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/claude-4-sonnet-1m": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/claude-opus-4-5": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/claude-opus-4-6": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/claude-opus-4-7": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/claude-opus-4-7-fast": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/cursor-composer-1": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/deepseek-v4-1-flash-1017": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/gemini-2-5-flash": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/gemini-3-5-flash": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/gemini-3-6-flash": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/gemini-3-7-flash": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/gemini-3-pro": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/gemini-3-pro-image-preview": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/glm-5-2": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/gpt-5": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/gpt-5-1-codex": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/gpt-5-1-codex-max": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/gpt-5-1-codex-mini": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/gpt-5-2": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/gpt-5-2-codex": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/gpt-5-3-codex": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/gpt-5-4": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/gpt-5-4-mini": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/gpt-5-4-nano": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/gpt-5-5": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/gpt-5-codex": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/gpt-5-fast": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/gpt-5-mini": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/kimi-k2-7-code": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "docs/models/kimi-k3": "upstream merged the per-model pages into one Models & pricing page (cursor.com/docs/models/<model> now 308s to docs.grok.com/build/agents-window/models-and-pricing); one chapter keeps the topic, 36 identical chapters would not",
        "help/account-and-billing/app-store-subscription": "upstream moved this help article into docs.grok.com/x-subscription/** (e.g. help/account-and-billing/cancel -> docs.grok.com/x-subscription/cancel); it is collected in the grok book as X Subscription",
        "help/account-and-billing/cancel": "upstream moved this help article into docs.grok.com/x-subscription/** (e.g. help/account-and-billing/cancel -> docs.grok.com/x-subscription/cancel); it is collected in the grok book as X Subscription",
        "help/account-and-billing/google-play-subscription": "upstream moved this help article into docs.grok.com/x-subscription/** (e.g. help/account-and-billing/cancel -> docs.grok.com/x-subscription/cancel); it is collected in the grok book as X Subscription",
        "help/account-and-billing/invoices": "upstream moved this help article into docs.grok.com/x-subscription/** (e.g. help/account-and-billing/cancel -> docs.grok.com/x-subscription/cancel); it is collected in the grok book as X Subscription",
        "help/account-and-billing/referral-program": "upstream moved this help article into docs.grok.com/x-subscription/** (e.g. help/account-and-billing/cancel -> docs.grok.com/x-subscription/cancel); it is collected in the grok book as X Subscription",
        "help/account-and-billing/refunds": "upstream moved this help article into docs.grok.com/x-subscription/** (e.g. help/account-and-billing/cancel -> docs.grok.com/x-subscription/cancel); it is collected in the grok book as X Subscription",
        "help/account-and-billing/spend-alerts": "upstream moved this help article into docs.grok.com/x-subscription/** (e.g. help/account-and-billing/cancel -> docs.grok.com/x-subscription/cancel); it is collected in the grok book as X Subscription",
        "help/account-and-billing/spend-limits": "upstream moved this help article into docs.grok.com/x-subscription/** (e.g. help/account-and-billing/cancel -> docs.grok.com/x-subscription/cancel); it is collected in the grok book as X Subscription",
        "help/account-and-billing/student-discount": "upstream moved this help article into docs.grok.com/x-subscription/** (e.g. help/account-and-billing/cancel -> docs.grok.com/x-subscription/cancel); it is collected in the grok book as X Subscription",
        "help/integrations/cli": "upstream moved this help article into docs.grok.com/x-subscription/** (e.g. help/account-and-billing/cancel -> docs.grok.com/x-subscription/cancel); it is collected in the grok book as X Subscription",
        "help/models-and-usage/token-rate": "upstream moved this help article into docs.grok.com/x-subscription/** (e.g. help/account-and-billing/cancel -> docs.grok.com/x-subscription/cancel); it is collected in the grok book as X Subscription",
        "help/the-x-subscription/overview": "upstream moved this help article into docs.grok.com/x-subscription/** (e.g. help/account-and-billing/cancel -> docs.grok.com/x-subscription/cancel); it is collected in the grok book as X Subscription",
        "help/troubleshooting/sign-in-domains": "upstream moved this help article into docs.grok.com/x-subscription/** (e.g. help/account-and-billing/cancel -> docs.grok.com/x-subscription/cancel); it is collected in the grok book as X Subscription",
        # https://docs.grok.com/build/agents-window/origin/ci-optimizer — probed
        # 2026-12-17: the route answers 404, and a deliberately bogus sibling
        # path (/build/agents-window/origin/zzz-not-a-real-page-xyz) answers 404
        # with the byte-identical body (104223 vs 104224 bytes), so this is a
        # real 404 page and not a soft-404 SPA shell. Upstream deleted the
        # page; nothing links to it any more.
        "docs/origin/ci-optimizer": "upstream removed the page (live 404, and a bogus sibling path returns the byte-identical 404 body); the page no longer exists",
    },
    "grok": {
        "developers/quickstart": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/grok-4-7": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/models": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/pricing": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/release-notes": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/text/generate-text": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/text/streaming": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/text/reasoning": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/text/structured-outputs": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/images/understanding": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/text/multi-agent": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/text/best-practices": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/imagine": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/images/generation": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/images/editing": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/images/multi-image-editing": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/images/prompting-guide": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/video/generation": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/video/overview": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/video/image-to-video": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/video/reference-to-video": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/video/editing": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/video/extension": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/audio/voice": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/audio/speech-to-speech": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/audio/speech-to-speech/sip": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/audio/speech-to-speech/prompting-guide": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/audio/text-to-speech": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/audio/speech-to-text": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/audio/custom-voices": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/audio/ephemeral-tokens": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/files": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/files/managing-files": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/files/public-urls": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/files/chat-with-files": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/files/collections": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/files/collections/api": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/files/collections/metadata": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/imagine/files": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/imagine/files/inputs": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/imagine/files/outputs": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/tools/overview": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/tools/function-calling": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/tools/web-search": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/tools/x-search": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/tools/code-execution": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/tools/image-generation": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/tools/collections-search": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/tools/remote-mcp": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/tools/citations": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/tools/streaming-and-sync": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/tools/tool-usage-details": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/tools/advanced-usage": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/rate-limits": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/advanced-api-usage/prompt-caching": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/advanced-api-usage/prompt-caching/how-it-works": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/advanced-api-usage/prompt-caching/maximizing-cache-hits": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/advanced-api-usage/prompt-caching/multi-turn": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/advanced-api-usage/prompt-caching/usage-and-pricing": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/advanced-api-usage/prompt-caching/best-practices": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/advanced-api-usage/context-compaction": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/advanced-api-usage/priority-processing": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/advanced-api-usage/custom-moderation-controls": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/advanced-api-usage/batch-api": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/advanced-api-usage/deferred-chat-completions": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/advanced-api-usage/async": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/advanced-api-usage/websocket-mode": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/advanced-api-usage/mtls": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/advanced-api-usage/regions": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/advanced-api-usage/watermarking": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/cost-tracking": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/debugging": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/advanced-api-usage/troubleshooting-reasoning": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "cookbook": "open-platform API recipes; out of the book per the scope rule (product book, not API book)",
        "developers/community": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/community/google-cloud-vertex-ai": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/community/microsoft-foundry": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/docs-mcp": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/migration/imagine-image-quality-nov-2": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/migration/may-15-retirement": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/text/comparison": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/model-capabilities/legacy/chat-completions": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/faq/security": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/faq/general": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/rest-api-reference/inference": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/rest-api-reference/inference/responses": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/rest-api-reference/inference/chat-completions": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/rest-api-reference/inference/images": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/rest-api-reference/inference/videos": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/rest-api-reference/inference/voice": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/rest-api-reference/files": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/rest-api-reference/files/upload": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/rest-api-reference/files/manage": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/rest-api-reference/files/download": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/rest-api-reference/inference/batches": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/rest-api-reference/inference/models": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/rest-api-reference/inference/other": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/rest-api-reference/inference/legacy": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/rest-api-reference/collections": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/rest-api-reference/collections/collection": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/rest-api-reference/collections/search": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/rest-api-reference/management": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/management-api-guide": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/rest-api-reference/management/auth": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/rest-api-reference/management/billing": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "developers/rest-api-reference/management/audit": "open-platform API documentation (API quickstart / model API / REST endpoint reference); out of the book per the scope rule (product book, not API book)",
        "cookbook/examples/article-to-read-along": "open-platform API recipes; out of the book per the scope rule (product book, not API book)",
        "cookbook/examples/live-interpreter": "open-platform API recipes; out of the book per the scope rule (product book, not API book)",
        "cookbook/examples/photo-to-talking-character": "open-platform API recipes; out of the book per the scope rule (product book, not API book)",
        "cookbook/examples/podcast-from-a-link": "open-platform API recipes; out of the book per the scope rule (product book, not API book)",
        "cookbook/examples/screenshot-to-component": "open-platform API recipes; out of the book per the scope rule (product book, not API book)",
        "cookbook/examples/company-to-call-brief": "open-platform API recipes; out of the book per the scope rule (product book, not API book)",
        "cookbook/examples/csv-to-answers": "open-platform API recipes; out of the book per the scope rule (product book, not API book)",
        "cookbook/examples/database-over-mcp": "open-platform API recipes; out of the book per the scope rule (product book, not API book)",
        "cookbook/examples/docs-to-cited-answers": "open-platform API recipes; out of the book per the scope rule (product book, not API book)",
        "cookbook/examples/voice-agent-mobile": "open-platform API recipes; out of the book per the scope rule (product book, not API book)",
        "cookbook/examples/voice-agent-phone": "open-platform API recipes; out of the book per the scope rule (product book, not API book)",
        "cookbook/examples/photo-to-time-lapse": "open-platform API recipes; out of the book per the scope rule (product book, not API book)",
        "cookbook/examples/product-video-ad": "open-platform API recipes; out of the book per the scope rule (product book, not API book)",
        "cookbook/examples/prompt-caching": "open-platform API recipes; out of the book per the scope rule (product book, not API book)",
        "cookbook/examples/prompt-injection-defenses": "open-platform API recipes; out of the book per the scope rule (product book, not API book)",
        "cookbook/examples/reasoning-effort-evals": "open-platform API recipes; out of the book per the scope rule (product book, not API book)",
        "cookbook/examples/receipts-to-spreadsheet": "open-platform API recipes; out of the book per the scope rule (product book, not API book)",
        "cookbook/examples/reviews-to-themes": "open-platform API recipes; out of the book per the scope rule (product book, not API book)",
        "cookbook/examples/storyboard-to-film": "open-platform API recipes; out of the book per the scope rule (product book, not API book)",
        "cookbook/examples/topics-to-morning-briefing": "open-platform API recipes; out of the book per the scope rule (product book, not API book)",
        "cookbook/examples/voice-agent-web": "open-platform API recipes; out of the book per the scope rule (product book, not API book)",
        "cookbook/examples/x-post-fact-check": "open-platform API recipes; out of the book per the scope rule (product book, not API book)",
        "cookbook/examples/x-sentiment-tracker": "open-platform API recipes; out of the book per the scope rule (product book, not API book)",
        "cookbook/examples/bug-report-to-fix": "open-platform API recipes; out of the book per the scope rule (product book, not API book)",
        "cookbook/examples/meeting-to-action-items": "open-platform API recipes; out of the book per the scope rule (product book, not API book)",
        "cookbook/examples/refund-agent-human-approval": "open-platform API recipes; out of the book per the scope rule (product book, not API book)",
        "cookbook/examples/video-dubbing": "open-platform API recipes; out of the book per the scope rule (product book, not API book)",
        "cookbook/examples/voice-agent-webrtc": "open-platform API recipes; out of the book per the scope rule (product book, not API book)",
        "bot/guides/designing-grok-bot-with-grok-bot": "duplicate route for the same page as bot-guides/<slug>; the two namespaces held the same 22 guides before the move, one copy is enough",
        "bot/guides/engineering": "duplicate route for the same page as bot-guides/<slug>; the two namespaces held the same 22 guides before the move, one copy is enough",
        "bot/guides/getting-started": "duplicate route for the same page as bot-guides/<slug>; the two namespaces held the same 22 guides before the move, one copy is enough",
        "bot/guides/grok-bot-101": "duplicate route for the same page as bot-guides/<slug>; the two namespaces held the same 22 guides before the move, one copy is enough",
        "bot/guides/grok-bot-for-clay": "duplicate route for the same page as bot-guides/<slug>; the two namespaces held the same 22 guides before the move, one copy is enough",
        "bot/guides/grok-bot-for-engineering": "duplicate route for the same page as bot-guides/<slug>; the two namespaces held the same 22 guides before the move, one copy is enough",
        "bot/guides/grok-bot-for-founder-led-sales": "duplicate route for the same page as bot-guides/<slug>; the two namespaces held the same 22 guides before the move, one copy is enough",
        "bot/guides/grok-bot-for-gtm": "duplicate route for the same page as bot-guides/<slug>; the two namespaces held the same 22 guides before the move, one copy is enough",
        "bot/guides/grok-bot-for-legal-ops": "duplicate route for the same page as bot-guides/<slug>; the two namespaces held the same 22 guides before the move, one copy is enough",
        "bot/guides/grok-bot-for-linear": "duplicate route for the same page as bot-guides/<slug>; the two namespaces held the same 22 guides before the move, one copy is enough",
        "bot/guides/grok-bot-for-marketing": "duplicate route for the same page as bot-guides/<slug>; the two namespaces held the same 22 guides before the move, one copy is enough",
        "bot/guides/grok-bot-for-mobile-app-development": "duplicate route for the same page as bot-guides/<slug>; the two namespaces held the same 22 guides before the move, one copy is enough",
        "bot/guides/grok-bot-for-performance-marketing": "duplicate route for the same page as bot-guides/<slug>; the two namespaces held the same 22 guides before the move, one copy is enough",
        "bot/guides/grok-bot-for-pms": "duplicate route for the same page as bot-guides/<slug>; the two namespaces held the same 22 guides before the move, one copy is enough",
        "bot/guides/grok-bot-for-post-sales": "duplicate route for the same page as bot-guides/<slug>; the two namespaces held the same 22 guides before the move, one copy is enough",
        "bot/guides/grok-bot-for-recruiting": "duplicate route for the same page as bot-guides/<slug>; the two namespaces held the same 22 guides before the move, one copy is enough",
        "bot/guides/grok-bot-for-sdrs": "duplicate route for the same page as bot-guides/<slug>; the two namespaces held the same 22 guides before the move, one copy is enough",
        "bot/guides/grok-bot-for-support": "duplicate route for the same page as bot-guides/<slug>; the two namespaces held the same 22 guides before the move, one copy is enough",
        "bot/guides/grok-bot-for-work": "duplicate route for the same page as bot-guides/<slug>; the two namespaces held the same 22 guides before the move, one copy is enough",
        "bot/guides/how-i-run-multiple-teams-of-grok-bots": "duplicate route for the same page as bot-guides/<slug>; the two namespaces held the same 22 guides before the move, one copy is enough",
        "bot/guides/sales": "duplicate route for the same page as bot-guides/<slug>; the two namespaces held the same 22 guides before the move, one copy is enough",
        "bot/guides/templates-for-grok-bot": "duplicate route for the same page as bot-guides/<slug>; the two namespaces held the same 22 guides before the move, one copy is enough",
        "bot/use-cases": "upstream removed the page (x.ai/bot/use-cases now 308s to grok.com/guides/bot/use-cases, which answers 404)",
        "voice/cloning": "upstream moved the page to grok.com/product/voice/cloning (route product/voice/cloning); same page, new route name",
        "voice/speech-to-text": "upstream moved the page to grok.com/product/voice/speech-to-text (route product/voice/speech-to-text); same page, new route name",
        "voice/text-to-speech": "upstream moved the page to grok.com/product/voice/text-to-speech (route product/voice/text-to-speech); same page, new route name",
        "voice/translation": "upstream moved the page to grok.com/product/voice/translation (route product/voice/translation); same page, new route name",
        # Probed 2026-12-23: grok.com/news/salesforce-in-grok-bot answers 308
        # and lands on https://grok.com/help/grok-bot/salesforce ("Salesforce
        # in Grok Bot - Grok Help", 4882 chars of body text). Upstream moved
        # the article out of the news archive and into the help centre; the
        # new route help/grok-bot/salesforce is in the book, so the chapter is
        # not lost, only filed under the page's new home.
        "news/salesforce-in-grok-bot": "upstream moved the page to grok.com/help/grok-bot/salesforce (route help/grok-bot/salesforce); same page, new route name",
        "changelog/bot": "upstream moved the page to grok.com/product/bot/changelog (route product/bot/changelog); same page, new route name",
        "changelog/build": "upstream moved the page to grok.com/product/build/changelog (route product/build/changelog); same page, new route name",
        "grok/build-mode": "upstream moved the product page to grok.com/product/grok/build-mode (route product/grok/build-mode); same page, new route name",
        "grok/excel": "upstream moved the product page to grok.com/product/grok/excel (route product/grok/excel); same page, new route name",
        "grok/outlook": "upstream moved the product page to grok.com/product/grok/outlook (route product/grok/outlook); same page, new route name",
        "grok/powerpoint": "upstream moved the product page to grok.com/product/grok/powerpoint (route product/grok/powerpoint); same page, new route name",
        "grok/word": "upstream moved the product page to grok.com/product/grok/word (route product/grok/word); same page, new route name",
        "grok/workspace": "upstream moved the product page to grok.com/product/grok/workspace (route product/grok/workspace); same page, new route name",
        "grok-bot/security-faq": "upstream merged the standalone FAQ page into its parent (docs.grok.com/grok-bot/security-faq now 308s to /grok-bot/security#faq, and the live parent page carries the whole FAQ section); the parent route grok-bot/security was re-fetched so the FAQ text stays in the book",
    },
    "zencoder": {
        # https://docs.zencoder.ai/features/multi-repo — "Multi-Repository Search".
        # Probed 2026-12-15: the page still answers 200, but it is now only a
        # tombstone -- the live .md twin (1161 bytes) says "Multi-Repository
        # Search has been discontinued and is no longer available. Agents no
        # longer index or search repositories added in the admin panel", while
        # the cached corpus page (7282 bytes) still documents the feature.
        # Upstream dropped the entry from its own index too (docs.zencoder.ai/
        # llms.txt lists 15 other features/* routes but not this one). The
        # product was retired, so the chapter leaves the book rather than
        # keeping a 1KB notice as a chapter.
        "features/multi-repo": "product retired upstream and dropped from the docs index; the page still answers 200 but is now only a 1.1KB discontinuation notice",
    },
    "manus": {
        # Nine programmatic-SEO landing pages that upstream de-listed on
        # 2026-12-16. Probed 2026-12-16:
        #   * manus.im/sitemap.xml (617 locs, 124 of them /blog/ slugs) lists
        #     NONE of these nine -- while it still lists 124 of the 129 blog
        #     routes the book keeps, so this is a targeted de-listing, not a
        #     sitemap-wide change;
        #   * the blog index (manus.im/blog, 83 unique /blog/ links) links none
        #     of them either, so they are absent from BOTH index surfaces;
        #   * every URL still answers 200 with a real article -- e.g.
        #     game-ideas -> "50 Creative Game Ideas to Kickstart Your Next
        #     Project" (452512 bytes), best-ai-game-makers-for-beginners ->
        #     "10 Best AI Game Makers for Beginners in 2026 (No Coding Needed)"
        #     (391523 bytes) -- so the content was not deleted, it was pulled
        #     out of the published index.
        # This is therefore NOT the coze CozeLoop case (lessons §52), where the
        # routes were still in the upstream sitemap and had to be restored:
        # here upstream deliberately unpublished them from every index, and
        # the slugs are exactly the programmatic-SEO shape that lessons §36
        # says does not belong in the book (4 of the 9 hit seo_lint's deny
        # patterns: how-to-* x3, game-ideas x2 -- "game-ideas" matches both
        # `^game-` and `-ideas$`).
        # Cached copies (218KB-446KB each) stay on disk; if upstream re-links
        # them later, the next fetch picks them up again.
        "blog/game-ideas": "upstream de-listed the SEO landing page (absent from manus.im/sitemap.xml and from the blog index); URL still 200 with the article body",
        "blog/how-to-make-a-3d-game": "upstream de-listed the SEO landing page (absent from manus.im/sitemap.xml and from the blog index); URL still 200 with the article body",
        "blog/how-to-make-a-mobile-game": "upstream de-listed the SEO landing page (absent from manus.im/sitemap.xml and from the blog index); URL still 200 with the article body",
        "blog/how-to-build-your-first-game-with-ai": "upstream de-listed the SEO landing page (absent from manus.im/sitemap.xml and from the blog index); URL still 200 with the article body",
        "blog/how-make-a-multiplayer-game": "upstream de-listed the SEO landing page (absent from manus.im/sitemap.xml and from the blog index); URL still 200 with the article body",
        "blog/best-ai-character-generators": "upstream de-listed the SEO landing page (absent from manus.im/sitemap.xml and from the blog index); URL still 200 with the article body",
        "blog/best-ai-game-makers-for-beginners": "upstream de-listed the SEO landing page (absent from manus.im/sitemap.xml and from the blog index); URL still 200 with the article body",
        "blog/best-ai-tools-for-game-development": "upstream de-listed the SEO landing page (absent from manus.im/sitemap.xml and from the blog index); URL still 200 with the article body",
        "blog/ai-game-maker-vs-game-engine": "upstream de-listed the SEO landing page (absent from manus.im/sitemap.xml and from the blog index); URL still 200 with the article body",
    },
}


def git_show(rel: str):
    res = subprocess.run(["git", "show", f"HEAD:{rel}"], cwd=ROOT, capture_output=True)
    if res.returncode != 0:
        return None
    try:
        return json.loads(res.stdout)
    except json.JSONDecodeError:
        return None


def split_removals(vid: str, removed: list[str]) -> tuple[list[str], list[str]]:
    """Split removed routes into (reviewed, unreviewed) for one vendor.

    A removal is "reviewed" when it is written down in REVIEWED_REMOVALS with
    the reason it left the book. Everything else is unexplained and must still
    fail the gate -- that is the whole point of the shrinkage check.
    """
    reviewed = REVIEWED_REMOVALS.get(vid, {})
    return (
        [r for r in removed if r in reviewed],
        [r for r in removed if r not in reviewed],
    )


def shrinkage_problem(
    vid: str, old_count: int, new_count: int, unreviewed_removed: list[str]
) -> str | None:
    """The shrinkage complaint, or None when the shrinkage is fully explained.

    Shrinkage only matters when it is unexplained: a route count that dropped
    because reviewed pages were retired is a decision, not an accident. Any
    unreviewed removal alongside a shrinking count still fails.
    """
    if new_count >= old_count:
        return None
    if not unreviewed_removed:
        return None
    return (
        f"{vid}: route shrinkage {old_count} -> {new_count} "
        f"(unreviewed removals: {unreviewed_removed})"
    )


def main(vids: list[str]) -> int:
    if not vids:
        vids = sorted(p.name for p in (ROOT / "vendors").iterdir() if p.is_dir())
    problems = []
    for vid in vids:
        rp = ROOT / "vendors" / vid / "corpus" / "routes.json"
        if not rp.exists():
            continue
        routes = json.loads(rp.read_text(encoding="utf-8"))
        old = git_show(f"vendors/{vid}/corpus/routes.json") or []
        old_routes = {r["route"] for r in old}
        new_routes = {r["route"] for r in routes}
        added = sorted(new_routes - old_routes)
        removed = sorted(old_routes - new_routes)

        groups = []
        for r in routes:
            g = r.get("group")
            if g not in groups:
                groups.append(g)
        blog_groups = [g for g in groups if BLOG_WORD.search(g or "")]
        blog_last_ok = True
        if blog_groups:
            # the last group overall should be a blog-ish group
            blog_last_ok = bool(BLOG_WORD.search(groups[-1] or ""))

        api_routes = [
            r for r in routes
            if API_ROUTE_PAT.search(r.get("route", "")) or API_ROUTE_PAT.search(r.get("url", ""))
        ]

        empty_pages = []
        pages_dir = ROOT / "vendors" / vid / "corpus" / "pages"
        for p in pages_dir.glob("**/*.md"):
            if p.stat().st_size == 0:
                empty_pages.append(p.relative_to(pages_dir).as_posix())

        reviewed_removed, unreviewed_removed = split_removals(vid, removed)

        row = {
            "vendor": vid,
            "routes": len(routes),
            "routes_head": len(old),
            "added": len(added),
            "removed": len(removed),
            "reviewed_removed": len(reviewed_removed),
            "groups": len(groups),
            "last_group": groups[-1] if groups else None,
            "blog_last_ok": blog_last_ok,
            "api_routes": len(api_routes),
            "empty_pages": len(empty_pages),
        }
        print(json.dumps(row, ensure_ascii=False))
        complaint = shrinkage_problem(vid, len(old), len(routes), unreviewed_removed)
        if complaint:
            problems.append(complaint)
        if added:
            print(f"  + added: {added}")
        if removed:
            print(f"  - removed: {removed}")
        for r in reviewed_removed:
            print(f"  = reviewed removal: {r} -- {REVIEWED_REMOVALS[vid][r]}")
        if api_routes:
            print(f"  ! api-looking routes: {[r['route'] for r in api_routes][:20]}")
        if empty_pages:
            problems.append(f"{vid}: {len(empty_pages)} zero-byte pages {empty_pages[:5]}")
        if not blog_last_ok:
            problems.append(f"{vid}: Blog is not the last TOC parent (last={groups[-1]!r})")
    print("\nPROBLEMS:" if problems else "\nPROBLEMS: none")
    for p in problems:
        print(" -", p)
    return 1 if problems else 0


if __name__ == "__main__":
    import sys
    raise SystemExit(main([a for a in sys.argv[1:] if not a.startswith("-")]))
