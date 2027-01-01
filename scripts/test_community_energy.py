import json
import tempfile
import unittest
import urllib.error
from datetime import date, datetime, timezone
from pathlib import Path
from unittest.mock import patch

from community_energy import (
    START, collection_cutoff, fetch_window, radius, render, request_page, snapshot, validate_snapshot,
)


def item(n, user_id=None, login="contributor", kind="User", merged="2026-09-03T00:00:00Z"):
    return {
        "id": n,
        "repository_url": "https://api.github.com/repos/cubrid-lab/project",
        "user": {"id": user_id if user_id is not None else n, "login": login, "type": kind},
        "pull_request": {"merged_at": merged},
    }


def page(total, items, incomplete=False):
    return {"total_count": total, "items": items, "incomplete_results": incomplete}


class SearchTests(unittest.TestCase):
    def test_elapsed_rate_limit_reset_retries(self):
        from io import BytesIO
        error = urllib.error.HTTPError(
            "https://api.github.com/search/issues", 403, "rate limited",
            {"X-RateLimit-Remaining": "0", "X-RateLimit-Reset": "90"}, None,
        )
        with patch("community_energy.urllib.request.urlopen", side_effect=[error, BytesIO(b'{"total_count":0,"items":[],"incomplete_results":false}')]), patch("community_energy.time.time", return_value=100), patch("community_energy.time.sleep") as sleep:
            self.assertEqual(request_page(START, START, 1)["total_count"], 0)
            sleep.assert_called_once_with(1)

    def test_pagination(self):
        calls = []
        def query(start, end, p):
            calls.append(p)
            return page(101, [item(i) for i in range(1, 101)] if p == 1 else [item(101)])
        self.assertEqual(len(fetch_window(START, START, query)), 101)
        self.assertEqual(calls, [1, 2])

    def test_partition(self):
        end = date(2026, 9, 2)
        def query(start, stop, p):
            if start != stop:
                return page(1001, [])
            return page(1, [item(start.day)])
        self.assertEqual([x["id"] for x in fetch_window(START, end, query)], [1, 2])

    def test_too_many_on_single_day(self):
        with self.assertRaisesRegex(ValueError, "exceeds"):
            fetch_window(START, START, lambda *_: page(1001, []))

    def test_incomplete_or_short_page(self):
        for response in (page(1, [item(1)], True), page(2, [item(1)])):
            with self.assertRaises(ValueError):
                fetch_window(START, START, lambda *_: response)

    def test_duplicate_or_moving_total(self):
        with self.assertRaises(ValueError):
            fetch_window(START, START, lambda *_: page(2, [item(1), item(1)]))
        with self.assertRaises(ValueError):
            fetch_window(START, START, lambda s, e, p: page(101, [item(i) for i in range(100)]) if p == 1 else page(102, [item(101)]))


class AggregateTests(unittest.TestCase):
    through = datetime(2026, 9, 3, 12, tzinfo=timezone.utc)

    def test_collection_cutoffs(self):
        now = datetime(2027, 1, 1, 11, 34, 8, 123456, tzinfo=timezone.utc)
        self.assertEqual(collection_cutoff(now), datetime(2026, 12, 31, 23, 59, 59, tzinfo=timezone.utc))
        self.assertEqual(collection_cutoff(now, True), now.replace(microsecond=0))
        stats = snapshot([
            item(1, merged="2027-01-01T11:34:08Z"),
            item(2, merged="2027-01-01T11:34:09Z"),
        ], collection_cutoff(now, True))
        self.assertEqual(stats["merged_external_prs"], 1)

    def test_count_by_stable_id_and_exclusions(self):
        values = [
            item(1, 22, "same"), item(2, 22, "renamed"), item(3, 33, "another"),
            item(4, 44, "dependabot[bot]", "Bot"),
            item(5, 55, "someone[bot]"),
            item(6, 8798819, "renamed-maintainer"), item(7, 77, "yeongseon"),
            item(8, 88, "ghost"), item(9, 99, "later", merged="2026-09-03T14:00:00Z"),
        ]
        stats = snapshot(values, self.through)
        self.assertEqual(stats["external_accounts"], 2)
        self.assertEqual(stats["merged_external_prs"], 3)
        self.assertNotIn("same", json.dumps(stats))

    def test_malformed_author_or_duplicate_fail(self):
        bad = item(1)
        bad["user"] = None
        with self.assertRaises(ValueError):
            snapshot([bad], self.through)
        with self.assertRaises(ValueError):
            snapshot([item(1), item(1)], self.through)

    def test_radius_monotonic_and_bounded(self):
        values = [radius(n) for n in (0, 20, 64, 82, 148, 500, 10000)]
        self.assertEqual(values, sorted(values))
        self.assertEqual(values[0], 0)
        self.assertLess(values[1], values[4])
        self.assertLessEqual(values[-1], 176)

    def test_bad_snapshot_rejected(self):
        with self.assertRaises(ValueError):
            validate_snapshot({"external_accounts": 25})

    def test_render_failure_retains_previous_outputs(self):
        data = snapshot([item(1)], self.through)
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            (out / "banner.webp").write_bytes(b"old-banner")
            (out / "latest.json").write_text("old-json")
            with patch("community_energy.shutil.which", return_value="/usr/bin/magick"), patch(
                "community_energy.subprocess.run", side_effect=RuntimeError("render failed")
            ):
                with self.assertRaises(RuntimeError):
                    render(data, out)
            self.assertEqual((out / "banner.webp").read_bytes(), b"old-banner")
            self.assertEqual((out / "latest.json").read_text(), "old-json")


if __name__ == "__main__":
    unittest.main()
