# 实战踩坑（从 claude/codex/cursor → xai 这条路）

每一项都给出了**根因**、**怎么发现**、**怎么修**、**怎么防止复发**。下一次 /site2epub 时先扫一遍这里。

## 1. 封面标题串号：每本书开头都写着 "ChatGPT Codex Docs"

**症状**：claude / codex / cursor / grok 四本书的 `EPUB/text/cover.xhtml` 里 `<title>` 都是 `ChatGPT Codex Docs`，OPF 的 `<dc:title>` 才对。

**根因**：`sites_epub/epub_pack.py` 里 `grouped_html()` 把 `<title>ChatGPT Codex Docs</title>` 写死；`pack_epub()` 的 `title` 默认值也是 `"ChatGPT Codex Docs"`、`author="OpenAI"`。第一个 vendor 是 codex 时遗留的硬编码。

**怎么发现**：下载已发布 EPUB，`zipfile` 读 `EPUB/text/cover.xhtml`，看 `<title>`。`check_epub.py` 现在已经把它列为门禁。

**怎么修**：

| 文件 | 改动 |
|---|---|
| `sites_epub/epub_pack.py` | `grouped_html(..., *, title="", author="")` 接受参数；`<title>{title or "Documentation"}</title>`；`pack_epub` 默认 `title="Documentation"`、`author=""`；临时目录前缀从 `chatgpt-learn-docs-epub-` 改为 `sites-epub-` |
| `sites_epub/images.py` | `normalize_image_url / collect_markdown_image_urls / collect_image_urls / collect_source_image_urls` 的 `base` 默认值从 `"https://learn.chatgpt.com"` 改为 `""` |
| `sites_epub/page.py` | 三处 `base=url or "https://learn.chatgpt.com"` → `base=url or ""` |

**怎么防止复发**：`.agents/skills/site2epub/scripts/check_epub.py` 新增 `_check_cover_title()`：扫描 `cover.xhtml` / `.opf` / `metadata.yaml`，匹配 `ChatGPT Codex Docs` / `ChatGPT Codex` / `learn.chatgpt.com/docs`，命中即 `FAIL cover title leak`。CI 的 "Validate EPUBs" 步骤对每个 `dist/*.epub` 都跑一遍。

---

## 2. icon 自动抓取会把 SVG 字节当 PNG 存

**症状**：`vendors/<id>/icon.png` 文件头是 `<svg width=...`，但扩展名是 `.png`。打包时 pandoc 把这段 SVG 嵌进封面，某些阅读器拒绝渲染。

**根因**：`sites_epub/compile.py: ensure_vendor_icon()` 只看字节数 >200 且不以 `<!do` 开头，没校验文件魔数（PNG 应是 `\x89PNG\r\n\x1a\n`）。

**怎么发现**：`file vendors/grok/icon.png` 显示 `SVG Scalable Vector Graphics image, ASCII text`，与 `.png` 扩展名冲突。

**怎么修**：直接 `curl https://<host>/icon.png -o vendors/<id>/icon.png` 拿一个真 PNG；写完后用 `file vendors/<id>/icon.png` 验证魔数。xAI 这种 Next.js 站点的根 `/icon.png` 通常是真 PNG。

**怎么防止复发**：在 skill workflow.md 里加一条「icon 入库前 `file` 校验魔数；SV G- 字节 -as -PNG 必须替换」。

---

## 3. llms.txt 格式不止一种：Mintlify `===/path===` 切片式

**症状**：`docs.x.ai/llms.txt` 是 164 个 `===/route===` 切片，每段内部才写 `# Title` 与 `* [Link](/path)`。`parse_llms_generic()` 只识别 `- [title](url)` / `- https://...`，拿到 0 条。

**根因**：xAI 用 Mintlify，`llms.txt` 是页面合并版（每段即一篇文档正文）。Cursor / Claude 用的是另一种（仅索引列表）。

**怎么修**：写 `sites_epub/xai_nav.py`，`parse_xai_llms(text, docs_url)` 用 `SECTION_RE = re.compile(r"^===(/[^=]*)===\s*$")` 切片，第一个 `^# (.+)$` 取标题，group 由 URL 前缀映射（build / developers / grok / grok-bot / console / integrations）。同时把 `compile.py` 的 `discover_entries` 加 `xai` 分支；`fetch_vendor` 的 llms 候选列表加 `"https://docs.x.ai/llms.txt" if vendor.adapter == "xai" else ""`。

**怎么防止复发**：每个新 vendor 跑 add 前先 `curl -sSL <docs-url>/llms.txt | head -60` 看一下格式。若不是 `[title](url)` 列表式，写个 80 行小适配器，不要去改 `parse_llms_generic` 的正则——它的格式契约已被多个 vendor 依赖。

---

## 4. GitHub secret-scanner 会拦下文档示例 API key

**症状**：`git push origin main` 被拒：`xAI API Key` 命中，路径 `vendors/grok/corpus/llms.txt:29091` 等。

**根因**：xAI 文档示例里给了形如 `xai-2xr2bnFV7lAbc...` 的真实模式 key，secret-scanner 误判为真 key。

**怎么修**：
1. 先把所有命中行的真实 key 替换成 `xai-YOUR_API_KEY_HERE`。
2. `git commit --amend --no-edit` 重新打包。
3. 重试 push。

**怎么防止复发**：任何 docs vendor 都可能在示例里给形似真实的 key（OpenAI `sk-...` / Anthropic `sk-ant-...` / xAI `xai-...` / AWS `AKIA...`）。push 前用 `git diff --cached | grep -E "(sk-[A-Za-z0-9]|xai-[A-Za-z0-9]|AKIA[0-9A-Z]{16})"` 自检；CI 端若漏过，本地 push 兜底。**注意：手工替换语料里的占位 key，下一次 refetch 会被原样抓回来**（gemini 的 `ghp_xxx…` 占位符修了两轮才发现这个规律）——替换后要么把该页路由记进「每次 fetch 后重放」清单，要么接受它并在每轮 fetch 后重跑 `scripts/sanitize_corpus_html.py` 检查。

---

## 5. covers/<id>.png 缺位或不对齐

**症状**：第一次 `add` 出来的 `covers/grok.png` 是把 `vendors/grok/icon.png` 复制的 512x512 SVG；其它 vendor 的封面是 800x1120 PNG 排版。

**根因**：现有 vendor 的封面 SVG 是手画的（`covers/claude.svg`、`covers/codex.svg`、`covers/cursor.svg`），pandoc 渲成 800x1120 PNG 后入库；新 vendor 没有手画 SVG，直接 copy icon 不对齐。

**怎么修**：

| 步骤 | 做法 |
|---|---|
| 1 | 写 `covers/<id>.svg`：viewBox 400×560，深色背景 + 边框 + eyebrow `SITE EPUB / {COMPANY}` + 衬线大字标题 + 中文副标题 + 1px accent line + 底部品牌 + URL。复制 `covers/codex.svg` 当骨架改色 |
| 2 | 渲成 `covers/<id>.png` 800×1120：缺 cairo DLL 时用 PIL 走 fallback（`from PIL import Image, ImageDraw, ImageFont`，逐元素 `rect` / `text` / `line`），文件大小 ~25 KB |
| 3 | catalog.json 的 `cover` 字段指向 `covers/<id>.png`，CI 的 catalog 步骤会同步到 gh-pages |

**怎么防止复发**：每次新 vendor 先把 SVG 手画一份，再渲 PNG；不要直接拿 icon.png 当 cover。模板见 `covers/codex.svg`。

---

## 6. 多文档根域名（docs.x.ai + x.ai/bot/guides）

**症状**：用户给的 5 个 URL 跨 `docs.x.ai/*` 与 `x.ai/bot/guides`、`x.ai/news`，但 CLI 只接受 1 个 docs_url + 1 个 blog_url。

**根因**：`Vendor` 模型只有 `docs_url`，`parse_docs_html` 用前缀匹配；docs_url = `/build/overview` 时只匹配 `/build/*`，丢了 `/grok/*` `/grok-bot/*`。

**怎么修**：
- docs_url 取 `docs.x.ai` 下某条统一入口；统一用 `https://docs.x.ai/llms.txt` 拿全量索引（163 条）。
- bot/guides 不是 docs.x.ai 的一部分，在 `discover_entries` 的 `xai` 分支里额外 `fetch_text("https://x.ai/bot/guides")` + `parse_xai_bot_guides()`，group = `Bot Guides`，route = `bot-guides/<slug>`。
- news 走正常 blog_url 分支，`parse_xai_blog()` 用 `NEWS_SLUG = re.compile(r"^/news/([A-Za-z0-9][A-Za-z0-9\-_]*)/?$")` 匹配。

**怎么防止复发**：下次遇到 docs URL 跨子域 / 多根时，先用 `curl` 摸一遍能不能拿到一份统一 llms.txt；不能就写个小适配器把跨域路由合进来，不要 hack `parse_docs_html` 的前缀。

---

## 7. CI 校验门禁顺序

**当前 `.github/workflows/build-epub.yml` "Validate EPUBs"** 步骤：

1. mimetype 检查
2. `walk_chapters()` 的 `blocking_defects`（破图 / `unlinked_page_title`）
3. **对每个 dist/*.epub 跑一遍 `check_epub.py`**（含 `_check_cover_title()` 反向标题门禁）

任何一步失败即不发布到 gh-pages。第 3 步是新加的——它是封面标题串号事件的回归门禁。`check_epub.py` 本地与 CI 用同一份脚本，不要复制一份到 workflow 内联。

---

## 8. devsite 系站点（ai.google.dev / developers.google.com / firebase / cloud docs）四连坑（gemini vendor，2026-08-31）

**症状**：`add https://ai.google.dev/...` 直接 fetch 失败或 0 路由；抓下来了 EPUB 里 `leftover_markdown_fence` 门禁红。

**根因（三个独立问题，按层各修一处）**：

| 层 | 问题 | 修法 |
|---|---|---|
| `http.py` | devsite 用 Set-Cookie + 自重定向（`signin_details` cookie），urllib 无 cookie jar 时 302 无限循环 | `_OPENER = build_opener(HTTPCookieProcessor(CookieJar()))`，fetch 走同一 opener |
| 语料/适配器 | devsite 的 `.md` 孪生页返回的是**HTML**（不是 markdown），且部分页面（如 `gemini-api/docs/files`）在表格单元格里内嵌**裸 markdown 片段**（线上靠 JS 渲染） | 适配器不依赖 llms.txt，从 HTML 导航收集路由；围栏污染由打包层兜底（见下） |
| `page.py`（打包层不变量） | ① `<devsite-code>` 自定义元素被 pandoc 当内联元素，内部 `<pre>` 摊平成 `<br>` 段落；② pandoc 3.x 的 html reader 把**裸 `<pre>`（无 `<code>` 子元素）**解析成 LineBlock 而非 CodeBlock——两者都会让 pre 里的 ``` 泄漏进正文，触发 `leftover_markdown_fence` | `sanitize_body_html`：解包 `devsite-code`/`devsite-selector`；裸 `<pre>` 一律补包 `<code>`；散文文本节点里的成对行首围栏提升为 `<pre><code>`，悬挂围栏删围栏行（`promote_markdown_fences`） |

**怎么发现**：`check_epub.py` 的 `leftover_markdown_fence` 只在 pre/code 之外搜 ```——先 grep 成品 xhtml 定位围栏 DOM 位置，再用 pandoc `-t native` 对最小片段看 AST（CodeBlock vs LineBlock），不要猜。

**怎么防止复发**：新 vendor 若是 devsite 系（页面自带 `devsite-*` 标签），先 `curl -c/-b` 验证 cookie 循环；成品跑 `check_epub.py`，fence 红了先查 `<pre>` 是否有 `<code>` 子元素。

---

## 9. blog.google 没有 /blog/<slug> 结构

`generic_blog.parse_blog_html` 只认 `/blog/<slug>` 路径，而 blog.google 的 Gemini 文章分布在 `products-and-platforms/products/gemini/`、`innovation-and-ai/products/gemini-app/`、`innovation-and-ai/models-and-research/gemini-models/` 等分区。做法与 xai bot/guides 同构：适配器自己抓 `https://blog.google/en-us/sitemap.xml`，按分区前缀过滤 `<loc>`（gemini adapter 内 `parse_gemini_blog`）。sitemap 分区清单会随站点 IA 改版漂移，增量抓取时留意 Blog 章数突变。

---

## 10. 增量 skip 是「缓存完整性」不是「线上新鲜度」（2026-08-31 审计）

**症状**：`fetch` 报 `skipped=247`（cursor）容易被读成「站点无更新」。实际只证明本地缓存没坏。

**根因**：`compile.py load_one()` 的 skip 判据是
`prev[route] == content_hash(cached) and not _looks_missing and not runtime_source`
—— 命中即**完全不发网络请求**。页面级线上漂移对指纹命中的页不可见；列表级变化靠 llms.txt 重抓才能发现（路由增删），页面内容改了但路由没变时，只有运气好才会被重抓。

**怎么发现**：claude 6 页（settings 等）每轮都 fetched=6。用
`fingerprint.content_hash` + `mdx.looks_like_runtime_source` 逐项复算，6 页全部
`fp_match=True, runtime_source=True`——文档里合法的 `export const`/`useMemo`
示例代码触发了 MDX 运行时源码误判，使这些页**永远不满足 skip**、每轮重抓。
它们「总是最新」是误判的副产物，不是漂移检测。

**怎么修（语义层）**：「补齐到今天/确保最新」的任务必须二选一：

1. `python3 -m sites_epub fetch --id <id> --refetch`（忽略指纹全量重拉，页面级真最新）；
2. 或先做证据检查：线上 llms.txt 与 `corpus/llms.txt` md5 一致 + `fetched=0`，
   才能下「无更新」结论（cursor 8.31 即用此法证明）。

**怎么防止复发**：交付「更新到最新」类任务时，报告里必须写明证据是
`--refetch` 还是 `llms.txt md5 一致`；两者都没有的 `skipped=N` 不能当新鲜度证据。
runtime_source 误判**不要修**——它让含 React 示例的页面保持每轮重抓，
对新鲜度是净收益；修掉反而扩大盲区。

---

## 11. EPUB 超 100MB 在 gh-pages push 才爆

**症状**：CI 的 Pack / Validate 全绿，"Publish gh-pages" 被 remote rejected：`GH001: File gemini.epub is 127.70 MB; this exceeds GitHub's file size limit of 100.00 MB`。

**根因**：Google 文档插图多且大（gemini 语料图 178MB/1761 张），打包门禁只查「破图/未链标题」，不查体积；失败点在最后一刻的 push，浪费整轮 CI。

**怎么修**：
1. 语料图就地重压：>400KB 的位图（跳过 .gif）转 JPEG q80、宽≤1400，**改名换扩展名并同步 `image-map.json` 的 value**（URL 不变，页面源零改动）——gemini 178.6MB→97.4MB，EPUB 127.7MB→54.9MB。
2. `downscale_image_bytes` 补 PIL 兜底（原 sips 是 macOS-only，Windows 抓取时 >2.5MB 的图会被静默丢弃）。
3. workflow "Validate EPUBs" 加体积门禁 `< 98MB`，让超标在 validate 步就爆，不拖到 push。

**怎么防止复发**：新增图片大户（产品文档站带大量截图）后，push 前本地 `pack --id <id>` 看一眼 dist 体积；CI 体积门禁已兜底。

---

## 14. epub.zenheart.site https 问题（2026-09-16 深度审计）

**症状**：用户报告线上 epub 站 https 报错（"该网站的安全证书有问题"/"您的连接不是私密连接"等），但 GitHub Pages 配的 `epub.zenheart.site` cert 应由 Let's Encrypt + Fastly 自动签发。

**深度审计（E 层，2026-09-16）**：

| 入口 | 状态 | 实际原因 |
|---|---|---|
| `https://epub.zenheart.site/changelog.html` | 200 OK，cert 有效 | 当前主链无故障 |
| `https://zenheart.github.io/changelog.html` | **301 → `http://blog.zenheart.site/changelog.html`** | GitHub Pages 兜底仓是 `zenHeart/blog`，301 跳到 `http://blog.zenheart.site`，目标非 https → 浏览器在中间环节（未真正到 epub 站）就告警 "mixed content / 不安全" |
| `https://epub.zenheart.gitee.io/` | **404 Not Found**（Server: ADAS/1.0.214 百度云） | Gitee Pages 仓库未配 `epub.zenheart.gitee.io` 自定义域；外加 Gitee 默认没对该子域签证书 → 客户端会看到证书错误或 DNS 不存在 |
| `https://epub-zenheart-site.pages.dev/`（Cloudflare Pages 历史） | 200 OK | Cloudflare Pages 默认 *.pages.dev cert 有效；残留 10 分钟缓存，**本身不是 https 病** |

**真正的根因（不是 github pages 配错，是另两条链断）**：

1. GitHub Pages 兜底链：用户输错主域或旧链接时落到 `zenheart.github.io`，301 跳到 `blog.zenheart.site`，该子域当前以 `http://` 配的，无 cert 覆盖 → 浏览器先看到"重定向到不安全链接"再告警。
2. Gitee Pages 镜像：完全没配 `epub.zenheart.gitee.io` 自定义域，也无该子域的 cert → 404（DNS 解析到百度云但 SNI 无 cert 匹配 → 浏览器先报证书错后看到 404）。
3. Cloudflare Pages `*.pages.dev` 子域残影：曾用 cloudflare 部署过同名项目，缓存还在；非故障，只是误诊噪声。

**怎么修（2026-09-16 起）**：
- `blog.zenheart.site` 的 301 来源侧改为强制 https（GitHub Pages repo `zenHeart/blog` 的 `enforce_https` = true；如果还跳 http，说明 Pages 站 settings 未开 enforce https——去 settings 勾选）。
- Gitee Pages：要么完整镜像 epub 仓到 `epub/zenheart.gitee.io` 并在 Pages 申请该自定义域 + 证书，要么从所有 README/书签里清除 `epub.zenheart.gitee.io` 入口避免用户拿到 404。
- 清理 cloudflare 旧项目，终止 `*.pages.dev` 残影（可选，cache 600s 自然过期）。

**怎么防止复发**：
- 跨镜像部署时，必须保证每条链的 cert、CNAME、enforce_https 三者齐备。E 层审计脚本 `tools/cname_audit.py`：命中 `epub.zenheart.site` 主域之外的所有镜像链（含 301 重定向终点），要求返回 200 且 cert 主体匹配，否则拒绝合并。
- 完整 `enforce_https` 检查列入 publish gate。

## 15. `epub.zenheart.site` https 错的根因（用户报，2026-09-16 E 层定证）

**症状**：用户访问 `https://epub.zenheart.site/...` 时浏览器报"该网站的安全证书有问题/连接不是私密连接"。curl 用严格 TLS 校验直接 `CERTIFICATE_VERIFY_FAILED: Hostname mismatch`。

**E 层定证**（`openssl s_client`）：
```
subject=CN=*.github.io
issuer=C=US, O=Let's Encrypt, CN=YR1
SAN: *.github.com, *.github.io, *.githubusercontent.com, github.com, github.io, githubusercontent.com
```

SAN 列表中 **`epub.zenheart.site` 不在**。Fastly 在 CNAME 模式下默认回退到 `*.github.io` 通配符 cert,通配符只覆盖 `github.io`,**不覆盖** 任意用户自定义子域。客户端(浏览器/严格 curl)校验 SNI 主机名与 cert SAN 不匹配即拒绝。`blog.zenheart.site` 拿的是单域 cert(有 SAN = `blog.zenheart.site`),正常;只有 **epub.zenheart.site 这条** 中招。

**根因(不是 github pages 配错)**：GitHub Pages 不会为新加的自定义域**自动**签发 LE 证书,需要 Pages 控制台里:
1. 进入 `zenHeart/sites-epub` repo → Settings → Pages
2. Custom domain 输入 `epub.zenheart.site` → Save
3. 勾选 "Enforce HTTPS"——这一步触发 Let's Encrypt 签发 `epub.zenheart.site` 的单域 cert
4. 等待几分钟,GitHub Pages 后台完成 LE 签发 + 部署
5. 用 `tools/cname_audit.py` 复验,SAN 列表会从 `*.github.io` 变为 `epub.zenheart.site`

**为什么**之前 curl 200 OK + 现在的 fail:有些 TLS 客户端(老 curl / 部分 `requests`)在 SAN mismatch 时**仅告警不阻断**(默认 `verify=False` 或 `check_hostname=False`),所以历史脚本/GHA 都返回 200,误以为健康;严格客户端(浏览器、Python `ssl.CERT_REQUIRED`、新 curl)直接拒绝。本仓审计工具的 stdlib `ssl.create_default_context()` 就是严格的——这才是"真"健康判定。

**怎么修**：
- 在 zenhHeart GitHub Org 控制台里把 `epub.zenheart.site` 加入 `sites-epub` 的 Pages 自定义域并勾选 Enforce HTTPS(本仓代码无法操作,需人工一次,约 5 分钟)。
- `epub.zenheart.gitee.io`:Gitee Pages 必须显式申请该自定义域并通过审核才会签单域 cert;否则**直接**从 README/书签/CNAME 文件里删 `epub.zenheart.gitee.io`,避免用户撞上不签 cert 的 404。
- `epub-zenheart-site.pages.dev`:Cloudflare Pages 项目已弃用,`*.pages.dev` 通配符仍然有效(8.1 测试可访),无需处理,残影 600s 缓存自然过期。
- `zenheart.github.io` 与 `blog.zenheart.site`:404,默认兜底仓已变;若不需要可忽略。

**怎么防止复发**:
- `tools/cname_audit.py` 列入 release 前置检查(CI "Validate EPUBs" 之后跑一次),SAN mismatch 立即 fail。
- 新增自定义域前,**先**勾 Enforce HTTPS 让 LE 签出 SAN cert,再用 audit 工具复验,才允许 commit。 存进语料（2026-08-31 gemini 重写）

**症状**：成品书目录（nav.xhtml/toc.ncx）一批标题是 `�` 垃圾字符，ncx 里还带 `\x08\x00\x00` 二进制前缀；用户报「书籍目录有乱码」。walk 门禁没拦——乱码文本长度超过 `empty_or_stub_body` 的 40 字符阈值。

**根因**：antigravity.google 对不带 `Accept-Encoding` 的 urllib 请求也返回 **gzip 压缩体**（`1f 8b 08` magic）。`http.fetch_text` 直接 `decode("utf-8", errors="replace")`，压缩字节里的非法序列全变成 U+FFFD 存进 corpus/pages——16 个 antigravity 页面（含 CLI 章节）标题与正文全是乱码。

**怎么发现**：对 nav.xhtml 做非 ASCII 字符盘点（`Counter` 出 167 个 U+FFFD 即实锤）；对 corpus 逐文件 `read_bytes().count(b"\xef\xbf\xbd")` + 查文件头定位压缩 magic，不要猜编码。

**怎么修**：`http.fetch_bytes` 请求头显式 `Accept-Encoding: gzip`（明确排除 stdlib 解不了的 brotli），响应按 `Content-Encoding`（或 gzip magic 兜底）用 `gzip.decompress`/`zlib` 解压后再返回。

**怎么防止复发**：任何源站可能强制压缩；新增 vendor 后对语料跑一次 U+FFFD/magic 扫描（`work/find_mojibake.py` 思路）。解压必须在 http 层做，语料层不可能恢复已丢失的字节。

---

## 13. markdown 表格行内压扁的围栏（coze，2026-09-16）

**症状**：check_epub 报某章 `leftover_markdown_fence`，但源页围栏不在独立行——`| ...正文... |```JSON |\`，围栏标记被压进**转义管道表的行内**。

**根因**：站点导出的 .md 把表格 + 单元格内代码块折叠成单行；pandoc 管道表逐格渲染，格内围栏变成字面 ``` 泄漏进正文。行级「裸围栏」正则（§8 的 `promote_markdown_fences`）匹配不到行内形态。

**怎么修**：对以 `|` 开头且含 ``` 的行，行内剔除 ```` ```lang ```` 标记（保留格内代码文本）——coze `cozeloop_create-dataset` 即此修法。手工语料修会被 refetch 带回（§4 规律），重抓后需重放。

**怎么防止复发**：新 vendor 门禁红 `leftover_markdown_fence` 时，先 repr 打印围栏行确认形态（独立行 vs 行内压扁），再选对应修法，不要盲改正则。

---

## 16. claude.com 博客从 Webflow 迁到 RSC：正文选择器与 canonical URL 一起换（2026-10-09）

**症状**：`claude.com/blog` 整体 308 到 `/resources/articles`；243 条博客路由的 `html_url` 全部指向已死的 `/blog/<slug>`，缓存里还是 9-16 的旧 HTML。`blog_article._collect_body_blocks` 的三个 Webflow 选择器在新页命中数全为 0（`blog_post_content_wrap` / `u-rich-text-blog` / `hero_blog_post_details`）。

**根因**：站点换框架，三处契约同时断：
1. **URL 契约**：`/blog/<slug>` → `/resources/articles/<slug>`，`normalize_blog_url` 只认老路径，收到的全是重定向；
2. **正文契约**：Webflow 的 `blog_post_content_wrap > .u-rich-text-blog.w-richtext` 外壳没了，但 `w-richtext` 这个 class 被保留下来挂在正文 div 上（新页 `article` → `BlogPostDetail-*-bodyWrap` → `grid-12` → `ArticleLayout-*-content` → `.w-richtext`，实测单块 3192 字）；
3. **元数据契约**：`.hero_blog_post_details` 是唯一的日期/作者来源，新页没有；但每篇都发了 `ld+json` 的 `BlogPosting`（`datePublished` / `headline` / `author`）。

**怎么发现**：先 `curl -sSL https://claude.com/blog | head` 看跳转，再用选择器逐个计数（命中 0 就是契约断了，不是内容空），最后 `soup.select_one(".w-richtext")` 验字数。

**怎么修**（`blog_listing.py` / `blog_article.py`）：
- `BLOG_PATH` 改成 `^(?:/blog|/resources/articles)/<slug>$`，`normalize_blog_url` 一律输出 canonical `https://claude.com/resources/articles/<slug>`——老链接和 sitemap `<loc>` 因此自然去重成同一个 URL；**route 仍是 `blog/<slug>`、group 仍是 `Blog`**，Blog-last 不变量不因 URL 迁移而破。
- `_collect_body_blocks` 的选择器链末尾追加 `article .w-richtext` 与 `.w-richtext`。链是「命中即返回」，老页面仍在前三个选择器上短路，行为不变。
- 新增 `_ldjson_article()`：展平 `@graph` 后找第一个 `BlogPosting/Article` 节点，作为 published / author / dek 的兜底；`CHROME_SELECTORS` 追加 `[class*="RelatedPosts-module"]` 等 CSS-module 子串选择器，清掉新页 chrome。

**枚举源要换**：新列表页只渲染 7 篇文章，`<a>`/payload 扫不到全量；`fetch_vendor` 本来就把 `sitemap.xml` 拼在 `blog_html` 后面，`extract_blog_urls` 的 `<loc>` 分支因此直接吃 sitemap——**根语言 `/resources/articles/` 下 257 条，列表页 7 条**。i18n 镜像（`/de/resources/articles/…`）由 host+路径前缀一起挡掉。

**怎么防止复发**：框架迁移期先验「选择器计数 + canonical URL 状态码」两个数，别先改代码；canonical 化只改 URL、不改 route/group，Book-last 与语料文件身份都不受影响。

---

## 17. SSR 里的博客 slug 消失后，sitemap 是唯一可靠枚举源（kimi，2026-10-09）

**症状**：`kimi_nav.parse_kimi_blog` 在 SSR 文本里扫 `/blog/<slug>`，实测归零，基线 21 条路由掉到 17 条。更隐蔽的是 `docs_url=https://www.kimi.com` 的首页**静默缩水**：只剩 8 个 `<a>`，产品家族里 `/agent-swarm` `/sheets` `/design` `/build` 全部不再出现在首页锚点里，`parse_docs_html` 就此少收 6 页——`fetch` 报 `ok:true`，不比对基线就看不出丢了东西。

**根因**：两个枚举面同时失效，而 kimi 的「产品页」根本不在 sitemap 的 `/docs/` 下——它在站点根。sitemap 只有 22 条 loc，其中一半是 `/en/*` 镜像。

**怎么发现**：拿 `git show <上一笔>:vendors/<id>/corpus/routes.json` 的路由数当基线，逐条 live 探；只看 `fetch` 的 `ok:true` 会漏掉这种静默缩水。

**怎么修**（`kimi_nav.py` 重写）：
- **枚举**：sitemap 根语言 `<loc>`（剔 `/en/*`、`/zh/*` 镜像）∪ 首页锚点 ∪ `/products` 产品家族页链接爬取。第三个来源是关键——`/code` 与 `/products/kimi-work` 只在 `/products` 上有链接，首页和 `/docs` 都没有；且 Next.js 导航一部分以转义 JSON 形式存在，锚点正则和 payload 正则都要扫。
- **canonical**：`/blog/<slug>` 现在 302 到 `/en/blog/<slug>`，博客路由一律用 `/en/blog/<slug>`，`/websites` 302 到 `/build`，路由改名为 `build`。
- **索引页斜杠**：`/products` `/features` `/ai-models` `/academy` 只对 `/hub/` 形式返回 200，裸 `/hub` 是 308——`KIMI_INDEX_PATHS` 显式补尾斜杠。
- **范围**：`KIMI_OUT_PREFIXES` 把 `/capabilities` `/use-cases` `/showcases` `/resources`（SEO 用例与内容营销 hub）、`/solutions` `/business` `/membership`（销售与定价）逐条列出，排除是可审计的而不是隐式的。前缀带不带尾斜杠语义不同：带斜杠覆盖子树和自己的索引页，不带只覆盖自身与子路径。

**怎么防止复发**：新增/复测 vendor 时，枚举源至少要有两个（sitemap + 一个产品家族页），并在报告里写清 before→after 路由数；路由改名要连同 301/308 的 `Location` 一起核对，别只改名字。

---

## 18. 98MB 门禁下压体积：递归重压直到每张图都在阈值内（zencoder，2026-10-09）

**症状**：zencoder 语料图 266MB，EPUB 远超 CI 的 98MB 门禁，`pack` 能在本地跑完但 push 阶段才炸。

**根因**：`shrink_corpus_images.py` 的默认档（>400KB 转 JPEG q80、宽≤1400）压一轮仍有超限图留在包里；zencoder 一次 refetch 带回 7380 张博客图，单轮压不下来。

**怎么修**：**递归重编码**——每轮重新统计仍超过阈值的图，按更小的宽/更低的质量再压一轮，循环到没有超限项。2026-09-16 实测：递归 JPEG 重编码 720px/q65，盘上省 1.07GB，`zencoder.epub` 266.3MB → 48.5MB，门禁通过，章节数不变。每轮都要同步 `image-map.json` 的 value 与文件名扩展名（URL 不变，页面源零改动）。

**怎么防止复发**：CI 的 98MB 门禁是最后一道，体积要在本地 `pack --id <id>` 就看到；重压脚本要幂等——同一张图重复压只会掉画质，不会掉体积。

---

## 19. 语料里的示例 token 与 GitHub push protection（2026-10-09 处置流程）

**症状**：`git push origin main` 被 GH secret-scanning / push protection 拦下，命中路径在 `vendors/<id>/corpus/**`。

**处置流程**（与 §4 同源，这里是完整闭环）：
1. **先本地扫再推**：`git diff --cached | grep -nE "xai-[A-Za-z0-9]{20,}|sk-ant-[A-Za-z0-9_-]{20,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{30,}"`。命中行号就是待替换位置。
2. **就地替换占位符**：保留厂商前缀的形状（`xai-YOUR_API_KEY_HERE`），让文档示例仍然可读，同时不匹配任何 key 正则。
3. **`git commit --amend --no-edit`** 就地改写，**不要**追加一笔「修 token」的提交——历史里那笔仍然会被扫描。
4. **重推**；仍被拦则回到第 1 步（push protection 的命中是一次性全部返回，不是逐个）。
5. **接受「会被 refetch 带回」**：手工替换会被下一次 `--refetch` 覆盖（§4 规律）。要么把该页记进「每次 fetch 后重放」清单，要么每轮 fetch 后跑 `scripts/sanitize_corpus_html.py` 复查。**不要**为此改适配器去剥离语料里的示例——示例代码是文档价值的一部分。

**怎么防止复发**：把第 1 步的扫描放进提交前自检清单，和封面标题门禁、`file vendors/<id>/icon.png` 魔数校验并列。

---

## 20. 导航折叠导致的静默掉页：枚举必须有两个面（minimax，2026-10-20）

**症状**：minimax 书 56 → 55 章，`minimax-iomodels-text`（M2.5）与
`minimax-iomodels-text-m27`（M2.7）两页消失，`fetch` 仍报 `ok:true`。

**根因**：`minimax_nav.parse_minimax_docs` 只扫 `/models` 页的 `<a href>`。
站点把模型子菜单改写成 Next.js flight payload 里的
`{\"title\":\"MiniMax M2.7\",\"link\":\"/models/text/m27\"}`，**锚点里不再有这两条**——
但两页线上仍是 200，payload 里也仍然列着。单一枚举面被折叠 = 静默掉页。

**怎么发现**：拿 `git show HEAD:vendors/<id>/corpus/routes.json` 的路由数当基线逐轮对比
（§17 同一规律）；再对掉掉的路由做 live 探——`200` 说明是枚举漏了，不是页面没了。

**怎么修**：`MODEL_PAYLOAD_LINK` 正则从 payload 里同时抓 `title`+`link` 对，
与锚点面**取并集**再生成 route（route 命名规则不变，旧语料文件身份不受影响）。

**怎么防止复发**：枚举源至少要有两个（锚点 + payload / sitemap / 产品家族页），
并把 before→after 路由数写进日报。改动后必须重算 `fingerprints.json`
（§19 之外的第三条链：语料字节变了而指纹没变，下一轮会重抓并覆盖手工修补）。

---

## 21. 源站 403 挑战页 → 0 字节语料 → 打包门禁 "doc body is empty"（zencoder，2026-10-20）

**症状**：CI Build EPUB 在 "Pack catalog vendors (offline)" 步失败，报
`broken images or unlinked titles` / `doc body is empty`；但 `fetch` 全绿。
本机 `pack --id zencoder` 复现：只有 `get-started/community-support` 一页炸。

**根因（两层）**：
1. `docs.zencoder.ai` 对本机代理节点整站返 Cloudflare 挑战页（403 + "Just a moment..."）。
   `http.fetch_bytes` 对 403 重试 3 次后抛异常，`fetch_source` 把两个异常都吞掉、
   返回 `""`。
2. `compile.load_one` 无条件 `dest.write_text(text)` → 写出一个 **0 字节**语料文件，
   同时该路由仍留在 `routes.json` 里。打包时 `page.extract_page` 对空正文抛
   `ValueError("doc body is empty")`，`run_pack` 记 `ok:false` → `cmd_pack` 退出码 1。

**怎么发现**：`git log` 显示该路由是**上一轮**新增且当轮没推送——所以当轮 CI 从没
pack 过它，问题延迟到下一轮才暴露。**没推送的语料提交 = 没被 CI 验过**。

**怎么修**（`compile.py`，fetch 侧，不改打包器语义）：
- `load_one`：fetch 回来空正文时，**不覆盖已有的好缓存**（站点临时故障不该毁掉好语料）；
  没有好缓存就删掉空文件，把路由交给上层丢弃。
- `fetch_vendor`：正文为空的路由从 `entries`/`routes.json`/`sources` 里一起剔掉
  （0 字节章节会让门禁每轮都红，而源站仍会在 llms.txt 里继续广告这个路由）。

**怎么防止复发**：
- 语料里不允许有 0 字节页：`find vendors/*/corpus/pages -name '*.md' -size 0` 应为空。
- 源站整站 403/挑战时，抓取会「静默成功」但正文为空——**路由数与正文数要分开核对**。
- 改 `compile.py` 会在 `PACKER_FILES` 里，**12 本书全部重打**；改之前先本地
  `pack --id <id>` 逐本验（`pandoc` 在 `/usr/local/bin/pandoc`）。

---

## 22. srcset 按逗号切分 → 伪图片 URL → 抓取空转（grok，2026-10-20）

**症状**：`fetch --id grok` 挂 23 分钟才返回，`fetched=0, skipped=337`（语料其实
一点没变）。抓取期间 `corpus/images/` 一张新图都不落地，进程 90% 时间卡在
`_ssl__SSLSocket_do_handshake`，`lsof` 里堆满到 Clash 代理 7890 端口的
CLOSE_WAIT 连接。

**根因**：`images.collect_image_urls` 把 `srcset` 按 `,` 切：
```python
for part in srcset.split(","):
    token = part.strip().split(" ")[0]
```
但 xAI 的 CDN URL **路径里就带逗号**：
`https://media.x.ai/cdn-cgi/image/fit=scale-down,onerror=redirect,f=auto/v1/website/hero.jpg`
于是每个图被切成 3 段，后两段被 `normalize_image_url` 拼成**伪 URL**：
`https://docs.x.ai/<当前页路径>/onerror=redirect`、`.../width=320`、`.../height=320`。
这些伪 URL 一律 403/404，每条走满 3 次重试。grok 语料引用 2460 个图片 URL，
其中 **1354 个**是这类伪 URL —— 一次 grok 抓取凭空多出 1350 次无效网络请求。

**怎么发现**：
- `lsof -nP -a -p <pid> -iTCP` 看连接数是否只涨不落；
- 把「页面引用的图片 URL」和「`corpus/image-map.json`」做差集，多出来的就是伪 URL；
- 直接 `curl` 一个伪 URL 看状态码（403/404 + 路径里带 `onerror=redirect`）。

**怎么修**（`images.py`，**改前先本地 `pack --id <id>` 逐本验**）：
srcset 必须按 WHATWG 规范解析——**URL 以空白结束，不是以逗号结束**：
```python
tokens = srcset.split()
i = 0
while i < len(tokens):
    url = tokens[i]; i += 1
    if url.endswith(","):
        url = url.rstrip(",")
    else:
        if i < len(tokens) and not tokens[i].startswith(","):
            i += 1                      # descriptor（如 640w）
        if i < len(tokens) and tokens[i].startswith(","):
            i += 1
    yield url
```

**怎么防止复发**：新增/复测 vendor 时，若其图片 URL 含 `,`（Cloudflare
`cdn-cgi/image/fit=...`、某些 Vercel/Shopify 变体），抓取耗时会异常；
抓取超过 10 分钟没新图落地时，先查是不是伪 URL 撑起来的。`images.py` 在
`PACKER_FILES` 里，改动会让 12 本书全部重打。

---

## 23. 打包键被噪声搅动 → 每天白重打 9~11 本书（2026-10-20）

**症状**：CI Build EPUB 每轮都要 20+ 分钟（pack 15 分钟），即使当天只有 1 本书
的内容变了。逐本比对 `git diff HEAD -- vendors/<id>/corpus/` 才发现：
**9 个厂商的 `corpus/image-map.json` 与 2 个厂商的 `corpus/llms.txt` 变了**，
但内容其实一个字没变。

**根因（两处）**：
1. `compile.py` 写 image-map 用 `map_path.write_text(json.dumps(image_map, indent=2))`
   —— **不写结尾换行**，而仓库里已提交的文件都带换行。于是每轮 fetch 都把
   9 个厂商的 image-map 末尾换行剥掉，git 就报「已修改」。
2. `corpus/llms.txt` 存的是站点索引页原文，里面嵌着 **Next.js build id 与
   `dataUpdatedAt` 时间戳**（kimi：`dataUpdatedAt:1792429889639` → `1792445408414`；
   minimax：`21:20:37.138Z` → `21:31:33.832Z`）。每轮必然变。

而 `pack_cache.vendor_pack_key` 会 **哈希 corpus 下每一个文件**
（`for path in sorted(p for p in corpus.rglob("*") if p.is_file())`），
所以这两种噪声都会改打包键 → 整本书重打。skill 里「语料没变的书复用上次 EPUB」
的意图被噪声打穿了。

**怎么发现**：`git diff --name-only HEAD -- vendors/<id>/corpus/` 列出变化的
corpus 文件；再用 `head.endswith(b"\n")` 与 `json.loads()` 比对内容是否真变。

**怎么修**：
- 立刻可用（不改代码）：fetch 后把**只有结尾换行差异**的 image-map.json 恢复成
  HEAD 的字节（`git checkout --`），把只差 build id/时间戳的 llms.txt 也恢复——
  两者都不参与打包内容（`pack_vendor` 不读 llms.txt；image-map 只存映射关系）。
  这样当天只有真变了的书会重打。
- 根治（要动 `compile.py`）：`map_path.write_text(json.dumps(image_map, indent=2) + "\n")`；
  llms.txt 的噪声要么在写盘前抹掉，要么把 `corpus/llms.txt` 排除出打包键。
  **改 `compile.py` 属于 `PACKER_FILES` 变更 → 12 本书一次性全部重打**，
  按 §21 的要求先本地逐本 `pack --id <id>` 验。

**怎么防止复发**：日报里报告「哪几本会重打」（= 真有 corpus 内容变化的那几本），
而不是「fetch 了几个厂商」；两者不是一回事。

---

## 24. fingerprints 重算要用「活跃路由」，不是「全部页面文件」（2026-10-20）

**症状**：`workflow.md` 的指纹重算片段用
`(corpus/"pages").glob("**/*.md")` 全量枚举，于是把**孤儿页**（路由早已从
`routes.json` 删除、但 `.md` 还留在磁盘上）也写进 `fingerprints.json`。
而 `fetch_vendor` 的 `save_fingerprints` 只写**活跃路由**（`sources` 的 key）。
两套语义打架：跑完维护脚本后，路由数 500 的 cursor 会拿到 505 条指纹。

**为什么重要**：`fetch_vendor` 写指纹时按活跃路由裁剪，等于每轮自动清理孤儿指纹
（2026-10-20 一次清掉 120 条：gemini 29 / zencoder 25 / grok 23 / manus 15 /
tencent 9 / claude 7 / cursor 5 / kimi 5 / minimax 2）。但维护脚本的重算片段
会把它们**加回来**，两轮之间反复横跳，diff 全是噪声。

**怎么修**：重算指纹时按 `routes.json` 的活跃路由取页面，别 glob 全部文件：
```python
routes = {r["route"] for r in json.loads((corpus/"routes.json").read_text())}
fp = {r: content_hash((corpus/"pages"/f"{r}.md").read_text(errors="replace"))
      for r in sorted(routes) if (corpus/"pages"/f"{r}.md").is_file()}
save_fingerprints(corpus.parent/"fingerprints.json", fp)
```

**怎么防止复发**：删指纹前先确认该 key 不在 `routes.json` 里——**指纹数应等于
活跃路由数**；对不上就是有孤儿。注意 `corpus/pages/` 里的孤儿 `.md`（2026-10-20
共 9 个厂商 120 个，约 2.7 MB）目前无人清理：它们不进打包内容（`pack_vendor`
按 `routes.json` 出章），但仍参与打包键哈希。

---

## 25. 本机 pack 与 CI pack 会分歧：gemini 本地出「塌陷书」，CI 出正常书（2026-10-21）

**症状**：本地 `pack --id gemini` 报 `ok:true, chapters:500`，但成品只有 1.9MB /
3 个 xhtml / 1257 个 section / 219 张图；同一天 CI 产出的线上 `gemini.epub` 是
24.3MB / 10 个 xhtml / 5506 个 section / 883 张图。本地正文只剩 **17%**。

**根因**：不是语料问题，是**本机 pandoc（3.12.1）与 CI pandoc 的 HTML reader 行为差异**。
gemini 语料是 devsite 系整页 HTML，`book.html` 里大量重复 id（pandoc 打出成百条
`Duplicate identifier 'whats-next' / 'next-steps' / 'antigravity-cli'` 警告），
本地 pandoc 3.12.1 对这种嵌套结构会塌成单章并丢掉大部分图；CI 的 pandoc 正常分章。
**A/B 证据**：把上一笔提交（语料完全相同的前一天）checkout 到独立 worktree 用同一条
命令打包，产物字节数与 section 数几乎完全一致（1,631,230 text bytes / 1257 sections
两边相同）——证明与当天语料改动无关。

**怎么发现**：别只看 `pack` 返回的 `ok:true`；要**同时看产物体积与 xhtml 数量**。
`walk_chapters` 在塌陷书上会报 `chapter_count 0 / fail_count 0 / ok True`——**空跑也绿**，
所以 `check_epub.py` 在本地 gemini 上是假通过。

**怎么防止复发**：
1. 本地 pack 预演只对 **cursor / grok / claude** 等可信；**gemini 只能由 CI 判**。
   2026-10-21 实测：cursor 27.5MB/502 章、grok 47.7MB/338 章、claude 52.1MB/505 章，
   与线上体积一致；只有 gemini 塌。
2. 预演结论不要外推到 gemini：CI 才是门禁，gemini 的健康度以 CI 产物为准。
3. 排查「本地包变小」时，先做 worktree A/B（`git worktree add --detach` 上一笔提交
   再打包），能立刻区分「语料改坏了」与「工具链分歧」。

> **2026-10-25 更正**：本节把根因归给「本机 pandoc 与 CI pandoc 的 reader 差异」，
> **这个判断是错的**。真正的根因是语料里的 `role="main"`（见 §28）——它让
> pandoc 的 reader 丢弃标题前的所有内容。2026-10-25 实测 CI 同样塌陷，
> 且在打包器里删掉 `role="main"` 后，**本机 3.12.1 也能打出 24.5MB 的正常书**，
> 本机/CI 的「分歧」并不存在。§28 另附了逐值实测表与 3 分钟复现脚本。

---

## 26. srcset 逗号切分 bug 的影响面已量化，修法待择时（2026-10-21）

**状态**：§22 的 WHATWG srcset 解析修法**仍未落地**，`images.py` 仍是
`for part in srcset.split(",")`。2026-10-21 实测 grok 抓取耗时 **1508s（25 分钟）**，
`fetched=1, skipped=337`，全程零新图落地。

**影响面（按 image-map 实测统计，逗号 URL 只在两个厂商）**：

| 厂商 | 图片总数 | URL 含逗号 | 形态 | 修 srcset 后的净效果 |
|---|---|---|---|---|
| grok | 1974 | 274 | `media.x.ai/cdn-cgi/image/fit=scale-down,onerror=redirect,f=auto/...` | 去掉伪 URL（每轮约 1350 次无效请求） |
| minimax | 371 | 144 | `filecdn.minimax.chat/...?x-oss-process=image/format,webp`（逗号在 query） | 保住完整 URL，可能多收几张 webp 变体 |
| 其余 10 家 | — | 0 | — | 解析结果与现状**完全一致** |

**为什么还没改**：`images.py` 在 `PACKER_FILES` 里，一改就是 **12 本书全量重打**
（CI 约 25~30 分钟），而且会让从未近期重打的书也进一次打包通道——收益是每天省 20 分钟
抓取时间，代价是一次全站重建 + 未预期回归风险。属于需要显式择时的运维决策，
不适合在例行增量抓取里顺手做。

**怎么择时**：建议单独一个「只做这件事」的变更窗口：改 `images.py` → 本地
`pack --id grok` 与 `pack --id minimax` 验体积（grok 线上 47.4MB、minimax 26.5MB，
离 98MB 门禁都很远）→ 提交 → 盯 CI 全量重打 → 确认 12 本都绿再收工。

**2026-10-11 补充判据（先问「为什么大」，再选杠杆）**：本节教的是**压图**，
但它只在「路由合法、只是图多」时成立。kimi 那一轮语料涨到 61.4MB 文本 +
139.2MB 图片，EPUB 136.3MB——原因是 `/resources` 收了 135 条路由，其中 24 条是
程序化 SEO 落地页。此时压图要压 5 轮还踩到 JPEG 误删 bug，而**砍路由**一次
就回到 192→95 章、39.75→21.01MB，一张图都没压。

> **判据**：体积超标时，先按范围铁律过一遍路由，数 out-of-scope 占比。
> **out-of-scope > 10% → 范围问题，砍路由；路由全合法 → 压图。**
> 更早的信号：**语料字节数相比上一轮涨了一个数量级，必然是新收了不该收的**，
> 此时停下来查枚举，不要进压缩循环。

---

## 27. 导航控件从 `<select>` 换成客户端渲染的 island：codex 抓取整体断掉（2026-10-25）

**症状**：`fetch --id codex` 直接抛 `Codex six-section nav select not found`，
不是 0 路由而是**整个厂商抓不到**；同一时刻 curl `learn.chatgpt.com/docs` 却是 200。

**根因**：站点把六个分区的下拉框从原生 `<select>` 改成了客户端渲染的
`MobileContextDropdown` astro-island。**变的是「变体 → 分区名」这份映射的载体，
不是变体本身**——`data-variant-id`（`mobile-nav-tab-3-variant-N`）与
`data-mobile-nav-variant-content` 面板原样保留，映射搬进了 island 的 `props`：

```
props="{"options":[1,[[0,{"value":[0,"mobile-nav-tab-3-variant-0"],
                           "label":[0,"Overview"]}], ...]]}"
```

**怎么发现**：先分清「网络挂了」还是「解析契约断了」——`curl` 同一 URL 通、fetch
抛的是解析异常，就不是网络问题；再数 `<select>` 命中数（0）与
`[data-mobile-nav-variant-content]` 命中数（31），面板还在、选择器没了 = 载体换了。

**怎么修**（`codex_nav.py`）：`_variant_sections()` 先走老 `<select>` 分支，
取不到再读 island 的 `props`（astro 把 prop 序列化成 `[type, value]`，数组是
`[1, [...]]`、元素是 `[0, {...}]`，所以 label/value 都要再剥一层）。

**关键点：页面有 4 个下拉框**（API docs / plugins / Codex / blog），
必须**按 label 集合挑** Codex 那一个（`{Overview, Features, Administration}`），
不能取第一个——tab-1 的第一个下拉框是 API 文档的。

**怎么防止复发**：
- 枚举源保持两个面（§17/§20）：`/docs/` 路径仍由 `llms.txt` 决定，
  `canonicalize()` 只改 URL 不改 route/group，语料文件身份不受迁移影响。
- 改动前做 A/B：`git show HEAD:sites_epub/codex_nav.py` 与新版本对同一 fixture
  跑一遍，输出必须逐条相同（本次 144 条全同），再加一条针对新载体形态的回归测试。
- `codex_nav.py` 在 `PACKER_FILES` 里 → 改它 **12 本书全量重打**，
  一次性代价约 25~30 分钟 CI（workflow timeout 45 分钟，够用）。

---

## 28. gemini 的书会「塌陷」成一章：根因是 `role="main"`，不是 reader 的页数上限（2026-10-25）

**症状**：CI 全绿、书也发布了，但线上 `gemini.epub` 只有 **1.9MB / 4 个 xhtml /
1246 个 section / 0 个 h2 / 0 个 doc-page**，正文全挤在一个 `ch001.xhtml` 里；
正常形态是 ~24.5MB / 9 个内容 xhtml / 501 个 h2.page-title / 501 个 doc-page。
目录、章节、切页全废，而用户拿到的是「成功发布」。

**根因（已坐实）**：**pandoc 的 HTML reader 会把带 `role="main"` 的元素当成
「文档正文」，并把它之前的全部内容丢掉。** 塌陷书 `ch001.xhtml` 的开头就是
铁证：

```html
<body epub:type="bodymatter">
<section id="gemini" class="level1 unnumbered">
<h1 class="unnumbered">Gemini</h1>
<div id="hcfe-content" role="main" tabindex="-1">      <!-- ← 元凶 -->
```

`role="main"` 出现在 **body 的第一个元素**上，于是 reader 把它之前的
打包器结构全部丢弃：`<section class="doc-group">` 包装、每页的
`<h2 class="page-title">`、以及每页的 `<div class="doc-page">`。
结果就是：0 个 h2、0 个页面单元、正文全糊成一坨。

**为什么只有 gemini 中招**：gemini 的 support.google.com 页面（176 页）带
`role="main"`；其余厂商带的是 `role="navigation"` / `banner` / `region` /
`dialog` / `presentation` 等，**实测这些都不会触发 reader 丢内容**。
对 pandoc 3.12.1 逐值实测（把元素放在标题前，看标题还在不在）：

| 触发丢标题 | 不触发 |
| --- | --- |
| `role="main"` | `role="navigation"` `banner` `contentinfo` `complementary` `search` `region` `dialog` `alert` `status` `tab` `tablist` `menu` `menubar` `toolbar` `article` `group` `img` `presentation` `list` `listitem` `button` `link` `heading` `none` `document` |
| `<main>` 标签 | `id="main"` `id="content"` `id="main-content"` |

（`<main>` 标签另有它自己的坑，但打包器早就把 `main`/`article`/`section`
降级成 `div` 了，见 `page.py`。）

**修法（放在打包器，不放语料）**：`sites_epub/page.py` 的
`sanitize_body_html()` 里删掉 `role="main"`（token 感知，`role="main
navigation"`、`role="MAIN"` 一并删）。改在打包器而不是语料，是因为
**语料每次增量都会重新抓回来**，只在语料上删等于埋雷。`page.py` 在
`PACKER_FILES` 里 → 12 本书全量重打（约 25~30 分钟 CI）。

**顺带补上门禁盲区**：这次塌陷书**两次**发布都过了 validate，因为
`walk_chapters` 在塌陷书上照样报 `chapter_count 0 / fail_count 0 / ok True`
（`div.doc-page` 全没了 → 一个页面单元都找不到 → 空跑 → 绿的），
`check_epub.py` 也就跟着放过，98MB 门禁只管上限不管下限。
现在 `check_epub.py` 会拿 `vendors/<vendor>/corpus/routes.json` 的条数当
**下限**去卡页面单元数：0 个页面单元直接 FAIL，条数对不上也 FAIL。

**怎么发现**：不要看 CI 结论，要看**产物体积与 xhtml 数量**（§25 的规矩）。
最快的判据是 `git/trees` API 对比两次部署的 epub 大小——
`curl https://api.github.com/repos/<o>/<r>/git/trees/<gh-pages-sha>` 不下载文件
就能拿到每个 epub 的字节数。本次 12 本里只有 gemini 从 24.5MB 掉到 1.9MB。

**怎么复现（本地 3 分钟）**：拿一页带 `role="main"` 的语料，按打包器的形状
拼出 `<div class="doc-group"><h1>..</h1><div class="doc-page"><h2 class="page-title">..</h2>{body}</div></div>`，
喂 `pandoc -f html -t native`：stdout 里有 `doc-group` / `page-title` 才算健康。
本次 176/176 页在删 role 前全部塌陷、删 role 后 0 页塌陷。

**怎么防止复发**：
- **每次增量后都比对 epub 体积**（部署前后各一次），别等用户发现书坏了。
- 打包器里凡是「reader 语义」类的坑，都要用**逐值实测**确认触发集合，
  别凭 ARIA 规范推断（本次差点把 20 个 role 全删）。
- 语料侧根治方向（可选）：gemini 改用 devsite 的 `.md` 双生页（站点有），
  或按 `data-markdown-export` 剥掉整页外壳，别把 devsite 的整页 HTML 当正文存。
- **注意**：`!vendors/*/corpus/**` 这条 gitignore 取反会把 `.DS_Store` 一起放进来，
  已在 2026-10-25 追加 `**/.DS_Store` 重新忽略。

**与 §25 的关系**：§25 记的是「本地 pack 塌陷、CI 正常」，当时猜是「reader 页数
上限」。本次证明 **CI 也塌陷**，而根因与页数无关，是 `role="main"`。
结论要修正为：**塌陷是语料形态 + reader 能力共同决定的，不是某一端的 bug**；
§25 的「本地/CI 分歧」多半也是同一批 `role="main"` 页面在不同 pandoc 版本上的
表现差异，而不是真正的版本差异。

---

## 29. 产品换域名 → 整组章节被静默删掉（minimax，2026-10-26）

**症状**：`fetch --id minimax` 报 `ok:true, fetched=0, skipped=57, entries=57`，
路由数 58 → 57，`MiniMax Code` 这一整个 group 消失，`scope_gate` 报
`route shrinkage 58 -> 57`。**fetch 全绿，不比对基线就发现不了。**

**根因（两层叠加，缺一不可）**：
1. `minimax_nav.py` 的 MiniMax Code 章节是**硬编码种子 URL**
   （`for u in ("https://code.minimax.io/download",)`），不是从导航里枚举出来的——
   所以 §21 的「空正文丢路由」规则会直接把它丢掉，**没有任何备份枚举面能救它**。
2. 产品本身没下线，只是**换了域名**：`code.minimax.io` 整个子域现在返 nginx 404
   （`https://code.minimax.io/` 根路径也是 404），而
   `https://agent.minimax.io/download` **标题一字不差**：
   `Download MiniMax Code for macOS & Windows | AI Coding and Work`。
   `www.minimax.io/models` 里仍然链着 `code.minimax.io/download`（站点自己没改）。

**怎么发现**：
- 路由数 vs HEAD 基线逐轮比对（§17/§20 同一规律）；
- 丢掉的路由做 live 探：`curl -sL https://code.minimax.io/download` → 404，
  body 是**裸 nginx 404**（`<center><h1>404 Not Found</h1></center>`），
  不是应用自己的 404 页 → 说明是**子域/网关层**的问题，不是页面被删；
- 换 UA、换 IP 都一样 → 不是反爬；
- 找同产品的**新域名**：从 `www.minimax.io/models` 的链接里扫出
  `agent.minimax.io/download`，比对 `<title>` 完全一致 → 确认是迁移不是下线。

**怎么修**：把种子 URL 改成新域名，并保留旧域名作 fallback（第一个取到正文的胜出）。
`route` / `group` / 标题规则都不变 → 语料文件身份与章节数稳定。

**怎么防止复发**：
- **硬编码种子 URL 是单点故障**：它没有「第二枚举面」兜底，改域名/下线都会直接
  删掉整节。新增这类种子 URL 时，务必同时准备一个 fallback 域名。
- 丢路由时先判「**是不是空正文被丢**」（日志会打印 `dropped N route(s) with
  empty body`）。空正文被丢 ≠ 路由该消失：可能是源站临时故障（§21），
  也可能是域名迁移（本文）。**先 live 探 + 比对标题，再决定是删还是改种子**。
- 判据固化在 `scripts/scope_gate.py`：`route shrinkage` 直接报 PROBLEM。

---

## 30. 本地算的打包键 ≠ CI 算的：「要重打几本」可以是测量假象（2026-10-26）

**症状**：本轮只有 minimax 一个厂商真有内容变化，但**本地**算打包键得出
「11 本要重打、1 本复用」。按这个结论下判断会误判成大改。

**根因**：`vendor_pack_key` 哈希 `corpus/` 下**每一个文件**，而
`corpus/docs.html`、`corpus/blog.html` 被 `.gitignore` 忽略（fetch 每次写的
路由发现快照），`.DS_Store` 也被 `**/.DS_Store` 忽略。
**本地工作树里有、CI 的 checkout 里没有** → 两边哈希的输入不同 →
本地键和 CI 键必然不等。本机还有 `vendors/gemini/corpus/**/.DS_Store` 同理。

**怎么发现**：在 `git worktree add --detach /tmp/x HEAD` 的**干净 worktree** 里
算键 → 12 本全部与线上 `pack-hashes.json` 一致；同一份代码在主工作树里算 →
11 本不等。差异文件用 `comm` 对比两个 worktree 的 `corpus` 文件清单即可定位。

**怎么防止复发**：
- 判断「哪几本会重打」**要么在干净 worktree 里算，要么只信 CI 结论**，
  不要拿主工作树的本地键下结论。
- 算键时要用 `git ls-files -z` 取文件清单：**非 ASCII 文件名**（`git ls-files`
  默认会 C-quote 成 `"...\345\217\221..."`）会让集合比对静默失配，
  凭空造出「这一本要重打」的假象（本次 tencent / zencoder 就是这么被骗到的）。
- 真正的噪声源另见 §23：`image-map.json` 末尾换行、`docs.html`/`blog.html` 的
  部署号、`llms.txt` 的 build id。已由 `scripts/restore_corpus_noise.py` 自动抹平。


## 31. 定位「整本塌陷」的诊断脚本：按页切，不要按字节切（2026-11-02）

**症状**：§28 定位到 `role="main"` 是塌陷根因后，想再写个脚本**自动**报出
「哪一页让整本书塌了」。第一版按**字节偏移**二分，跑到最后只剩一个候选页时：
`half = len(chunk) // 2` 变成 0 → 空的一半被 `continue` 跳过 → 另一半还是
**同一个页面** → 于是反复重测同一页。空转 26.6 小时（358,113 次）也没出结论。

**根因**：二分的前提是**每次都能切成两半且两半都更小**。只剩一个元素时，
「再切一半」得到的还是它自己，终止条件缺失。

**怎么修**：`scripts/bisect_pages.py`（本仓新增）改了两点——
1. **按页切，不按字节切**：候选集是**页面列表的前缀**，每个前缀都用打包器
   自己的 `grouped_html()` 拼成**一份完整合法文档**。截断的字节片段可能
   因为不合法而被误判成「塌陷」。
2. **只剩一个候选 = 答案**：单元素候选**直接测、绝不再拆**。前缀是否塌陷对
   「包含多少页」是单调的（二分成立），第一个塌陷的前缀其**最后进入**的那页
   就是元凶。

**验证**：同一个 gemini 语料，修复前空转 26.6h；修复后 **246 秒**跑完并报出
`trigger page = gemini-app/13275745`，且 `--scan` 全量扫出 **120 个**塌陷页
——与 §28 记录的 176 个 `role="main"` 页面量级吻合（§28 记的是抓取快照，
本次是修好后的语料）。当前语料（513 页）跑同一脚本：h2=513 / doc-page=513 /
无 trigger，说明 §28 的修复已生效。

**怎么防止复发**：
- 任何二分/分治脚本都必须写死**终止条件**，且用「候选集只剩一个元素」做
  显式分支——不要指望它能被再切一半。
- 退出码要能当门禁用：**0 = 干净、2 = 发现元凶、1 = 用法/环境错误**。
  不要让「没找到」和「出错」共用一个非零码。
- 诊断脚本本身要有回归测试（`tests/test_bisect.py`）：用**注入的 probe**
  跑搜索算法，不依赖 pandoc 逐候选真跑，既快又能覆盖「元凶恰好是最后一页」
  这个曾经死循环的形状。


## 32. 站点封面被误删 → 线上一直挂破图，且没有任何门禁会报（2026-11-02）

**症状**：线上 `epub.zenheart.site` 的「从 Cordis 到 DeepSeek Harness」条目
封面是**破图**。`catalog.json` 里 `deepseek-harness` 写着
`"cover": "covers/deepseek.png"`，但这个文件在仓库里**不存在**。

**根因**：2026-09 的「去掉 API 平台书」那次改造（0e2c29bf）把
`covers/deepseek.png` 连带删了——它以为这个封面属于被砍掉的 **deepseek
vendor 书**；但这个封面其实属于 **deepseek-harness 这本「源码书」**
（`kind: "site"`，链接到 dh.zenheart.site 的外部站点）。
vendor 书被砍 ≠ 源码书的封面该删，两者在目录里恰好重名。

**为什么没人发现**：
1. `catalog_html.write_site()` 拷封面时是 `if src.is_file():` —— **文件不在就
   静默跳过**，不报错。
2. CI 的门禁只校验 `dist/*.epub`（EPUB 内部），**从不校验 `site/` 里的
   资源引用**。EPUB 全绿，站点照样挂破图。

**怎么修**：
- 从历史里把封面原样恢复：`git checkout <删除前> -- covers/deepseek.png`
  （本次恢复的 blob 与删除前**逐字节一致**，不是重画）。
- 加门禁 `scripts/check_site.py`：把 `site/index.html` 里 `const BOOKS`
  的每个**本地**引用（`href`/`cover`/`docsUrl`/`blogUrl`）逐个解析，
  解析不到就**失败**；同时核对「目录里有的书」与「目录里列的书」一致。
- 在 CI 的 `catalog --dest site` 之后立刻跑这个门禁（**必须在写 gh-pages
  之前**）。

**怎么防止复发**：
- 改 catalog 时，**封面引用与封面文件要一起改**。删 vendor 书时先确认
  `covers/<id>.png` 有没有**别的** `kind: "site"` 条目在用。
- 凡是「拷贝资源到输出目录」的地方，**缺文件要报错，不能静默跳过**——
  静默跳过正是破图能上线的原因。
- 站点侧的门禁和 EPUB 侧的门禁是**两套**：EPUB 全绿不代表站点没有破图。
  每次新增输出目录（`site/`、`icons/`、`covers/`）都要配一个引用完整性检查。


## 33. 本机 pandoc ≠ CI pandoc：同一份语料同一份打包器，产物却不同（2026-11-02）

**症状**：本机（pandoc **3.11**）离线重打包 claude，`check_epub.py` 报
`FAIL ... #plugins/mods/interface leftover_markdown_fence`——章正文里漏出一个
``` 围栏。线上那本（CI 打的）**同一章没有这个缺陷**，`check_epub.py` 全绿。

**A/B 证据（关键：先排除语料和打包器）**：
- `git diff b008800b..origin/main -- vendors/claude/corpus/` → **空**
- `git diff b008800b..origin/main -- sites_epub/<13 个 PACKER_FILES>` → **空**
- 语料页 `plugins/mods/interface.md` 自 2026-10-09 起**没改过**；
  用两个 revision 分别抽取，`body_html` 的围栏数与长度**完全一致**（1 个 / 60041 字符）。

**所以语料和打包器都不是变量**，唯一的变量是 **pandoc 版本**：
CI 用 ubuntu apt 的 **pandoc 3.7.0.2**（`apt-get install pandoc`），
本机是 **3.11**。3.7 把那段缩进围栏读成代码块（标记落进 `<code>`，prose 干净）；
3.11 把它当普通段落，标记留在 `<p>` 里 → prose 里出现 ``` → 门禁命中。

**怎么防止复发**：
1. **门禁结论按「谁的 pandoc」分层**：本机 3.11 的 `check_epub.py` 结论**不能**
   直接当成线上结论——线上是 3.7 打的。要判定线上是否有问题，比对**线上产物**
   （`origin/gh-pages:<id>.epub`）而不是本机产物。
2. 本机预演的**前提**是先记下 `pandoc --version`；与 CI 不一致时，本机结论一律
   降级为「仅供参考」。
3. 排查「本机红、线上绿」时，**先做 A/B 排除语料/打包器**
   （`git diff <线上那笔>..HEAD -- vendors/<id>/corpus/ sites_epub/`），
   再怀疑工具链。**不要一上来就去改语料**——本例改语料是错的，线上本来就没问题。
4. 顺带一提：`walk` 门禁只查 **prose**（`<pre>`/`<code>` 里的围栏不算漏），
   所以同一份产物里「段落里的 ```」算缺陷、「代码块里的 ```」不算——
   排查时别把两者混为一谈。

---

## 34. 定时增量任务遇到「工作树脏」会自我死锁（2026-11-10）

**症状**：11-06 那轮 fetch 跑完但没提交（进程中断），之后 11-06~11-09 **连续四天**
的定时任务全部在第一步 `git status --porcelain` 命中「工作树有未提交改动 →
立即停止」而空跑，每天 0 提交，站点上的 EPUB 停留在 11-04。

**根因**：脏工作树是**上一轮自己**的产物（同一 cron 任务、同一天 05:10~07:06 的
mtime），不是别人的改动。「脏即停」把「别人正在改」和「我自己上轮没提交完」
混为一谈，于是每轮都停在自己制造的脏状态上——**永远出不来**。

**怎么识别（别只看 status 就停）**：
1. `git log --oneline -1` 看最后一次提交时间，与脏文件 mtime 对比；
2. 脏文件 mtime 是否落在 cron 触发窗口内（例 05:00~07:30）且**晚于**最后一次提交；
3. `git fetch origin --prune` 后 `git log origin/main..HEAD` 是否为空 → 排除
   「别人推了新东西、我落后」；
4. 脏文件是否全是本任务的合法产物路径（`catalog.json` / `vendors/**`），
   而不是脚本、配置或 CI 文件。

**怎么修**：不是 stash、不是丢弃，而是**继续跑今天的 fetch**，让新语料覆盖旧语料，
再正常走「提交语料 → 生成 changelog → 提交 changelog → push」。今天没变的部分
被指纹逻辑原样保留，变的部分自然被覆盖。

**怎么防止复发**：
- 定时任务的「脏即停」前置条件要带上判断依据（是否自己的上一轮产物），
  不要无条件停；
- 一轮跑完必须把语料提交掉——**没推送的语料提交 = 没被 CI 验过**（同 §21）；
- 中断后第一件事是查 `git log` 确认上次提交到哪，而不是直接重跑。

**配套**：判定「真变 vs 噪声」用 `scripts/restore_corpus_noise.py`；判定「哪几本
会重打」用**干净 worktree** 算 `vendor_pack_key`（同 §30）——2026-11-10 自检
12/12 与线上 `pack-hashes.json` 的 `sha256` 字段一致，才认这个结论。



---

## 35. `.md` 孪生页可能是删节版，必须与 HTML 比正文量（cursor，2026-10-11）

**症状**：`help/account-and-billing/bugbot-usage-based-billing` 抓到 **2334** 字符，
线上 HTML 同站同 extractor 是 **4850**；`help/grok-bot/agent-email` **6361** vs
**12908**。两页都只有线上正文量的约 48%–52%，而 `fetch` 报 `ok:true`。

**根因**：`fetch_source()`（`compile.py`）的切换条件只有
`_html_body_has_content_images(html)`——**只检测图片丢失，从不检测文字丢失**。
这两页 HTML 无正文插图，于是走到 `return md`，把删节版孪生页交了出去。
docstring 写的是 "Prefer readable HTML when the .md twin loses content"，实现没兑现。
这是**通用缺口**，不是 cursor 特例：任何「孪生页格式良好、只是内容被删减、
且原页无插图」的站点都会静默中招。

**怎么修**：`fetch_source()` 对 `md` 与 `html` 各量一次正文长度，保留正文更丰的一方
（阈值 `MD_TWIN_MIN_RATIO = 0.7`：孪生页不足 HTML 正文的七成就判为删节版，改用
HTML）。回归测试 `tests/test_fetch_source.py` 用 cursor 那两组真实数字
（2334/4850、6361/12908）做夹具。

**2026-11-19 实现时踩到的两个陷阱（都让「朴素实现」既慢又错）**：

1. **不能拿打包器的 `extract_page` 当量尺**：它对 markdown 走 pandoc，
   单页 **9.1s**（17KB 文档），HTML 走 bs4+lxml **4.2s**。逐页跑一遍，
   一次 claude 抓取从 90 秒变成 45 分钟。**量尺必须是廉价的**：
   `compile._text_size()` 用正则剥标签与 markdown 语法，实测与打包器口径
   相差 2%–3%。
2. **HTML 的正文量不能按整页算**：cursor 的 help 页是响应式布局，**同一篇文章
   印了两遍**（两个 `<main>`，各 2619 字），整页正文量 = 5239，比孪生页的
   2566 整整大一倍——**看起来像删节，其实孪生页是全的**。量尺只取
   **最大的 `<article>`/`<main>` 块**（一份，不重复），才与 md 侧可比。
   claude 的文档页同样如此：整页 115k 字符里 11k 是正文，其余是导航。

**怎么防止复发**：
- 任何站点提供「更方便格式」（`.md`、`.txt`、纯文本 API）时，**先与 canonical
  格式比一次正文量再信任它**；
- 比对要**按块量**（article/main），不要按整页量；整页会把导航与响应式重复
  一起算进去；
- 比对要**先预筛**：只对「比本厂商中位数短一半」的页面多拉一次 HTML 并比对，
  否则每页多一个请求（claude 514 页就是多 170 秒）；
- 逐路由验收闸门 `scripts/verify_corpus.py` 报告「相对上一版缩水过半」的路由
  —— 页面还在、正文没了，这是删节版的形状；
- 抓取后跑 `scripts/verify_corpus.py`，不要只看 `fetch` 的 `ok:true`。

> **更正**：本条最初记的是「cursor 抓到了删节版孪生页」。2026-11-19 复测发现，
> 那两条路由现在的 `md_url` 已等于 `html_url`（不再有 `.md` 孪生），且 HTML 的
> 正文量翻倍是**响应式布局重复**所致。**孪生页与原文等量是常态**，删节版没有
> 实测实例——但「切换条件从不比文字」这个缺口是真的，所以闸门照做，只是判据
> 从「整页正文量」改成「单个 article/main 块」。

---

## 36. 手写白名单超过 20 条必须配机械 lint（kimi，2026-10-11）

**症状**：`RESOURCES_KEEP` 有 136 条，实测其中 **27 条**是程序化 SEO 落地页
（`how-to-make-a-2d-game`、`game-ideas`、`ai-for-business`、
`how-to-create-a-3d-model-from-a-picture`…）。过滤器本身是生效的（书里 135 条
`/resources` 路由全部在白名单内，0 条漏网）——**是白名单自己放行的**。
注释还写着「Everything else on that hub is an office suite or third-party PDF
utility SEO page and stays out of the book」，即当时认为已经筛过。

**根因**：人工 curated 的大 allowlist 不可靠，而「再人工 review 一遍」解决不了
这类错误——**人审不可信，模式可机械判定**。

**怎么修**：白名单缩到 38 条；配套 `scripts/seo_lint.py`：对任何形如
`*_KEEP` / `*_ALLOW` / `*_WHITELIST` 的手写白名单跑 deny 模式
（`how-to-*`、`*-ideas`、`game-*`、`ai-for-*`、`*-examples`、`3d-model`），
命中就必须写进配套的 `<NAME>_EXEMPT` 集合并在**同一行**写明理由
（`# allow: ...`），否则构建失败。

**怎么防止复发**：
- 豁免必须是**显式 + 带理由**的，lint 会同时报「死豁免」与「无理由豁免」；
- 回归测试 `tests/test_seo_lint.py` 用那 27 条历史 slug 做夹具，确保 lint
  抓得住旧实现；
- **注意误报**：`how-to-build-landing-pages` 与 `how-to-write-a-business-proposal`
  是合同必需路由，靠显式豁免放行。

---

## 37. 量成品书内容前，先确认 dist 不是旧的（2026-10-11）

**症状**：修完语料后，`dist/cursor.epub` 的 mtime 比
`vendors/cursor/corpus/routes.json` 早 **5 小时**。直接量 `dist/` 得到的是修复前
的旧值（2541 / 6529），而同一份语料用 `extract_page` 量是新值（5592 / 14058）
——**同一时刻两个口径给出相反结论**，极易误判为「没修」。

**根因**：`dist/` 被 gitignore，`fetch` 不碰它；`pack` 只在显式调用时更新。
agent 修完语料直接提交推送，没在本地重 pack。

**怎么防止复发**：两条路选一，**别混用**——
(a) 量书之前先 `python3 -m sites_epub pack --id <id>`；
(b) 验收阶段直接量 corpus + `extract_page`，不量 `dist/`。
**混用两个口径会得出相反结论**。

**附**：本机 pandoc 与 CI pandoc 版本不同（§33），本地 `pack` 的**结论**也可能
与线上不一致——**体积**可比，**结构**不可比。

---

## 38. 体积预算要在 pack 之前看：超预算先问「为什么大」（2026-10-11）

**症状**：kimi 的 EPUB 打包后才 136.3MB，超 98MB 预算 39%。于是做了 5 轮图片
压缩（`fixkimi` / `fixkimi2` / … / `fixkimi5`）才压回 39.75MB，其中还踩到
`shrink_corpus_images.py` 的 `out` 路径与已存在 `.jpg` 碰撞、误删已转换 JPEG 的
bug，又引发一轮完整重抓。

**根因**：体积预算**只在打包后**校验，而「超预算」有两种完全不同的成因：
**范围问题**（收了不该收的路由）与**资源问题**（路由合法、只是图多）。
前者压图是在治症状，还把范围错误永久掩盖。

**怎么修**：`scripts/verify_corpus.py` 在 fetch 之后、pack 之前给出两个信号——
① **体积预估**（页面真实引用的图片字节 + 半数正文字节 vs 98MB 预算）；
② **相对上一版的语料增长**（涨一个数量级 = 枚举出错）。
两者都在 pack 之前报出来，让「先砍范围」成为默认动作。

**怎么防止复发**：见 §18 末尾的判据：**路由越界就砍路由，路由合法才压图**；
压缩是治症状，且掩盖范围错误。

---

## 39. 会话从列表里消失 ≠ 任务没成（2026-10-11）

**症状**：收尾会话跑完并推送后，agent 列表里已经查不到它，很容易误判成
「掉线 / 没跑完 / 丢了」，于是又开一轮。

**怎么防止复发**：任务是否完成**只看两样**：`git log origin/main`（有没有推进）
与 CI run 的 conclusion。**不看会话列表**。会话消失 + main 未推进才是真掉了。

---

## 40. 落地页的 promo banner 会用链接文本压过文章真实标题（gemini，2026-11-27）

**症状**：`fetch --id gemini` 报 `fetched=0, skipped=574`，但 `routes.json` 里
`gemini-app/13275745` 的 title 从 `"Use Gemini Apps"` 变成了 `"Learn how"`。
线上书还没坏（那次抓取还没提交），但**明天再抓一次就会把错标题带进 EPUB**。
`fetch` 报 `ok:true`，三条闸门（scope_gate / verify_corpus / seo_lint）**全都绿**
——标题错到这种程度，没有任何一条门禁会拦。

**根因**：support.google.com 每个 help-center 页面顶部都挂一条全局推广横幅：

```html
<div class="notification" data-name="always_on_global">
  <p><a href="https://support.google.com/gemini/answer/13275745">Learn how</a> to manage your Gemini App</p>
</div>
```

横幅的链接指向**真实文章**，但锚文本是通用 CTA，不是文章标题。同一篇文章在页面
下方还有两个正确标题的锚（`a.article-link` → `Use Gemini Apps`）。
`help_center_entries()` 先扫落地页锚点、再扫 topic 页，且用 `setdefault`
**保留先到的文本** → 横幅的 "Learn how" 赢了。

**怎么发现**：`fetch` 报 0 变化却看见 `routes.json` 变了，就去比对**文章页自己的
`<h1>`**（`curl` 线上页抓 `<h1>`）与 `routes.json` 的 title。两个面不一致就说明
枚举面的 title 不可信。

**怎么修**（`gemini_nav.py`）：promo 横幅锚点进**低优先级层**，仍可贡献路由，
但永不覆盖真实文章标题：

```python
PROMO_CLASS_RE = re.compile(r"(?:^|[-_ ])(?:notification|info-bar)(?:$|[-_ ])", re.I)
# 锚点向上找 6 层，命中 notification / info-bar 容器即判为 promo
answers: dict[str, str] = {}   # 真实标题
promo:   dict[str, str] = {}   # 横幅标题
# ...扫锚点时按层级分流...
for path, title in promo.items():
    answers.setdefault(path, title)   # 只填真实标题没有的路由
```

**A/B 证据（2026-11-27，线上真实页面）**：新旧实现各跑一遍——
路由集合**完全一致**（Gemini App Help 105 条 + NotebookLM Help 27 条），
**恰好 1 条** title 变化：`'Learn how'` → `'Use Gemini Apps'`。
NotebookLM 那侧 0 变化。

**成本**：`gemini_nav.py` **不在 `PACKER_FILES` 里** → 改它**不会**触发 12 本书
全量重打（对照 §27 里 `codex_nav.py` 在 `PACKER_FILES` 里的情形）。
这是「改适配器」与「改打包器」成本差别的关键判据，动手前先查
`pack_cache.py` 的 `PACKER_FILES`。

**怎么防止复发**：
- 新增 `tests/test_gemini_nav.py`，夹具照抄线上形状（横幅 + 正确锚同指一篇文章）。
  关键：**测试必须能对旧实现失败**——所以调用方式不能依赖新签名，
  要 patch 模块级 `gemini_nav.fetch_text`（旧实现也用它），
  断言才会以 `'Learn how' != 'Use Gemini Apps'` 的**行为差异**失败，
  而不是 `TypeError: unexpected keyword argument`。
- 通用判据：**枚举面的标题是二手信息，文章页的 `<h1>` 是一手信息**。
  两者不一致时，优先怀疑枚举面的优先级规则。

---

## 41. help-center 的 topic 展开是死代码：相对 URL 喂给 `fetch_text` 必抛异常（gemini，2026-11-27）

**症状**：`help_center_entries()` 里有一段「扫 topic 页再补路由」的逻辑，
实测**从来没有生效过**：落地页上 `/gemini/topic/*` 的链接被以**相对路径**存进
`topics`，随后 `fetch_text(tp)` 拿到的是 `"/gemini/topic/16622650"` 这种相对串，
`urllib.request.Request` 直接抛 `ValueError: unknown url type`，
被 `except Exception: continue` 静默吞掉。

**影响面**：两个 topic 页（`/gemini/topic/16622650` 30 条、
`/gemini/topic/16695153` 10 条）合计引用 **40 篇文章**，其中 **32 篇**
（23 + 9）不在落地页的 105 条里 → **这 32 篇 Gemini App 产品帮助文章从未进过书**。
`fetch` 一直报 `ok:true`、`entries` 数不变，没有任何异常信号。

**为什么没顺手修**：修它会让 gemini 的书**多 32 章**，属于「扩大书的范围」，
不是一个无人值守增量任务该顺手做的决定（§10 边界）。**已留档待人工决策**。

**怎么修（一行）**：把 topic 拼成绝对 URL 再取：

```python
for tp in sorted(topics):
    try:
        thtml = fetch(f"https://support.google.com{tp}")   # ← 绝对 URL
    except Exception:
        continue
```

**怎么防止复发**：
- 枚举面里凡是「存了路径、下一轮再拿它去请求」的写法，一律先确认 URL 是绝对的。
- `except Exception: continue` 包住网络请求时，**记一次日志**——
  静默吞异常正是这个 bug 藏了这么久的唯一原因。

---

## 42. 两个「本地看起来失败、其实不是」的坑（2026-11-27）

**坑一：`git fetch origin --prune` 不会更新 `origin/gh-pages`。**
本仓的 fetch refspec 是**窄的**：

```
$ git config --get-all remote.origin.fetch
+refs/heads/main:refs/remotes/origin/main
```

只有 main。所以 `git fetch origin --prune` 后 `origin/gh-pages` **永远停在几天前**，
`git log origin/gh-pages` 会显示「部署没发生」，而线上其实早更新了——
2026-11-27 实测线上已是新书，`origin/gh-pages` 却还指着上一次部署的 commit。
**判据**：先 `git ls-remote origin refs/heads/gh-pages`（权威），
或显式 `git fetch origin +refs/heads/gh-pages:refs/remotes/origin/gh-pages`。
**别**据此判定「CI 没部署」。

**坑二：非交互 shell 的 PATH 里没有 `/usr/local/bin`。**
`pandoc` 装在 `/usr/local/bin/pandoc`，但非交互 bash 的 PATH 只有
`/usr/bin:/bin:/usr/sbin:/sbin` → `tests/test_bisect.py` 报
`FileNotFoundError: 'pandoc'`，4 个用例 error，看起来像**代码回归**，
其实是**环境没配**。同理 `gh` 也在 `/usr/local/bin`（见主 SKILL 的环境段）。
**做法**：跑测试 / 查 CI 前先 `export PATH="/usr/local/bin:$PATH"`，
再判断是真失败还是环境失败——**先看报错是断言不符还是工具找不到**。

---

## 43. 上游换段落写法会静默吃掉章节；验收时两个「假通过/假失败」（2026-12-01）

### 43.1 枚举面按「标题前缀」判归属 → 上游一换写法就整段失效

**现象**：gemini 一天内掉了 11 个 AI Studio 章节，`fetch` 仍报 ok，
`scope_gate` 只在提交前才拦下。

**根因（两层叠加）**：`aistudio.google.com/llms.txt` 原来把 AI Studio 产品页
放在 `## Optional` 段、标题带 `Google AI Studio — ` 前缀，
`ai_studio_llms_entries` 就按**标题前缀**过滤。2026-12-01 上游把它们搬进
新的 `## Google AI Studio` 段、**前缀取消** → 前缀过滤一条都不匹配。
更糟的是**第二个枚举面也塌了**：`ai.google.dev/gemini-api/docs` 现在
**301 到 `aistudio.google.com/docs`**，devsite 导航不再列这些产品页，
两套枚举面同时失效，`fetch` 却一句没吭。

**做法**：llms.txt 里的归属判据用**段落标题**（`## X`）而不是标题前缀，
旧写法同时保留（老快照仍能解析）；产品页来自哪个站点域名也要双写——
**一个域名倒到另一个域名，等于换了一整个枚举面**（§29 的同款陷阱，只是
方向是「文档站整体搬家」）。回归测试要打**模块级** `fetch_text`、
用**旧签名**调用，让旧实现以**真实断言差异**失败（§41），
而不是签名不兼容导致的 TypeError。

### 43.2 本机 DNS 全是 fake-IP 时，urllib 会走 macOS 系统代理

**现象**：抓取 Google 系域名全部 `SSL: UNEXPECTED_EOF_WHILE_READING`，
但 `curl` 走同一个代理却能通 example.com / cursor.com。

**根因**：两件事叠加——① Clash 的 fake-ip 把所有域名解析到 `198.18.0.0/15`，
直连必然失败；② **macOS 的系统代理设置会被 urllib 读取**
（`urllib.request.getproxies()` 在 macOS 上走 SystemConfiguration），
所以 fetch 实际是「经代理」，而此刻代理到 Google 的链路是断的。

**做法**：抓 Google 系域名时 `no_proxy='*'`（**必须设**——urllib 的
`getproxies()` 每次重算，`no_proxy='*'` 会让 `getproxies_environment()`
返回非空，系统代理配置就整体不生效了），再把 fake-ip 换成真实地址：
用 DoH（`https://cloudflare-dns.com/dns-query?name=<host>&type=A`，
经**还能用的那个代理**发）拿 A 记录，patch `socket.getaddrinfo`。
本机 shim 放 `/tmp` 即可，**不要进仓库**。

### 43.3 线上验收的两个陷阱：文件名决定「期望章节数」；CDN 可能还在发旧对象

**坑一：`check_epub.py` 按 EPUB 的**文件名**去找语料。**
`_expected_routes()` 读的是 `vendors/<epub.stem>/corpus/routes.json`。
下载时若把文件存成 `/tmp/verify_claude.epub`（多了前缀），
`vendors/verify_claude/...` 不存在 → `expected=None` →
**章节数比对被静默跳过**，而 `check_epub` 依然返回 0（假通过）。
**做法**：验收文件必须存成 `/tmp/<vendor>.epub`。

**坑二：部署完成后几分钟内，CDN 仍可能返回旧对象。**
2026-12-01 实测：CI 22:51 部署成功、站点 `pack-hashes.json` 已是
`claude chapters=538`，但第一次下载拿到的是**上一版**（还含旧 slug、
537 页）→ 看起来像「少了一章」的部署缺陷。
**做法**：验收时带 `Cache-Control: no-cache` 头 + 随机查询串重取，
并用站点自己的 `pack-hashes.json`（字段 `chapters`）交叉核对。
注意 `pack-hashes.json` 里的 `sha256` 是**打包键**（输入指纹），
**不是 EPUB 文件哈希**，拿它比文件 sha256 必然不等，别当失败信号。

---

## 44. xAI 收购 Cursor：文档站合并导致**两个**厂商的枚举面同时失效（2026-12-02）

**症状**：`fetch --id cursor` 报 `ok:true, fetched=0, skipped=149, entries=149`
——路由数从 **538 掉到 149**，`fetch` 一声没吭；而 `fetch --id grok` 报
`entries=417`，**把 337 页 Cursor 文档吸进了 grok 书**（`Grok Product` 组从 7 涨到 382）。

**根因**：xAI（现 "SpaceXSI"）收购了 Cursor，并把文档基础设施并进自家文档站：

| 旧入口 | 现在的行为 |
|---|---|
| `docs.x.ai/*` | 301 → `docs.grok.com/*` |
| `cursor.com/docs` | 308 → `docs.grok.com/build`（**Cursor 的导航页没了**） |
| `cursor.com/docs/<slug>` | 308 → `docs.grok.com/build/agents-window/<slug>`（旧路由大多仍可达） |

- Cursor 自己的文档现在位于 **`docs.grok.com/build/agents-window/**`（317 页）**；
  `cursor.com` 本身仍是 Cursor 的产品站（标题仍是 "AI Coding Agent for Building Ambitious Software | Cursor"），
  只有**文档**搬了家。旧路由 `cursor.com/docs/...` 大多由服务端重写到新位置，所以
  **内容还在，坏的只是「枚举」**。
- `docs.grok.com/llms.txt` 的**段落标题**给出了现成的归属判据：
  `## Grok Build — Agents Window` / `— Terminal UI` / `— Cloud Agents` / `— Code review` /
  `— Origin` / `— SDK and API` / `— Admin & Ent` / `— Models & pricing` / `— Learn` / `— Help`
  是 Cursor 的文档；`## Grok Bot` / `## Grok` / `## The X Subscription` 是 Grok 的；
  `## API` / `## API Reference` / `## Cookbook` 是开放平台 API（范围铁律出局）。

**怎么发现**：抓取**报 ok 但路由数暴降**时，不要先怀疑网络——先 `git diff HEAD -- vendors/<id>/corpus/routes.json`
看**少了哪几个 group**。本例 cursor 少了全部 `docs/*` 组，只剩 Blog/Changelog/Guides/Workflows。
再用 `curl -I` 看老入口的 `Location`：`308 → docs.grok.com/build` 一眼就知道导航页被搬走了。

**怎么修（待人工决策，本轮未落地）**：两本书的归属要人定——
① 保持两本书：cursor 改枚举 `build/agents-window/**`（按 tail 静态规则保 route 名稳定：
`help/`→`help/`、`learn/`→`learn/`、其余→`docs/`，410 条旧路由里 **290 条 route 名可原样保住**，
指纹命中即免重抓），grok 排除该子树并按新段落重建分组；
② 合并成一本 SpaceXSI 书（技能规则「同公司已有书则并入」），撤下 cursor.epub。
**两条路都能只改 `gap_fill.py`**（它不在 `PACKER_FILES` 里）→ 只有 cursor/grok 两本重打，不会全库重打。

**怎么防止复发**：
- **滚回语料要同步滚回 `catalog.json`**：本轮把 cursor/grok 的语料 `git checkout HEAD --` 之后，
  `catalog.json` 里的 `chapters` 仍留着坏抓取留下的 `149`，与 `routes.json` 的 538 对不上。
  提交前必须逐本核对 `catalog.chapters == len(routes.json)`。
- **「抓取报 ok」不等于「枚举面没变」**：§17/§20/§29 的老教训再加一条——
  这次是**上游把整个文档站并进另一家的文档站**，两个厂商的枚举面**同时**失效，
  而且一个厂商的坏枚举会把另一个厂商的内容**吸进自己的书**。
- **线上验收先比字节数**：CI 产物大小 vs 下载大小不等 = CDN 还在发旧对象（§43.3 坑二）。
  本轮首次下载拿到的 claude/gemini 字节数与**上一版**逐字节相同（68,094,324 / 34,514,841），
  换个随机查询串重取才拿到新版（68,328,242 / 34,522,067）→ 章节数才与语料一致。

---

## 45. 噪声还原器认不出的构建指纹：每天白重打 3 本书（2026-12-03）

**症状**：2026-12-03 那一轮只有 claude（539→541）和 gemini（579→581）真变了，
但 `restore_corpus_noise.py` 跑完还有 5 个 corpus 文件带着差异：
`codex/corpus/{blog.html,docs.html,llms.txt}`、`kimi/corpus/llms.txt`、`minimax/corpus/llms.txt`。
由于 `vendor_pack_key` 哈希 `corpus/` 下**每一个文件**（§30），这 3 本书会被**白重打**。

**根因**：还原器的保守设计是对的（归一化后逐字节相同才还原），但它的噪声模式表有盲区，
三种上游指纹一个都没盖到：

| 文件 | 漏掉的指纹 | 证据（2026-12-03 实测 diff） |
|---|---|---|
| `codex/corpus/{docs,blog}.html` | Astro 资产 hash **9 位** + React `prefix="r134"` + Vercel `dpl=` | `PageLayout.nK_Fvd_S.css` → `PageLayout.BIDt6ong.css`（旧 hash 9 位，新 hash 8 位 → 两边都匹配不上 8 位的模式）；`prefix="r134"` → `prefix="r132"` |
| `codex/corpus/llms.txt` | 上游**改写了一条路由描述** | `- [Daybreak notifications](...): Send Daybreak scan events to a workspace webhook.` → `+ ...: Connect a webhook to Daybreak, choose scan events, ...`。条目数 218→218，路由集未变 |
| `kimi/corpus/llms.txt` | `kimi-release-version` 的 7 位 hex + `kimi-release-date` + 13 位资源 hash | `content="e4bf094"` → `content="7208d74"`；`statics.moonshot.cn/kimi-web/assets/c4be4d7aca4b6-C4XCztEp.js` |
| `minimax/corpus/llms.txt` | Next.js 资产 hash | `_next/image?url=...` 段整体换 hash |

**为什么 codex 的 `docs.html`/`blog.html` 漏得最冤**：`NOISE_PATTERNS` 里 `docs.html`/`blog.html`
用的是 `(?<=[\./])[A-Za-z0-9_\-]{8}(?=\.(?:js|css))`——**恰好 8 位**；
而 `llms.txt` 那条已经写成 `{8,10}`。同一个仓库里两个模式宽度不一致，
Astro 随机生成 9 位 hash 时就卡在中间。

**怎么修（未落地，留给人工择时）**：
1. `docs.html`/`blog.html` 的 hash 宽度改成 `{8,10}`（与 `llms.txt` 对齐）；
2. `llms.txt` 补一条锚定到标签名的版本号模式，例如
   `(?<=kimi-release-version\" content=\")[0-9a-f]{6,10}` ——**锚定标签名**而不是泛化地匹配
   任意 hex，泛化会把真实内容变化一起归一化掉（还原器就会误还原、丢数据）；
3. `llms.txt` 的资源 hash 宽度从 8~10 放宽到 8~13，并允许 `-` 作前导边界
   （`c4be4d7aca4b6-C4XCztEp.js` 里 hash 前是 `-` 不是 `.`/`/`）。

**怎么防止复发**：
- **判断「哪几本会重打」要看 `corpus/` 下的 diff，不是看 fetch 了几个厂商**（§23 同款）。
  2026-12-03 实测：13 家全部 fetch 成功，但只有 2 家的 corpus 真变了。
- **还原器「kept_changed」里的每一项都要人工看一眼再决定**：本轮 8 项被自动还原、
  5 项被保留，其中 4 项是真噪声（只是模式没盖到）、1 项（codex 的描述改写）是真内容变化
  但同样不进打包内容。判断标准是**「这个文件进不进打包内容」**，不是「这个 diff 像不像噪声」。
- **`llms.txt`/`docs.html`/`blog.html` 每次 fetch 都会被重新下载**（`compile.py` 的
  `fetch_text` → 写盘），**路由发现用的是内存里那份，不是磁盘上那份**。
  所以把这些文件还原成 HEAD **不会**影响下一轮的路由枚举——还原是安全的。
- **codex 的描述改写是个会自我复发的点**：它每天都会重新出现（本轮是「已还原」，
  下一轮又会被抓回来），除非修还原器或把它排除在还原范围外，否则每天都会让 codex 重打一次。
  这条要么修脚本，要么在还原器里显式承认「llms.txt 的描述字段不进打包内容」。

---

## 46. 判断「哪个文件进不进打包内容」要先看 `pack_vendor` 读了什么（2026-12-04）

**背景**：§45 的还原器盲区仍未修，所以 `kept_changed` 里的每一项仍要人工裁决。
但「这个文件进不进打包内容」这条判据本身需要先落到代码上，否则每次裁决都靠回忆。

**实测（2026-12-04）**：`sites_epub/compile.py` 的 `pack_vendor()` 只读这四样：

| 读 | 不读 |
|---|---|
| `corpus/routes.json` | `corpus/llms.txt` |
| `corpus/pages/<route>.md` | `corpus/docs.html` |
| `corpus/image-map.json` + `corpus/images/` | `corpus/blog.html` |
| `vendors/<id>/icon.png` / `covers/<id>.png` | |

所以 `llms.txt` / `docs.html` / `blog.html` **改了也不会改变书的内容**，
但 `vendor_pack_key` 哈希 `corpus/` 下每一个文件（§23）→ 它们一改就**白白重打**。

**本轮的裁决与结果**：`restore_corpus_noise.py` 报 9 项 `kept_changed`。
逐项取证（可见文本 + 文档路由 href 多重集）后：

| 文件 | 归属厂商 | 书是否变 | 处置 |
|---|---|---|---|
| `codex/corpus/{docs,blog}.html` | codex | 否（243→243） | 还原 HEAD |
| `codex/corpus/llms.txt` | codex | 否 | 还原 HEAD（只改了 Daybreak 描述） |
| `kimi/corpus/llms.txt` | kimi | 否（116→116） | 还原 HEAD（release hash + 新脚本块） |
| `claude/corpus/llms.txt` | claude | **是**（541→542） | 保留 |
| `gemini/corpus/{llms.txt,image-map.json}` | gemini | **是**（581→582） | 保留 |
| `minimax/corpus/{llms.txt,image-map.json}` | minimax | **是**（59→60） | 保留 |

CI 实测印证了这个判据：**只有 claude / gemini / minimax 三本 `action: "packed"`，
其余 10 本全部 `action: "skipped"`**（复用上次的 EPUB）——没有一本白重打。

**判据（可以直接用）**：
- 厂商的**书**变了（routes/pages/images 变了）→ 快照文件（llms.txt/docs.html/blog.html）
  跟着留或还原都无所谓，反正要重打；
- 厂商的**书**没变 → 快照文件一律还原 HEAD，否则白重打一轮。
  还原是安全的：`llms.txt`/`docs.html`/`blog.html` 每轮 fetch 都会重新下载，
  **路由枚举用的是内存里那份**，不是磁盘上那份（§45 同款）。

**怎么发现**：`grep -n "corpus" sites_epub/compile.py` 看 `pack_vendor()` 读了哪些文件，
别凭「这文件是不是语料」猜。

**怎么防止复发**：还原器的盲区修好后（§45 的 3 条），本节的人工裁决可以省掉；
在那之前，每天要人工看的只有「kept_changed 里、归属厂商书没变」的那些。


---

## 47. `fetched=N` 不等于「有 N 页内容变了」：整页差异可能全在 script/style 里（coze，2026-12-06）

**症状**：`fetch --id coze` 报 `fetched=5, skipped=963`，`git status` 里确实有 5 个
`corpus/pages/*.md` 显示为已修改——看起来像 5 篇文档真的更新了。跑完
`sanitize_corpus_html.py coze`（输出 `pages rewritten: 5`）之后，那 5 个文件
**全部不再显示为已修改**，`git status` 里 coze 只剩 `fingerprints.json` 一处差异，
而重算指纹后连它也回到 HEAD。**整轮 coze 零变化。**

**根因**：`sanitize_corpus_html.py` 会剥掉 `<script>` / `<style>` / `<template>` 块
（只对以 `<!` 开头的整页 HTML 生效）。上游这 5 页的差异**全部落在这些块里**
（CDN/构建指纹、内联脚本），正文一个字没动。剥掉之后页面与 HEAD **逐字节相同**，
于是 `fetch` 的「指纹不匹配 → 重抓」信号在维护脚本之后被完全抵消。

**怎么发现（可复用的判据）**：`fetched=N` 只说明「抓下来的字节与缓存不同」，
**不等于「正文变了」**。判据是把这三件事一起看：

1. `sanitize(HEAD) == HEAD`（sanitize 在基线上是幂等的）；
2. 维护脚本跑完后该页与 HEAD **逐字节相同**；
3. `recompute_fingerprints` 后 `fingerprints.json` 也回到 HEAD。

三者同时成立 ⇒ 差异只在 script/style/template 里，**没有内容丢失**。

**怎么证明「没有丢内容」而不是「把更新抹掉了」**：sanitize 只做删除
（script/style/template）+ 密钥替换，**不删正文**。若 `sanitize(F) == HEAD` 且
`sanitize(HEAD) == HEAD`，则 F 与 H 只在被删除的区块内有别——因为 sanitize 是确定性
的删除映射，两边归一化后相同就意味着差异全在被删区域。实测 coze 那 5 页
（136KB / 88KB / 104KB / 65KB / 71KB）全部满足。

**怎么防止复发**：
- 看到 `fetched=N` 先别当成「N 篇更新」，**先跑 sanitize + shrink + 重算指纹**，
  再看 `git status` 还剩什么；剩不下就是纯噪声。
- `git diff` 里若整页差异集中在一行超长 HTML 上，先按「前 N 字节 / 后 N 字节」
  找首个不同偏移，再取那一小段看是不是构建指纹——不要整页 diff 肉眼看。

---

## 48. xAI/Cursor 文档合并的第 5 天：grok 的坏枚举比 §44 记录的更狠（2026-12-06）

**症状**：`fetch --id grok` 报 `fetched=351, skipped=75, entries=426`。§44（2026-12-02）
记录的形态是「grok 吸入 337 页 Cursor 文档、自己的组还在」。**今天的形态更糟**：

| 组 | HEAD | 今天 |
|---|---|---|
| Grok Product | 7 | **391**（7 + 384 页 Cursor 文档） |
| News | 87 | **32** |
| xAI News | 4 | **3** |
| Bot Guides / Build / Cookbook / Developers / Grok / Grok Bot / Grok Bot Guides / Grok Voice / Overview / X Subscription / xAI Changelog | 28/24/29/105/15/32/24/4/1/27/2 | **全部 0（整组消失）** |

净变化：**−314 / +351**。也就是说 grok 这轮抓取**不是「多收了 Cursor」，
而是「把自己的书整个换成了 Cursor 的书」**——Bot Guides、Cookbook、Developers、
Grok Bot 这些组连同 314 条 grok 自己的路由全部消失。

cursor 侧同病：538 → 149，全部 `Cursor: *` 文档组消失。

**根因（与 §44 同源，但性质更重）**：`cursor.com/docs/*` 现在 308 到
`docs.grok.com/build/agents-window/*`，`cursor.com/docs` 本身 308 到
`docs.grok.com/build`——**导航页搬到了 grok 的域下**。于是 grok 的枚举面把它当成
自己的子树收走，而 grok 自己的 llms.txt 分组又整体失效。**坏的只是枚举，
内容还在**（实测 `cursor.com/docs/get-started/quickstart` → 308 →
`docs.grok.com/build/agents-window/get-started/quickstart` → 200，标题
"Quickstart | SpaceXSI Docs"）。

**怎么修（本轮处置）**：grok 与 cursor 语料**双双回滚到 HEAD**，
`catalog.json` 同步回滚（cursor `chapters` 149→538、grok 426→389，
`updated_at` 也回到 11-29），让两本线上书保持完整；坏抓取产生的 141 个未跟踪
文件（128 张图 + `build/agents-window/` 页面树）走可恢复删除。
**回滚 grok 不是保守——今天它是在保住 grok 这本书的真实内容**：
照抓取结果提交，grok.epub 会变成一本「Cursor 文档 + 3 篇 Grok 内容」的书。

**怎么防止复发**：
- 判断「回滚还是提交」时，先看**差集的两侧各是什么**：一侧是「多收了别家的内容」
  （保守起见回滚即可），另一侧是「**丢掉了自己的内容**」（回滚是必需的，不是可选项）。
- `catalog.json` 必须与语料**一起**回滚（§44 已记），本轮再次验证：语料回滚了而
  `catalog.chapters` 留着 149/426，站点目录就会显示错的章节数。
- 12-02 / 12-03 / 12-04 / 12-05 / 12-06 **连续 5 天**同一处破损，每天都要人工回滚。
  两本书的归属（保持两本 vs 合并成一本 SpaceXSI 书）需要人定，
  两条路都只需改 `gap_fill.py`（不在 `PACKER_FILES` 里）→ 只重打 cursor/grok 两本。
  **建议尽快择时落地**，否则每轮增量都要做这次人工回滚。

---

## 49. 枚举面修好了：主枚举也需要策略层，语料图片数 ≠ 书的体积（2026-12-07）

§48 记的是「连续 6 天人工回滚」。今天把枚举面真正修好并落地，暴露了三个
**只有真修才会遇到**的坑。

### 49.1 一家厂商搬家，会同时打断两本书的枚举面

xAI 收购 Cursor 后做了两件事：把 Cursor 文档搬到 `docs.grok.com/build/agents-window/**`，
又把自己的网页资产拆到 `docs.grok.com` / `grok.com` / `spacexsi.com` 三个主机。
结果 **grok 与 cursor 两个适配器同时失效**，且形态相反：grok 吸入 391 页 Cursor 文档，
cursor 丢掉全部 `Cursor: *` 文档组（538 → 149）。

**判据**：一个上游动作同时改了两本书的内容归属时，不要试图「回滚其中一本」——
两本都得重写枚举面。而且**归属判据必须用结构（URL 前缀），不能用枚举文件的分组标题**：
合并后的 `docs.grok.com/llms.txt` 里 Cursor 的段落叫 `## Grok Build — Agents Window`，
xAI 自己的叫 `## Grok Build — Terminal UI`，下一次改版就会再漂一次（§43.1）。

**修好后路由名要保住**：上游搬的是前缀，页面尾部（tail）没变，所以旧路由名可以
从尾部反推（`help/*`、`learn/*` 保留原命名空间，其余落在 `docs/` 下）。
保住的路由名让指纹继续命中——cursor 505 条路由里 340 条不用重抓，
grok 418 条里 220 条不用重抓。**路由名一改，指纹就废，当天多抓几百页。**

### 49.2 范围铁律只守住了补抓那一路，主枚举是裸的

`gap_fill.DENY` 里早就写着 grok 的 `/developers/`、`/cookbook/` 属于开放平台 API、
按铁律出局——但那些页面**本来就在书里**（Developers 105 条 + Cookbook 29 条）。
原因：范围策略只挂在**补抓**那一路上，**主枚举（llms 索引）没有任何策略层**，
索引里有的就照收。

**教训**：范围铁律不能只实现成一个补抓期的过滤清单。**主枚举也要过策略**，
否则「平台 API 文档」会长期混在产品书里，而且每次增量都被当成「本来就有的」，
永远不会被 shrinkage 门禁发现。今天在适配器里补上策略层后一次性剔出 134 条，
每条都记进 `scope_gate.REVIEWED_REMOVALS`（门禁要求「有据可查的移除」不是「静默移除」）。
另外，**营销站上的 API 产品页也要看**：grok.com/product/api/* 这类页面在站点地图里
和普通产品页混排，只有按路径前缀判断才分得开。

### 49.3 语料里的图片远多于书里的图——别用目录体积判断书体积

`pack_vendor` 把 `image-map.json` 里**存在的**图全拷进构建目录，但 pandoc 只把
**正文真正引用**的图打进 EPUB（`--resource-path` + 正文里的 `<img>`）。
实测 grok：语料 2228 张图 / 183MB，正文引用 476 张 / 61MB，书只有 ~60MB；
cursor：语料 1330 张，正文引用 1157 张。

**所以**：
- 判断书体积用 `verify_corpus` 的 `image_mb`（它算的是引用集），**不要**用
  `du -sh corpus/images`——后者会把早已不在路由里的孤儿图算进去。
- 语料里的孤儿页/孤儿图会持续堆积：grok 这次清掉 544 个孤儿页（其中 391 个是
  坏抓时误入的 Cursor 页），cursor 清掉 116 个。**孤儿页必须清**，
  否则「上一次坏抓的产物」会被当成语料提交进去。
- 图片超过 2.5MB 的会被降采样；`shrink_corpus_images.py` 把 >400KB 的重压成 JPEG，
  这一次把 grok 的预估从 99.3MB（逼近 98MB 闸门）压到 62.2MB。

### 49.4 抓取的图片阶段会卡死：urllib 走代理挂死，curl 正常

`fetch` 的图片阶段用 urllib（读系统代理设置，本机是 Clash 127.0.0.1:7890）。
今天 grok 抓取卡在图片阶段 **10 分钟零写入**，进程里 37 个 socket 停在 `CLOSE_WAIT`；
同一时刻 `curl` 走同一个代理取同一批 URL 全部正常返回（200，1.5-5s）。

**症状**：页面阶段早就写完了（`routes.json`、`pages/`、`fingerprints.json` 都已落盘），
只有 `image-map.json` 还是旧的——因为它在图片阶段**之后**才写。
**处置**：停掉进程，用 curl 重跑图片阶段（复用 `local_name_for_url` 命名与
`image-map.json` 格式），把 URL 集合按**打包器的真实逻辑**算（blog 页用
`extract_article`，其余用 `extract_page`，再加 `collect_source_image_urls`）。
**判断卡死用「文件写入数 + socket 状态」**，不要只看 `fetch` 有没有返回——
它本来就不会返回。

---

## 50. 线上验收的两个口径坑：CDN 旧副本会伪装成「部署丢页」；`doc-page` 不能按字面量数（2026-12-08）

### 50.1 「线上少一章」先怀疑 CDN，不要先怀疑打包器

2026-12-08 验收时，线上 claude.epub 数出来 **542 章**，而语料 `routes.json` 是 **543**，
唯一缺的是本轮新增的 `blog/how-anthropics-engineers-turn-ideas-into-ai-agents`。
看起来像「打包器把新页丢了」。**实际是 CDN 发的旧副本**：
重新下载后字节数从 68,329,783 变成 69,423,725，章节数变回 543，与 gh-pages 上的产物 size 完全相等。

**判据（按顺序用，从便宜到贵）**：
1. **比字节数**：`gh api repos/<owner>/<repo>/contents/<v>.epub?ref=gh-pages --jq '.size'`
   与下载文件 `stat -f%z` 比。**不等就是 CDN 旧对象**（§43.3 坑二、§44 末尾都记过）。
2. **比章节数三方**：`len(routes.json)` == 站点 `pack-hashes.json` 的 `chapters` == 线上 EPUB 实测章节数。
   前两者相等而第三个偏小 ⇒ **是下载问题，不是打包问题**。
3. 只有当「线上 EPUB 比 gh-pages 的新产物字节数**不等**，且站点 pack-hashes 也是旧章节数」时，
   才是真的部署缺陷。

**更省事的做法**：直接用仓库里现成的 `work/check_online_epubs.py`——
它已经把这三层对账（下载 size / 站点 pack-hashes chapters / `check_epub.py` 门禁）串好了，
`OK=13 FAIL=0` 就是验收通过，不要另写脚本。

### 50.2 数 `doc-page` 不能 grep 字面量，class 属性有多种写法

页单元在 EPUB 里是 `<div class="doc-page">` **或** `<section class="level2 page-title doc-page">`，
**标签名和 class 组合都不唯一**。实测 claude 新包：
`grep -o 'class="doc-page"'` 只数出 **518**，真实是 **543**（少 25）；
按 `<div[^>]*>` 限定标签也只数出 518（那 25 个是 `<section>`）；
写成 `id=` 与 `class=` 同时出现的正则、还要求固定顺序，同样会漏。

**正确口径**：用解析器选类，而不是匹配字符串——
`BeautifulSoup(html, "html.parser").select(".doc-page")`
（仓库里的 `sites_epub/walk.py::_page_units` 就是这么做的，直接复用它最省事）。
**判据**：计数结果应当同时满足「章节数 == routes 数」且「所有 `id` 唯一、无缺失」。
若 count 与 `len(set(ids))` 不等，说明有重复 id，那才是真的打包缺陷。

**顺带**：`pack-hashes.json` 里的 `sha256` 是**打包键**（输入指纹），不是 EPUB 文件哈希，
拿它比文件 sha256 必然不等，别当失败信号（§43.3 已记，此处再确认一次）。

---

## 51. 抓取的图片阶段会卡死：用 curl 重跑那一段，但**必须带 `-f`**（2026-12-09）

### 51.1 症状：页面阶段已落盘，图片阶段零写入

grok 抓取跑到图片阶段后停住不动。判据照 §49.4 的两条一起看：

| 观察 | 实测 |
|---|---|
| `corpus/routes.json` | 05:37:55 写完（本次 419 → 421） |
| `vendors/grok/fingerprints.json` | 05:38 写完 |
| `corpus/image-map.json` | **仍是前一天的旧文件** |
| corpus 写入 | 05:40:14 之后 **4 分钟零写入** |
| `lsof -a -p <pid> -iTCP` | **37 个 socket 停在 CLOSE_WAIT** |
| 进程 CPU | 1.7% → 0.1%，cputime 20 秒只涨 0.35s |

**只看「fetch 有没有返回」没用——它本来就不会返回**（§49.4）。要看
**「文件写入数 + socket 状态」**：页面阶段写完了、image-map.json 还是旧的、
socket 堆在 CLOSE_WAIT = 卡在图片阶段，不是网络抖动。

处置照 §49.4：**停进程，只重跑图片阶段**（页面阶段产物已经完整，不要整个重抓）。
本次页面阶段 8 分钟、图片阶段卡住 7 分钟，整轮 grok 耗时 465 秒。

### 51.2 用 curl 重跑图片阶段，但 `-f` 是**承重**的

`scripts/fetch_images_curl.py`（本次新增）镜像 `compile.py` 图片阶段的
URL 集合、`local_name_for_url` 命名、`guess_ext` 补扩展名、>2.5MB 降采样、
`image-map.json` 格式，**只把传输层换成 curl**。

第一版漏了 `-f`，后果实测：

| | 无 `-f` | 有 `-f` |
|---|---|---|
| image-map 条目 | 2136 → **4435**（+2299） | 2136 → **2137**（+1） |
| 落盘的「图片」 | 2298 个 **HTML 错误页** | 0 |
| 真的新图 | — | 1（grok 营销站的 microsoft.svg 合作伙伴 logo） |

原因是 **urllib 对 4xx/5xx 抛 HTTPError**，所以参考实现**从不把 404/403 的 URL
写进 map**；而 curl 默认对 404/403 也 **exit 0**，于是把错误页正文当图片存了下来。
本次 2298 个垃圾文件里有 **1318 个正是 §22 的 srcset 伪 URL**
（`https://docs.grok.com/<页面路径>/onerror=redirect` → 404；
`https://media.x.ai/cdn-cgi/image/fit=scale-down` → 403）。

**关键点：语料图片是 git 跟踪的**（`.gitignore` 里有 `!vendors/*/corpus/**`），
所以这 2298 个 HTML 错误页**会被真的提交进仓库**。当时只差一步就提交了。

**做法**：`curl -ksSLf`（`-f` = HTTP 错误即失败），并额外拒收
`text/html` / `application/json` 的响应体（committed map 里非图片条目恒为 0，
所以这条只是防 200 的 SPA 兜底页被当成图片存）。

### 51.3 另一条容易写错的：**不要**清理「文件已不存在的 map 条目」

第一版脚本结尾有一句「把指向缺失文件的 map 条目删掉」，看起来像清理，实际是**破坏**：
参考实现 `compile.py` **保留**这些陈旧条目（HEAD 实测 **claude 19 条、gemini 20 条**
指向已不在磁盘上的文件），因为 `pack_vendor` 只按 `routes.json` 出章，
陈旧条目不进打包内容；而把它删掉会**改掉那两本书的图集**。
脚本里已显式注释「deliberately NO cleanup」。

### 51.4 怎么发现「curl 重跑写进了垃圾」

三条独立的检查，缺一不可：

1. **map 条目数 vs HEAD**：`+2299` 而不是 `+1` —— 量级不对就说明伪 URL 混进来了；
2. **落盘文件的魔数**：`file` / 读前 8 字节，不是 PNG/JPEG/GIF/SVG/WEBP 就算失败
   （本次 2298 个文件的头是 `<!DOCTYP`）；
3. **map 指向的文件是否都存在**：本次清完垃圾后 `missing_files=0`、`non-image=0`。

**顺手可复用**：`git status --porcelain <vendor>/corpus/images | grep -c "^??"`
给出「这次新增了几张图」，与 map 条目增量对照，一眼能看出多出来的是图还是错误页。

### 51.5 怎么防止复发

- 抓取超过 10 分钟没有新图落地 → 先查 socket 状态，别当「跑得久」。
- 卡死后**只重跑图片阶段**，不要整个重抓（重抓会重复抓几百页）。
- 语料图片是 git 跟踪的 → **提交前必须核对「新增图片数」与「map 条目增量」**，
  数量级不符就说明混进了非图片文件。
- 删垃圾文件用可恢复的回收站工具，别用 `rm`。

---

## 52. 上游「索引瘦身」不等于内容下线：扣子罗盘 83 → 13 章的判定与恢复（2026-12-10）

### 52.1 症状

`fetch --id coze` 报 `ok:true, fetched=5, skipped=892, entries=897`，
但 HEAD 的 routes.json 是 **968** 条 —— **整组 `扣子: 扣子罗盘` 从 83 掉到 12**，
71 章静默消失。`fetch` 本身没有任何警告（§17/§20/§29 的老形态）。

**判据**：这是「上游索引变了」还是「上游把内容删了」？两者从语料里看一模一样，
必须外部取证。

### 52.2 取证：三条证据缺一不可

| 证据 | 本次实测 | 说明 |
|---|---|---|
| ① 路由仍在上游 sitemap 里 | **71/71** 命中 `docs.coze.cn/sitemap.xml`（共 1020 个 `<loc>`） | 上游仍在发布这些页 |
| ② 线上 URL 仍返回正文 | **71/71** = 200，体积 42KB–185KB | 不是软 404 |
| ③ 磁盘上还有缓存副本 | **71/71** 存在 | 内容可恢复 |

补充证据：`https://docs.coze.cn/llms.txt` 的 `## 扣子罗盘` 小节从 83 条被裁到 13 条，
`docs.html` 的导航 payload 里 `扣子罗盘` 分组还在，但 `doc_path` 只剩
`cozeloop_cozeloop-release-notes` 一个 —— **上游把「主索引」瘦身了，页面本身没下线**。

⚠️ **探测 coze 的坑**：`docs.coze.cn` 对不带 User-Agent 的请求返
`{"message":"UA Forbidden. Please use your Agent Model Name as User-Agent","code":400}`，
**400 不是 404**。用 `curl -A "<浏览器 UA>"` 才是真实状态码（仓库里的
`http.py` 用的是浏览器 UA，所以 fetch 本身不受影响）。

### 52.3 处置：恢复，而不是登记为「已复核移除」

三条证据齐了就是**内容丢失**，必须恢复；证据不齐才写进
`scope_gate.REVIEWED_REMOVALS`（登记成「已下线」等于记假账）。
恢复手法见 `.agents/skills/site2epub/scripts/restore_dropped_routes.py`：

- 以 HEAD 的 routes.json 顺序为准合并（保住 TOC 位置与目录层级），
  抓取到的新条目优先（保住上游的标题/内容变化）；
- 用仓库自己的 `fetch_source()` 重抓恢复的页面，拿当天的正文
  （本次 71 页全部重抓成功，0 失败），抓空才回退到缓存副本；
- 指纹交给 `recompute_fingerprints.py`（只算活跃路由，§24）；
- `catalog.json` 的 `chapters` 必须一起对齐（§44），本次 897 → 968。

**体量影响**：恢复的 71 章**本来就在线上那本书里**（HEAD 就是 968 章），
所以 coze.epub 只从 89,757,027 变成 89,781,286 字节（+24KB），
`image-map.json` 逐条比对 **4946 → 4946，0 增 0 改** —— 书的图集没变。

### 52.4 真正的待决项（本次未自行决定）

sitemap 里还有 **40 篇 CozeLoop 新文档**从未进过书（新的 evaluator、
新的 trace report）。三种口径：

| 口径 | 数量 | 性质 |
|---|---|---|
| 上游 llms.txt 现状 | 13 | 上游「精选」的索引 |
| **书现状（本次采用）** | **83** | 保持既有书内容，不增不减 |
| sitemap 全量 | 122 | 上游发布的全部页面 |

新增 40 章属于**范围口径变更**，按任务边界留给人工决定；
本次只做「不丢内容」的修复。

### 52.5 上游正在改名：扣子 → TRAE 轻量版（2026-12-11 生效）

llms.txt 里的公告写明：**扣子将于 12 月 11 日正式升级为 TRAE 轻量版**，
同步启用新品牌标识并**公布全新官网地址**（还有团队版/企业版公告、
账号体系并入豆包飞包）。罗盘那批文档线上正文也已经改口叫「TRAE罗盘轻量版」。

**影响**：`docs.coze.cn/*` 大概率会迁到新域名，**书里的链接会大面积失效**。
所以本次**没有**把修复做成永久性的枚举改动（加了 sitemap 面就会连带收录
那 40 篇新页 = 越权扩范围），而是先把内容守住、把决定项留档；
等改名落地、文档地址稳定后再一次性把枚举面修对。

### 52.6 顺带修正 §51 的「卡死」判据

§51 说「抓取超过 10 分钟没有新图落地 → 先查 socket 状态」。今天实测：
**claude / codex 的图片阶段各耗时约 10 分钟却完全正常**（只是下载超时重试的排空时间，
期间确实零写入，但 socket 正常、没有 CLOSE_WAIT 堆积）。
真正的挂死签名是 **CLOSE_WAIT socket 成堆 + image-map.json 不更新**（grok：42 个 CLOSE_WAIT / 6 个 ESTABLISHED，
卡了 11.5 分钟零写入）。
**所以判据要两条一起看**：零写入超 10 分钟 **且** socket 大量停在 CLOSE_WAIT 才算挂死；
只有零写入而 socket 正常 → 那是正常的慢，不是卡死（§51.5 第 1 条据此补正）。

---

## 53. 枚举面被 WAF 挡 → 路由静默归零，而 fetch 仍报 `ok:true`（grok，2026-12-17）

### 53.1 症状

2026-12-17 每日增量，`fetch --id grok` 返回

```json
{"ok": true, "vendor": "grok", "fetched": 0, "skipped": 115, "entries": 115}
```

**零警告、零报错**，但 HEAD 的 routes.json 是 **442** 条 —— 整本书 **327 章**静默消失：

| group | HEAD | 本轮 | 差 |
|---|---|---|---|
| Build / Grok / Grok Bot / Overview / X Subscription | 115 | 115 | 0 |
| **Grok Help Center** | 157 | **0** | -157 |
| **News** | 97 | **0** | -97 |
| **Grok Product** | 21 | **0** | -21 |
| **Bot Guides** | 52 | **0** | -52 |

这四组**全部**来自 grok.com / spacexsi.com 两个站外域；只有 docs.grok.com 那五组活着。
下一轮重跑仍然 115 条 —— 不是抖动，是稳定复现。

### 53.2 根因：WAF 挑战页 + 一处被吞掉的异常

1. **Cloudflare 挑战**：05:04–05:19 期间 `grok.com` 全站 403，body 是
   `<title>Just a moment...</title>`（challenges.cloudflare.com）。`docs.grok.com`
   与 `spacexsi.com` 同期正常 —— 所以「同站不同 host 表现不同」是这条的指纹。
2. **异常被吞**：`compile.py` 拼 blog_html 时，
   ```python
   sitemap = fetch_text(_origin(vendor.blog_url) + "/sitemap.xml")
   ...
   except Exception:
       pass
   ```
   sitemap 抓取失败 → 静默跳过 → `blog_html` 里没有 grok.com 的 `<loc>`。
3. **枚举面无「下限」概念**：`grok_site_entries()` 把各个面的结果并集起来，
   一个面挂了就少一组，**没有「这组应该有 157 条」这种断言**。
   两个外域面同时被挡 → 结果集为空 → `discover_entries` 仍然拿到了 115 条（docs 面），
   于是 `if not entries: raise` 这道闸门也不触发 → **fetch 报成功**。

> **判据**：一个厂商的路由数**暴跌到只剩某一个枚举面的规模**，
> 且 `fetched=0`，几乎必然是「某个枚举面挂了」，不是「上游下架了」。
> `fetched=0` + 路由数腰斩 = 枚举面故障的组合指纹。

### 53.3 同一堵墙的另一种表现：cursor 硬失败

`fetch --id cursor` 报
`fetch failed after 3 tries: https://cursor.com/docs/release-notes: HTTP Error 403`。
根因是那条 URL 现在 **308 跳到 `https://grok.com/product/build/changelog`**（§52 已记过
上游把 Cursor 的 release-notes 合并成 Grok Build changelog），于是 cursor 的枚举
顺着跳转落进了 grok.com 的挑战页。

**好消息**：cursor 的 fetch 是**硬失败**（rc=1，异常没被吞），routes.json 保持 510 条不变，
语料零损失。**同一天、同一堵墙，一个厂商静默掉 327 章，另一个厂商只是没更新** ——
差别只在「异常有没有被 catch 掉」。

### 53.4 处置：先取证，再恢复（复用 §52 的三件套）

本次 grok 的 327 条按 §52 的三条证据逐条核过：

| 证据 | 实测 |
|---|---|
| ① 路由仍在上游 sitemap | 502 个 `<loc>`（05:16 抓，Cloudflare 封之前），含 157 个 `/help/` + 26 个 `/product/` |
| ② 线上 URL 仍返回正文 | 恢复后 285/327 页当天重抓成功（封禁解除后），42 页因仍在挑战窗口内回退缓存 |
| ③ 磁盘上有缓存副本 | 327/327，合计 21.2MB，**0 个 0 字节页** |

三条齐了 → 是**内容丢失**不是下线 → 用
`.agents/skills/site2epub/scripts/restore_dropped_routes.py grok` 恢复：
`routes.json` 442 → 285 页刷新 + 42 页回退缓存 + 0 错误。
cloudflare 封禁解除后（05:24）再跑一次 `fetch --id grok`，枚举回到 **443** 条
（442 + 1 篇新 News），彻底自愈。

### 53.5 怎么防止复发

1. **每轮必跑 `scope_gate.py`**：它是唯一拦住本次事故的闸门
   （路由数 vs HEAD）。**fetch 报 `ok:true` 不等于路由没丢**（§17/§20/§29/§52 同一规律，
   本条是它的「WAF 变体」）。
2. **枚举面失败要响**：任何 `except Exception: pass` 罩着的枚举源，
   都应当至少在**日志里留痕**。本次静默的根源是「抓不到」和「抓到了但是空的」
   在结果里长得一模一样。
3. **同站多域要分别探**：docs.grok.com 通 ≠ grok.com 通。
   判定枚举面是否健康时，**逐个 host 单独探**，别用一个 host 的成功推断另一个。
4. **WAF 挑战页的指纹**：HTTP 403 + `<title>Just a moment...</title>` +
   `challenges.cloudflare.com`（约 5KB）。它不是「源站 404」，
   重试同一 URL 无效（本次连换 UA + 完整浏览器头都被挡），只能等。
5. **cursor 的教训**：`cursor.com/docs/*` 里有指向 grok.com 的 308，
   所以 cursor 的健康度依赖 grok.com 的可达性 —— 抓 cursor 之前先探 grok.com。

---

## 54. 上游把 sitemap 换成 sitemap index → 整组章节静默归零（grok，2026-12-23）

### 54.1 症状

2026-12-23 每日增量，`fetch --id grok` 返回
`{"ok": true, "vendor": "grok", "fetched": 7, "skipped": 281, "entries": 288}`——
**零警告、零报错**，但 HEAD 的 routes.json 是 **453** 条，整本书少了 **172 章**：

| group | HEAD | 本轮 | 差 |
|---|---|---|---|
| Grok Help Center | 157 | **0** | -157 |
| Grok Product | 21 | 7 | -14 |
| Bot Guides | 58 | 63 | +5 |
| News | 100 | 101 | +1 |

同一天 `fetch --id cursor` 硬失败（`cursor.com/docs/release-notes` → 403）。

### 54.2 根因：sitemap **index**，不是 sitemap **urlset**

`https://grok.com/sitemap.xml` 在 2026-12-23 改成了 sitemap index：

```xml
<sitemapindex>
  <sitemap><loc>https://grok.com/sitemap-app.xml</loc></sitemap>
  <sitemap><loc>https://grok.com/grok-marketing-site/sitemap.xml</loc></sitemap>
</sitemapindex>
```

顶层**一条页面都没有**，只有两个子 sitemap 的地址。适配器
`parse_grok_site()` 只读顶层 `<loc>`，于是「读到了 2 条」就以为枚举完成 ——
那 2 条是子 sitemap 的 URL，路径不匹配任何 `/news/` `/product/` `/help/`
前缀，被 `_site_route()` 全部丢弃。

真正的页面在子 sitemap 里：营销站子 sitemap 有 **158 条 help + 26 条 product +
66 条 news**（413 条 loc）。

**为什么难查**：同一时段 grok.com 也在 Cloudflare 挑战窗口内（HTTP 403 +
`Just a moment...`），所以「枚举面被 WAF 挡」是第一个想到的解释。但**重跑
并不能自愈** —— 06:16 的重跑仍然只得到 288 条：**挑战是间歇性的（10 次探测
9 次 200），而 sitemap index 是永久结构变化**。这两种原因必须分开验证：

| 假设 | 验证方法 | 本次结果 |
|---|---|---|
| WAF 挡了枚举面 | 间隔重探，等挑战解除后重跑 | 挑战解除后重跑仍是 288 → **假设不成立** |
| sitemap 结构变了 | 直接 `curl` sitemap 看它是 index 还是 urlset | 确认是 `<sitemapindex>` → **假设成立** |

### 54.3 取证：与 §52 同一套三条证据

对丢失的 172 条路由逐条核过：

| 证据 | 实测 |
|---|---|
| ① 路由仍在上游 sitemap | **171/172** 命中营销站子 sitemap（剩 1 条是上游改名，见下） |
| ② 线上 URL 仍返回正文 | 抽样 12 条全部 200 + 86KB~999KB 正文，0 条挑战页 |
| ③ 磁盘上有缓存副本 | **172/172** 存在且非空 |

三条齐了 → 内容没下线，是**枚举面没读到**。

### 54.4 修法：解析 sitemap index，把子 sitemap 展开

`xai_nav._expand_sitemap()`：拿到 sitemap 文本后先判断是不是
`<sitemapindex>`，是就把每个子 sitemap 抓下来拼在同一段文本里再解析。
一个代码路径同时吃两种形状，index 就不会再被当成「只有两条 loc」。

修完 grok 枚举 **288 → 460** 条（HEAD 453 + 7 条上游新页），
`Grok Help Center` 157 → 158 全部回来。

**新增的 7 条**里有 5 条是 `bot-guides/how-to-*`（营销站的 bot 指南）——
它们在 HEAD 里没有、但在上游 sitemap 里，且同族的 `bot-guides/how-to-use-ai-for-sales-prospecting-to-scale-gtm-outbound`
本来就在书里，属于同类型页面，**不是** §36 那种程序化 SEO 落地页。

### 54.5 怎么防止复发

1. **sitemap index 是独立于 WAF 的一种枚举面失效**：§53 是「抓不到」，
   本条是「抓到了但是个索引」。**两者症状相同（路由数腰斩），原因不同**，
   而**只有重跑一次能区分**：挑战会自愈，索引不会。
2. **凡是只读顶层 `<loc>` 的解析器，都要能吃 index**：把「发现 `<sitemapindex>`
   就展开子 sitemap」做成通用能力，不要在每个站点各写一遍。
3. **改完枚举必须验证恢复的是「原来的那批」**：本次修完是 460 = HEAD 453 + 7，
   且 `Grok Help Center` 从 0 回到 158 —— 数量对得上才算修好。
4. **cursor 的 403 是同一个上游的连带伤害**：`cursor.com/docs/release-notes`
   308 到 `grok.com/product/build/changelog`，被挑战页挡住。**修好 grok 的枚举后
   cursor 必须重跑**，不能因为「cursor 语料没变」就跳过。
5. **上游改名要和「内容丢失」分开记账**：`news/salesforce-in-grok-bot` 现在
   308 到 `help/grok-bot/salesforce`，是**搬家不是下线**，按既有惯例记进
   `scope_gate.REVIEWED_REMOVALS`（写明新路由名），而不是恢复成两条章节。
