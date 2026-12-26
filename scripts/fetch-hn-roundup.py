#!/usr/bin/env python3
"""Snapshot Hacker News top stories (>= min-score) and diff against prior roundups.

Stdlib-only Python 3 script for myblog-2026 daily HN Front Page Roundup posts.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import html as html_lib
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo

TZ = ZoneInfo("America/Los_Angeles")
REPO_ROOT = Path(__file__).resolve().parent.parent
ARCHIVE_DIR = REPO_ROOT / "src" / "content" / "blog"
HN_API_BASE = "https://hacker-news.firebaseio.com/v0"
USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
)

LEDE_RE = re.compile(r"(\d+)\s+of\s+the\s+500\s+ranked\s+ids\s+cleared\s+200\s+points", re.I)
WRITEUP_META_RE = re.compile(
    r"^\*\*([\d,]+)\s+points?\*\*\s+·\s+[\d,]+\s+comments?\s+·\s+\[[^\]]+\]\(([^)]+)\)\s+·\s+\[HN discussion\]\(https://news\.ycombinator\.com/item\?id=(\d+)\)",
    re.M,
)
TABLE_ROW_RE = re.compile(
    r"^\|\s*\[(?:\\.|[^\]])*\]\(([^)]+)\)\s*\|\s*([\d,]+)\s*\((\d{2}-\d{2})\)\s*\|\s*([\d,]+)\s*\([^)]+\)\s*\|$",
    re.M,
)
HN_ITEM_ID_RE = re.compile(r"news\.ycombinator\.com/item\?id=(\d+)")
SCRIPT_STYLE_RE = re.compile(r"<(script|style|noscript|svg|head)\b[^>]*>.*?</\1>", re.I | re.S)
TAG_RE = re.compile(r"<[^>]+>")
WS_RE = re.compile(r"\s+")


def normalize_url(raw_url: str) -> str:
    if not raw_url:
        return ""
    raw_url = raw_url.strip()
    try:
        parsed = urllib.parse.urlsplit(raw_url)
    except ValueError:
        return raw_url.rstrip("/")
    scheme = parsed.scheme.lower()
    netloc = parsed.netloc.lower()
    path = parsed.path.rstrip("/")
    return urllib.parse.urlunsplit((scheme, netloc, path, parsed.query, ""))


def extract_domain(url: str) -> str:
    if not url:
        return "news.ycombinator.com"
    try:
        host = urllib.parse.urlsplit(url).netloc.lower()
    except ValueError:
        return "news.ycombinator.com"
    if host.startswith("www."):
        host = host[4:]
    return host or "news.ycombinator.com"


def strip_html(raw_html: str) -> str:
    if not raw_html:
        return ""
    text = re.sub(r"<p\s*/?>|<br\s*/?>", "\n", raw_html, flags=re.I)
    text = SCRIPT_STYLE_RE.sub(" ", text)
    text = TAG_RE.sub(" ", text)
    text = html_lib.unescape(text)
    lines = [WS_RE.sub(" ", line).strip() for line in text.splitlines()]
    return "\n".join(line for line in lines if line)


def escape_md_table_title(title: str) -> str:
    title = title.replace("\\", "\\\\")
    title = title.replace("|", "\\|")
    title = title.replace("[", "\\[")
    title = title.replace("]", "\\]")
    return title


def parse_archive(target_date: str) -> dict:
    """Scan prior *-hn-frontpage-roundup.md files to build score/date archive."""
    # Map key -> (full_date_YYYY_MM_DD, score, mm_dd)
    by_id: dict[str, tuple[str, int, str]] = {}
    by_url: dict[str, tuple[str, int, str]] = {}
    yesterday_cleared: int | None = None
    yesterday_date: str | None = None
    yesterday_mm_dd: str | None = None

    files = sorted(ARCHIVE_DIR.glob("*-hn-frontpage-roundup.md"))
    prior_files = []
    for path in files:
        m = re.match(r"^(\d{4}-\d{2}-\d{2})-hn-frontpage-roundup\.md$", path.name)
        if not m:
            continue
        file_date = m.group(1)
        if file_date >= target_date:
            continue
        prior_files.append((file_date, path))

    prior_files.sort(key=lambda pair: pair[0])

    for file_date, path in prior_files:
        mm_dd = file_date[5:]  # MM-DD
        content = path.read_text(encoding="utf-8", errors="replace")

        lede_match = LEDE_RE.search(content)
        if lede_match:
            yesterday_cleared = int(lede_match.group(1))
            yesterday_date = file_date
            yesterday_mm_dd = mm_dd

        for meta_match in WRITEUP_META_RE.finditer(content):
            score = int(meta_match.group(1).replace(",", ""))
            story_url = meta_match.group(2).strip()
            hn_id = meta_match.group(3)
            by_id[hn_id] = (file_date, score, mm_dd)
            norm = normalize_url(story_url)
            if norm:
                by_url[norm] = (file_date, score, mm_dd)

        for row_match in TABLE_ROW_RE.finditer(content):
            story_url = row_match.group(1).strip()
            today_score = int(row_match.group(4).replace(",", ""))
            norm = normalize_url(story_url)
            if norm:
                by_url[norm] = (file_date, today_score, mm_dd)
            hn_match = HN_ITEM_ID_RE.search(story_url)
            if hn_match:
                by_id[hn_match.group(1)] = (file_date, today_score, mm_dd)

    return {
        "by_id": by_id,
        "by_url": by_url,
        "yesterday_cleared_200": yesterday_cleared,
        "yesterday_date": yesterday_date,
        "yesterday_mm_dd": yesterday_mm_dd,
        "archive_files_scanned": len(prior_files),
    }


def fetch_json(url: str, timeout: int = 10):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_item(item_id: int, timeout: int = 10) -> dict | None:
    try:
        data = fetch_json(f"{HN_API_BASE}/item/{item_id}.json", timeout=timeout)
        return data if isinstance(data, dict) else None
    except Exception:
        return None


def fetch_comments_for_story(story: dict, max_top: int, max_replies: int = 3) -> list[dict]:
    kids = story.get("kids") or []
    top_ids = kids[:max_top]
    if not top_ids:
        return []

    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
        top_items = list(pool.map(fetch_item, top_ids))

    comments: list[dict] = []
    for item in top_items:
        if not item or item.get("deleted") or item.get("dead"):
            continue
        text = strip_html(item.get("text") or "")
        if not text:
            continue
        entry = {
            "id": item.get("id"),
            "by": item.get("by", "unknown"),
            "text": text[:1800],
            "replies": [],
        }
        reply_ids = (item.get("kids") or [])[:max_replies]
        if reply_ids:
            with concurrent.futures.ThreadPoolExecutor(max_workers=6) as rpool:
                reply_items = list(rpool.map(fetch_item, reply_ids))
            for reply in reply_items:
                if not reply or reply.get("deleted") or reply.get("dead"):
                    continue
                rtext = strip_html(reply.get("text") or "")
                if rtext:
                    entry["replies"].append(
                        {
                            "id": reply.get("id"),
                            "by": reply.get("by", "unknown"),
                            "text": rtext[:1200],
                        }
                    )
        comments.append(entry)
    return comments


def fetch_article_text(url: str, max_bytes: int = 262144, max_chars: int = 3500) -> dict:
    if not url:
        return {"status": "self_post", "excerpt": ""}
    if any(url.lower().endswith(ext) for ext in (".pdf", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".zip")):
        return {"status": "non_html_extension", "excerpt": ""}
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "text/html,application/xhtml+xml,text/plain;q=0.9,*/*;q=0.1",
            "Accept-Language": "en-US,en;q=0.9",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=8) as resp:
            content_type = resp.headers.get("Content-Type", "").lower()
            if not any(t in content_type for t in ("text/html", "text/plain", "application/xhtml+xml")):
                return {"status": f"skipped_content_type:{content_type.split(';')[0]}", "excerpt": ""}
            raw = resp.read(max_bytes)
            charset = resp.headers.get_content_charset() or "utf-8"
            decoded = raw.decode(charset, errors="replace")
            cleaned = strip_html(decoded)
            return {
                "status": "ok",
                "http_code": getattr(resp, "status", 200),
                "excerpt": cleaned[:max_chars],
            }
    except urllib.error.HTTPError as exc:
        return {"status": f"http_error:{exc.code}", "excerpt": ""}
    except Exception as exc:
        return {"status": f"error:{type(exc).__name__}", "excerpt": ""}


def format_delta(delta: int) -> str:
    if delta >= 0:
        return f"+{delta:,}"
    return f"{delta:,}"


def main() -> int:
    now_la = dt.datetime.now(TZ)
    parser = argparse.ArgumentParser(description="Snapshot HN top stories and diff against archive.")
    parser.add_argument(
        "--date",
        default=now_la.strftime("%Y-%m-%d"),
        help="Target roundup date in YYYY-MM-DD (default: today in America/Los_Angeles)",
    )
    parser.add_argument("--min-score", type=int, default=200, help="Minimum HN score threshold (default: 200)")
    parser.add_argument("--comments", type=int, default=15, help="Top-level comments per new story (default: 15)")
    parser.add_argument("--no-fetch-articles", action="store_true", help="Skip fetching external article HTML")
    parser.add_argument("--out", default="", help="Output JSON path (default: /tmp/hn-roundup-<date>.json)")
    args = parser.parse_args()

    target_date = args.date
    target_dt = dt.date.fromisoformat(target_date)
    mon_dd = f"{target_dt.strftime('%b')} {target_dt.day}"
    out_path = Path(args.out) if args.out else Path(f"/tmp/hn-roundup-{target_date}.json")

    tz_abbr = now_la.strftime("%Z") or "PT"
    timestamp_label = f"{now_la.strftime('%H:%M')} {tz_abbr}"

    archive = parse_archive(target_date)
    by_id: dict[str, tuple[str, int, str]] = archive["by_id"]
    by_url: dict[str, tuple[str, int, str]] = archive["by_url"]
    yesterday_mm_dd = archive["yesterday_mm_dd"]

    try:
        top_ids = fetch_json(f"{HN_API_BASE}/topstories.json", timeout=15)
    except Exception as exc:
        print(f"ERROR: failed to fetch HN topstories.json: {exc}", file=sys.stderr)
        return 1

    if not isinstance(top_ids, list):
        print("ERROR: unexpected topstories.json response format", file=sys.stderr)
        return 1

    with concurrent.futures.ThreadPoolExecutor(max_workers=24) as pool:
        items = list(pool.map(fetch_item, top_ids))

    cleared_stories: list[dict] = []
    for item in items:
        if not item or item.get("deleted") or item.get("dead"):
            continue
        if item.get("type") not in (None, "story", "poll", "job"):
            continue
        score = int(item.get("score") or 0)
        if score >= args.min_score:
            cleared_stories.append(item)

    new_stories: list[dict] = []
    carryovers: list[dict] = []

    for item in cleared_stories:
        hn_id = str(item["id"])
        hn_url = f"https://news.ycombinator.com/item?id={hn_id}"
        story_url = (item.get("url") or "").strip() or hn_url
        norm_url = normalize_url(story_url)
        score = int(item.get("score") or 0)
        comments_count = int(item.get("descendants") or 0)
        title = (item.get("title") or "").strip()

        prev_id = by_id.get(hn_id)
        prev_url = by_url.get(norm_url) if norm_url else None
        candidates = [p for p in (prev_id, prev_url) if p is not None]
        if candidates:
            _, last_score, last_date = max(candidates, key=lambda p: (p[0], p[1]))
            delta = score - last_score
            carryovers.append(
                {
                    "id": item["id"],
                    "title": title,
                    "url": story_url,
                    "hn_url": hn_url,
                    "domain": extract_domain(story_url),
                    "score": score,
                    "comments_count": comments_count,
                    "last_score": last_score,
                    "last_date": last_date,
                    "delta": delta,
                }
            )
        else:
            new_stories.append(
                {
                    "id": item["id"],
                    "title": title,
                    "url": story_url,
                    "hn_url": hn_url,
                    "domain": extract_domain(story_url),
                    "score": score,
                    "comments_count": comments_count,
                    "by": item.get("by", ""),
                    "time": item.get("time"),
                    "self_text": strip_html(item.get("text") or ""),
                    "kids": item.get("kids") or [],
                }
            )

    new_stories.sort(key=lambda s: (-s["score"], -s["comments_count"]))
    carryovers.sort(key=lambda s: (-s["delta"], -s["score"]))

    # Enrich new stories with comments and (optionally) article excerpts
    for story in new_stories:
        story["top_comments"] = fetch_comments_for_story(story, max_top=args.comments)
        if args.no_fetch_articles:
            story["article"] = {"status": "skipped_flag", "excerpt": story["self_text"][:3500]}
        elif story["url"] == story["hn_url"]:
            story["article"] = {"status": "self_post", "excerpt": story["self_text"][:3500]}
        else:
            story["article"] = fetch_article_text(story["url"])
        story.pop("kids", None)

    moved_20_plus = sum(1 for c in carryovers if c["delta"] >= 20)
    unchanged = sum(1 for c in carryovers if c["delta"] == 0)
    lost_points = sum(1 for c in carryovers if c["delta"] < 0)
    older_than_yesterday = (
        sum(1 for c in carryovers if c["last_date"] != yesterday_mm_dd)
        if yesterday_mm_dd
        else 0
    )

    table_lines = [
        f"| Story | Last | {mon_dd} |",
        "| --- | --- | --- |",
    ]
    for c in carryovers:
        esc_title = escape_md_table_title(c["title"])
        table_lines.append(
            f"| [{esc_title}]({c['url']}) | {c['last_score']:,} ({c['last_date']}) | {c['score']:,} ({format_delta(c['delta'])}) |"
        )
    carryover_table_en = "\n".join(table_lines)

    payload = {
        "date": target_date,
        "mon_dd": mon_dd,
        "timestamp_iso": now_la.isoformat(),
        "timestamp_label": timestamp_label,
        "min_score": args.min_score,
        "archive_files_scanned": archive["archive_files_scanned"],
        "total_ranked": len(top_ids),
        "cleared_200": len(cleared_stories),
        "yesterday_cleared_200": archive["yesterday_cleared_200"],
        "yesterday_date": archive["yesterday_date"],
        "yesterday_mm_dd": yesterday_mm_dd,
        "new_count": len(new_stories),
        "carryover_count": len(carryovers),
        "moved_20_plus_count": moved_20_plus,
        "unchanged_count": unchanged,
        "lost_points_count": lost_points,
        "older_than_yesterday_count": older_than_yesterday,
        "new_stories": new_stories,
        "carryovers": carryovers,
        "carryover_table_en": carryover_table_en,
    }

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")

    print(
        f"Snapshot {target_date} ({timestamp_label}): "
        f"{len(cleared_stories)}/{len(top_ids)} cleared {args.min_score} pts "
        f"(yesterday: {archive['yesterday_cleared_200']} on {archive['yesterday_date']})"
    )
    print(
        f"New: {len(new_stories)} | Carryovers: {len(carryovers)} | "
        f"Moved >=20: {moved_20_plus} | Unchanged: {unchanged} | "
        f"Lost: {lost_points} | Older than yesterday: {older_than_yesterday}"
    )
    print(f"Archive files scanned: {archive['archive_files_scanned']}")
    print(f"Wrote: {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
