---
name: update-library
description: >-
  Use this skill whenever the user pastes one or more URLs for books, movies, or TV series
  (e.g., IMDb, Amazon, Goodreads, Letterboxd, TMDB, Rotten Tomatoes, Wikipedia, or publisher
  pages) to research each item, update src/data/library.json, verify cover images and
  npm run build, and commit and push to origin/main.
---

# Library URL Ingestion Workflow

Use this runbook whenever the user pastes book, movie, or TV series URLs to add or update entries in `src/data/library.json`.

## 1. Parse Input
- Accept one or multiple URLs in a single message.
- Extract any optional hints accompanying each URL:
  - **Status:** `completed`, `reading`, `watching`, `plan-to-read`, or `plan-to-watch`
  - **Rating:** numeric score `0`–`10`
  - **Review / Notes:** short personal note
  - **Date:** `YYYY-MM-DD` (defaults to current local date when status is `completed`, `reading`, or `watching`)

## 2. Research Metadata
For each URL, research the item using web search and/or HTTP fetch to determine every field accurately:

- `id`: kebab-case lowercase slug of the canonical English title (ASCII letters, digits, hyphens).
- `title`: canonical English title.
- `type`: `"book"`, `"movie"`, or `"tv"`.
- `creator`: Author (`book`), Director (`movie`), or Creator / Showrunner / Lead Director (`tv`).
- `releaseYear`: integer publication or initial release year.
- `genres`: 2–4 genres normalized against existing values in `src/data/library.json` (e.g., use `"Mathematics"` not `"Math"`, `"Sci-Fi"` not `"Science Fiction"`, `"Dark Comedy"` not `"Black Comedy"`).
- `externalUrl`:
  - Books: canonical Amazon product URL (`https://www.amazon.com/dp/...`).
  - Movies / TV: canonical IMDb title URL (`https://www.imdb.com/title/tt.../`).
  - Fallback to the user's canonical URL if neither exists.
- `coverUrl`: authentic, verified cover or poster image URL (**never AI-generated**).
  - Preferred sources: IMDb (`m.media-amazon.com`), TMDB (`image.tmdb.org`), or Wikipedia for movies/TV; OpenLibrary (real ISBN only — never pass a Kindle ASIN `B0...` to `covers.openlibrary.org/b/isbn/`), official publisher CDN (O'Reilly, Manning, etc.), or Amazon cover (`m.media-amazon.com`) for books.
  - Every `coverUrl` must pass a programmatic HTTP check confirming HTTP `200`, `Content-Type: image/*`, and size `> 1000` bytes (rejecting OpenLibrary's 43-byte 1×1 transparent GIF placeholders).
- `backdropColor`: CSS `linear-gradient(135deg, ...)` matching the item's visual tone.

## 3. Deduplicate & Apply Defaults
- **Deduplication first:** Check `src/data/library.json` by both `id` and `externalUrl`. If the item already exists, **update it in place** rather than appending a duplicate entry, preserving existing non-empty `rating` and `review` unless the user overrides them.
- **Defaults for new entries:**
  - User provided a rating, review, or stated watched / read / finished → `status: "completed"`, `watchDate: "<YYYY-MM-DD>"`.
  - User specified `reading` or `watching` → use that status with `watchDate: "<YYYY-MM-DD>"` and `rating: <user rating or 0>`.
  - Bare URL(s) with no status or rating → default books to `"plan-to-read"` and movies/TV to `"plan-to-watch"`, with `rating: 0`, `review: ""`, and `watchDate: ""`. Note the applied default status in the final summary so the user can adjust it if needed.

## 4. Update `src/data/library.json` & Validate
- Keep the exact 13-field object schema on every record with 2-space indentation:
  `id`, `title`, `type`, `status`, `releaseYear`, `creator`, `rating`, `review`, `watchDate`, `genres`, `backdropColor`, `externalUrl`, `coverUrl`.
- Verify every newly added or changed `coverUrl` returns a real image:
  ```bash
  curl -sI -L --max-time 10 "<COVER_URL>" | grep -iE '^(http/|content-type:|content-length:)'
  ```
  (Confirm final HTTP `200`, `image/*` content-type, and `content-length` > 1000 bytes; if `content-length` is omitted, download and check actual byte count.)
- Validate the full JSON file before building:
  ```bash
  python3 -c '
  import json, collections
  with open("src/data/library.json") as f:
      data = json.load(f)
  required = {"id","title","type","status","releaseYear","creator","rating","review","watchDate","genres","backdropColor","externalUrl","coverUrl"}
  valid_types = {"book", "movie", "tv"}
  valid_statuses = {"completed", "reading", "watching", "plan-to-read", "plan-to-watch"}
  ids = [d["id"] for d in data]
  dups = [k for k, v in collections.Counter(ids).items() if v > 1]
  assert not dups, f"Duplicate IDs: {dups}"
  for d in data:
      assert set(d.keys()) == required, f"Bad keys on {d.get(\"id\")}: {set(d.keys()) ^ required}"
      assert d["type"] in valid_types, f"Bad type on {d[\"id\"]}: {d[\"type\"]}"
      assert d["status"] in valid_statuses, f"Bad status on {d[\"id\"]}: {d[\"status\"]}"
      assert isinstance(d["releaseYear"], int), f"Non-int releaseYear on {d[\"id\"]}"
      assert "openlibrary.org/b/isbn/B0" not in d["coverUrl"], f"ASIN OpenLibrary URL on {d[\"id\"]}"
  print(f"library.json OK: {len(data)} items")
  '
  ```

## 5. Build, Commit, and Push
1. Run `npm run build` and confirm exit code `0`.
2. Stage **only** `src/data/library.json`:
   ```bash
   git add src/data/library.json
   git commit -m "Add <title(s)> to library"
   git push origin main
   ```
   (Use `"Update library: <title(s)>"` when modifying existing entries.)
3. Do **not** run `npm run deploy` unless the user explicitly requests a deploy.
4. Report a concise summary listing each added/updated item (title, type, status, year, creator, rating, cover status), the build result, and the commit hash.
