"""Regression tests for the requested URL review count."""

import unittest

from source_archive.check_batch import completed_reviews


class BatchTests(unittest.TestCase):
    def test_only_newly_reviewed_destinations_count(self):
        def reviewed(url, **extra):
            return dict(url=url, status="processed", scope="Compared with catalog. No change.",
                        scanDate="2026-12-13", **extra)

        baseline = [
            {"url": "pending", "status": "retry", "scope": "Awaiting review"},
            {"url": "retry", "status": "error"},
            reviewed("previous"),
            reviewed("unchanged") | {"status": "retry"},
        ]
        current = [
            reviewed("pending"), reviewed("retry"), reviewed("new"),
            reviewed("previous"), reviewed("unchanged"), reviewed("other-batch"),
            reviewed("alias", redirectUrl="new"), reviewed("alias2", finalUrl="new"),
            reviewed("partial") | {"status": "retry"},
            reviewed("failed") | {"status": "error"},
            reviewed("undated") | {"scanDate": None},
            reviewed("no-outcome") | {"scope": " "},
        ]
        listed = [r["url"] for r in current if r["url"] != "other-batch"] + ["new", "missing"]
        self.assertEqual(completed_reviews(baseline, current, listed), {"pending", "retry", "new"})


if __name__ == "__main__":
    unittest.main()
