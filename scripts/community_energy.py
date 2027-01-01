#!/usr/bin/env python3
"""Render the organization community banner from public GitHub PR aggregates.

No access token or personal identifiers are persisted. Complete search pages
are required; errors abort before the publication workflow touches its branch.
"""
from __future__ import annotations

import argparse
import json
import math
import shutil
import subprocess
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ORG = "cubrid-lab"
START = date(2026, 9, 1)
MAINTAINER_ID = 8798819
PER_PAGE = 100
SEARCH_LIMIT = 1000
API = "https://api.github.com/search/issues"
ASSETS = Path(__file__).resolve().parents[1] / "assets" / "community-energy"
WIDTH, HEIGHT = 1672, 941
# Keep the energy ball inside the sky while still growing with the community.
MAX_RADIUS = 176


def request_page(start: date, end: date, page: int) -> dict:
    query = f"org:{ORG} is:pr is:merged is:public merged:{start}..{end} -author:yeongseon"
    url = API + "?" + urllib.parse.urlencode({
        "q": query, "sort": "created", "order": "asc",
        "per_page": PER_PAGE, "page": page,
    })
    # Public-only unauthenticated search: no cross-repository token assumptions.
    req = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "cubrid-lab-community-energy",
        "X-GitHub-Api-Version": "2022-11-28",
    })
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            # GitHub's unauthenticated search rate limit is commonly 10/min.
            if attempt == 2 or error.code not in {403, 429}:
                raise
            if error.headers.get("Retry-After"):
                delay = float(error.headers["Retry-After"])
            elif error.headers.get("X-RateLimit-Remaining") == "0":
                delay = float(error.headers["X-RateLimit-Reset"]) - time.time() + 2
            else:
                raise
            if not math.isfinite(delay) or delay > 75:
                raise RuntimeError("search rate-limit reset outside bounded retry") from error
            time.sleep(max(1, delay))
    raise RuntimeError("search retries exhausted")


def validate_page(data: dict) -> tuple[int, list]:
    if not isinstance(data, dict) or data.get("incomplete_results") is not False:
        raise ValueError("GitHub search returned incomplete results")
    total, items = data.get("total_count"), data.get("items")
    if type(total) is not int or total < 0 or not isinstance(items, list):
        raise ValueError("invalid search response")
    return total, items


def fetch_window(start: date, end: date, get_page=request_page) -> list[dict]:
    """Return a complete, nonoverlapping inclusive date window."""
    total, initial = validate_page(get_page(start, end, 1))
    if total > SEARCH_LIMIT:
        if start == end:
            raise ValueError(f"search exceeds {SEARCH_LIMIT} results on {start}")
        mid = start + (end - start) // 2
        return fetch_window(start, mid, get_page) + fetch_window(mid + timedelta(days=1), end, get_page)
    if len(initial) != min(total, PER_PAGE):
        raise ValueError("first search page length changed")
    items = list(initial)
    for page in range(2, math.ceil(total / PER_PAGE) + 1):
        page_total, batch = validate_page(get_page(start, end, page))
        if page_total != total or len(batch) != min(PER_PAGE, total - len(items)):
            raise ValueError("search changed while paginating; retry next run")
        items.extend(batch)
    ids = [item.get("id") for item in items]
    if len(items) != total or any(type(i) is not int for i in ids) or len(set(ids)) != total:
        raise ValueError("search missing or duplicating PR IDs")
    return items


def snapshot(items: list[dict], through: datetime) -> dict:
    seen, accounts = set(), set()
    merged_prs = 0
    for item in items:
        identifier = item.get("id")
        if type(identifier) is not int or identifier in seen:
            raise ValueError("invalid or duplicate PR across date windows")
        seen.add(identifier)
        if not str(item.get("repository_url", "")).startswith(f"https://api.github.com/repos/{ORG}/"):
            raise ValueError("unexpected repository outside the organization")
        pr = item.get("pull_request")
        if not isinstance(pr, dict) or not pr.get("merged_at"):
            raise ValueError("search item has no merge timestamp")
        merged = datetime.fromisoformat(pr["merged_at"].replace("Z", "+00:00"))
        if merged.tzinfo is None or not START <= merged.date() <= through.date():
            raise ValueError("merged timestamp outside query window")
        if merged > through:
            continue
        user = item.get("user")
        if not isinstance(user, dict) or type(user.get("id")) is not int or not user.get("login") or not user.get("type"):
            raise ValueError("missing author data; not publishing a partial count")
        login = user["login"].casefold()
        if user["type"] != "User" or login.endswith("[bot]") or login in {"yeongseon", "ghost"} or user["id"] == MAINTAINER_ID:
            continue
        accounts.add(user["id"])
        merged_prs += 1
    return {
        "schema_version": 1, "start_utc": START.isoformat(),
        "through_utc": through.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "external_accounts": len(accounts), "merged_external_prs": merged_prs,
    }


def radius(count: int) -> int:
    """Bounded, monotonic radius (squared radius rises with contribution count)."""
    if count < 0:
        raise ValueError("negative count")
    return round(MAX_RADIUS * math.sqrt(count / (count + 60))) if count else 0


def validate_snapshot(data: dict) -> None:
    if set(data) != {"schema_version", "start_utc", "through_utc", "external_accounts", "merged_external_prs"}:
        raise ValueError("unexpected aggregate schema")
    if data["schema_version"] != 1 or data["start_utc"] != START.isoformat():
        raise ValueError("unexpected aggregate period")
    through = datetime.strptime(data["through_utc"], "%Y-%m-%dT%H:%M:%SZ")
    if through.date() < START:
        raise ValueError("aggregate ends before start")
    n, p = data["external_accounts"], data["merged_external_prs"]
    if type(n) is not int or type(p) is not int or not 0 <= n <= p:
        raise ValueError("invalid aggregate counts")


def render(data: dict, out: Path, assets: Path = ASSETS) -> None:
    """Composite a data-sized sphere, exact text, and original backdrop."""
    validate_snapshot(data)
    tool = shutil.which("magick") or shutil.which("convert")
    if not tool:
        raise RuntimeError("ImageMagick required")
    out.mkdir(parents=True, exist_ok=True)
    n, p = data["external_accounts"], data["merged_external_prs"]
    r = radius(n)
    # The artists' beams gather by the guardian's raised hands.  Scale the globe
    # from the original energy texture; the sky/background never changes.
    cmd = [tool, str(assets / "earth.webp")]
    if r:
        cmd += ["(", str(assets / "orb.webp"), "-resize", f"{2*r}x{2*r}!", ")",
                "-geometry", f"+{1208-r}+{195-r}", "-compose", "over", "-composite"]
    # Native README text duplicates the essential message/labels for small
    # screens and screen readers. Labels are typeset, not invented logo art.
    cmd += ["-gravity", "NorthWest", "-font", "DejaVu-Sans-Bold", "-fill", "#f5fbff",
            "-pointsize", "67", "-annotate", "+65+45", "Coding agents of Earth,",
            "-fill", "#84eeff", "-pointsize", "80", "-annotate", "+65+124", "lend us your power!",
            "-fill", "#ffffff", "-pointsize", "88", "-annotate", "+65+248", f"{n:,}",
            "-annotate", "+465+248", f"{p:,}",
            "-font", "DejaVu-Sans", "-fill", "#c8eaff", "-pointsize", "36",
            "-annotate", "+69+348", "External accounts", "-annotate", "+469+348", "Merged PRs",
            "-pointsize", "28", "-annotate", "+70+406", f"Since Sep 2026  •  {data['through_utc'][:10]} UTC"]
    # Names are nominative labels for the invented illustrative robots.
    for x, y, label in [(130, 882, "Codex"), (352, 857, "Copilot"), (624, 843, "Claude"), (861, 807, "Grok"), (1342, 785, "DeepSeek"), (1510, 831, "Gemini")]:
        cmd += ["-font", "DejaVu-Sans-Bold", "-pointsize", "36", "-stroke", "#04152d",
                "-strokewidth", "5", "-fill", "#f4fbff", "-annotate", f"+{x}+{y}", label,
                "-stroke", "none", "-annotate", f"+{x}+{y}", label]
    with tempfile.TemporaryDirectory(dir=out) as temp:
        tmp = Path(temp)
        image_path = tmp / "banner.webp"
        subprocess.run(cmd + ["-strip", "-quality", "86", str(image_path)], check=True)
        if image_path.stat().st_size == 0:
            raise ValueError("empty generated image")
        (tmp / "latest.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        image_path.replace(out / image_path.name)
        (tmp / "latest.json").replace(out / "latest.json")


def collection_cutoff(now: datetime, include_current_day: bool = False) -> datetime:
    now = now.astimezone(timezone.utc).replace(microsecond=0)
    if include_current_day:
        return now
    yesterday = now.date() - timedelta(days=1)
    return datetime.combine(yesterday, datetime.max.time().replace(microsecond=0), tzinfo=timezone.utc)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", required=True, type=Path)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--snapshot", type=Path, help="offline rendering from a verified aggregate JSON file")
    source.add_argument("--include-current-day", action="store_true", help="manual refresh up to a fixed current UTC timestamp")
    args = parser.parse_args()
    if args.snapshot:
        data = json.loads(args.snapshot.read_text(encoding="utf-8"))
    else:
        # Scheduled runs use completed UTC days; manual runs freeze the current
        # time and discard PRs merged later. Pagination changes still fail closed.
        through = collection_cutoff(datetime.now(timezone.utc), args.include_current_day)
        data = snapshot(fetch_window(START, through.date()), through)
    render(data, args.output_dir)
    print(json.dumps(data, sort_keys=True))


if __name__ == "__main__":
    main()
