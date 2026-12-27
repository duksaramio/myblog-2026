---
name: hn-roundup
description: >-
  Generate and publish the daily Hacker News Front Page Roundup blog post in English, Korean, and
  Chinese for myblog-2026 (duklee.net). Snapshots the 500 ranked HN IDs (>=200 points), diffs against
  prior archived roundups, fetches primary articles and top HN comments, writes EN, KO, and ZH
  posts with the exact editorial style and Still on the page delta table, verifies npm run build,
  commits and pushes to origin/main, and deploys.
---

# Daily Hacker News Front Page Roundup

Use this runbook to generate, verify, commit, push, and deploy the daily Hacker News Front Page Roundup (`EN` + `KO` + `ZH`) on `duklee.net`.

## 1. Snapshot & Archive Diff
Run the deterministic stdlib-only fetcher script:

```bash
python3 /home/d3lee/my-repos/myblog-2026/scripts/fetch-hn-roundup.py --out /tmp/hn-roundup-<YYYY-MM-DD>.json
```

(Replace `<YYYY-MM-DD>` with today's local date in `America/Los_Angeles`.)

This script:
- Queries the official HN Firebase API (`topstories.json`, 500 IDs) and filters to `score >= 200`.
- Scans all prior `src/content/blog/*-hn-frontpage-roundup.md` files to identify `new_stories` vs. `carryovers` (matched by HN ID or normalized URL) and compute `last_score`, `last_date`, and `delta`.
- Fetches up to 15 top-level HN comments (plus up to 3 top replies each) and best-effort article excerpts for every new story.
- Emits exact summary counts and a pre-formatted `carryover_table_en`.

Read `/tmp/hn-roundup-<YYYY-MM-DD>.json` before writing. For any new story where `article.status` is not `"ok"` (e.g., paywall, Akamai/Cloudflare block, or non-HTML), note that honestly in the write-up and rely on quotes/details from `top_comments` (and web search if needed — never invent article content).

## 2. Write the English Post
Path: `src/content/blog/<YYYY-MM-DD>-hn-frontpage-roundup.md`

### Frontmatter
Always double-quote `title` and `description`:

```yaml
---
title: "Hacker News Front Page Roundup — <Month DD, YYYY>"
pubDate: <YYYY-MM-DD>
description: "<one-sentence punchy hook summarizing the top 3 stories>"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
---
```

### Structure & Editorial Voice
1. **Opening lede paragraph** — Start with the exact numbers from the snapshot JSON, followed by 1–2 dry sentences framing the day's themes and ongoing multi-day arcs:
   > `<cleared_200> of the <total_ranked> ranked ids cleared 200 points at <timestamp_label>, up/down from <yesterday_cleared_200> yesterday. <new_count> stories are new to the archive and <carryover_count> are carryovers, <moved_20_plus_count> of which moved by 20 points or more. ...`
   (If `cleared_200 == yesterday_cleared_200`, write `flat with yesterday`.)

2. **New story sections** (every item in `new_stories`, ordered by `score` descending):
   ```markdown
   ## <Title> — <score:,> points

   **<score:,> points** · <comments:,> comments · [<domain>](<url>) · [HN discussion](https://news.ycombinator.com/item?id=<id>)
   ```
   - Write **2–3 concise, dry, analytical paragraphs** per story (no hype, no bullet dumps, no emoji, no AI filler like "delve", "landscape", or "crucial").
   - Cover **both**:
     1. Concrete facts, mechanisms, dates, version numbers, and claims from the primary source.
     2. The sharpest technical arguments, counter-evidence, receipts, and consensus/split from the HN comment thread.
   - Use native Unicode for units, multipliers, and currency (`858 mm²`, `$80M+`, `250°C`). Never wrap simple numbers or currency in LaTeX.
   - Note explicitly when a post is an older resurfacing link, a tweet/claim without receipts, or a blocked page quoted from comments.

3. **`## Still on the page`**:
   - One short paragraph summarizing `carryover_count`, `moved_20_plus_count`, `unchanged_count`, `lost_points_count`, and `older_than_yesterday_count`, calling out the top 1–2 movers.
   - Paste the exact native GFM Markdown table from `carryover_table_en` (`| Story | Last | <Mon DD> |`).

4. **`## Throughline`**:
   - Three crisp synthesis paragraphs, each opened with a **bold thesis sentence** connecting cross-cutting patterns across multiple stories on the day's front page.
   - End with a single dry closing line.

## 3. Write the Korean Post
Path: `src/content/blog_ko/<YYYY-MM-DD>-hn-frontpage-roundup.md`

- Frontmatter:
  ```yaml
  ---
  title: "Hacker News 프런트 페이지 라운드업 — <YYYY>년 <M>월 <D>일"
  pubDate: <YYYY-MM-DD>
  description: "<natural Korean translation of EN description>"
  draft: false
  tags: ["hacker-news", "roundup", "ai", "tech"]
  lang: "ko"
  ---
  ```
- Translate every paragraph naturally into crisp, idiomatic Korean matching the dry analytical tone of the English post. Keep proper nouns, technical identifiers, product/model names, and exact numbers/scores unchanged.
- Keep every story metadata line identical to the English post:
  `**<score:,> points** · <comments:,> comments · [<domain>](<url>) · [HN discussion](https://news.ycombinator.com/item?id=<id>)`
- Section headings:
  - `## 스틸 온 더 페이지` with table header `| 스토리 | 이전 | <M>월 <D>일 |` (preserving exact URLs, prior scores, dates, today scores, and deltas; translate story titles cleanly).
  - `## 스루라인`

## 4. Write the Chinese Post
Path: `src/content/blog_zh/<YYYY-MM-DD>-hn-frontpage-roundup.md`

- Frontmatter:
  ```yaml
  ---
  title: "Hacker News 首页精选 — <YYYY>年<M>月<D>日"
  pubDate: <YYYY-MM-DD>
  description: "<natural Simplified Chinese translation of EN description>"
  draft: false
  tags: ["hacker-news", "roundup", "ai", "tech"]
  lang: "zh"
  ---
  ```
- Translate every paragraph naturally into crisp, dry, analytical Simplified Chinese matching the English post's tone. Keep proper nouns, technical identifiers, product/model names, URLs, and exact numbers/scores unchanged.
- Story headings: `## <中文标题> — <score:,> 点`
- Story metadata lines:
  `**<score:,> 点** · <comments:,> 条评论 · [<domain>](<url>) · [HN 讨论](https://news.ycombinator.com/item?id=<id>)`
- Section headings:
  - `## 仍在榜上的热门报道` with table header `| 报道标题 | 上期记录 | <M>月<D>日 |` (preserving exact URLs, prior scores, dates, today scores, and deltas; story titles in the carryover table may remain in original English or be cleanly translated).
  - `## 主线脉络`

## 5. Verify, Build, Commit, Push, and Deploy
1. Remove the temporary snapshot file `/tmp/hn-roundup-<YYYY-MM-DD>.json`.
2. Confirm all three files (`blog`, `blog_ko`, `blog_zh`) exist, have valid double-quoted YAML `title` and `description`, matching story counts and scores across EN, KO, and ZH, and no broken table rows.
3. Run `npm run build` and confirm exit code `0`.
4. Stage **only** the three new roundup files:
   ```bash
   git add src/content/blog/<YYYY-MM-DD>-hn-frontpage-roundup.md src/content/blog_ko/<YYYY-MM-DD>-hn-frontpage-roundup.md src/content/blog_zh/<YYYY-MM-DD>-hn-frontpage-roundup.md
   git commit -m "blog: HN front page roundup <YYYY-MM-DD> (+ko, +zh)"
   git push origin main
   ```
5. Run `npm run deploy` to publish live to Cloudflare Workers.
6. Report the summary: date, counts (`cleared_200`, `new_count`, `carryover_count`), build result, commit hash, and deploy URL.
