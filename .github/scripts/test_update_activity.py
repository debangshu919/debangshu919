#!/usr/bin/env python3
"""Unit tests for the recent activity updater."""

import unittest
from unittest.mock import patch

import update_activity


class ActivityLineTest(unittest.TestCase):
    def test_omits_pull_requests_in_user_owned_repositories(self):
        event = {
            "repo": {"name": "debangshu919/gitwatch"},
            "type": "PullRequestEvent",
            "payload": {"action": "merged", "pull_request": {"number": 7}},
        }

        with patch.object(update_activity, "USER", "debangshu919"):
            self.assertIsNone(update_activity.activity_line(event))

    def test_keeps_pull_requests_in_other_repositories(self):
        event = {
            "repo": {"name": "apache/iggy"},
            "type": "PullRequestEvent",
            "payload": {"action": "opened", "pull_request": {"number": 42}},
        }

        with patch.object(update_activity, "USER", "debangshu919"):
            self.assertEqual(
                update_activity.activity_line(event),
                "Opened PR [#42](https://github.com/apache/iggy/pull/42) "
                "in [apache/iggy](https://github.com/apache/iggy)",
            )

    def test_keeps_releases_in_user_owned_repositories(self):
        event = {
            "repo": {"name": "debangshu919/gitwatch"},
            "type": "ReleaseEvent",
            "payload": {
                "action": "published",
                "release": {
                    "tag_name": "v1.0.0",
                    "html_url": "https://github.com/debangshu919/gitwatch/releases/tag/v1.0.0",
                },
            },
        }

        with patch.object(update_activity, "USER", "debangshu919"):
            self.assertEqual(
                update_activity.activity_line(event),
                "Published [v1.0.0]"
                "(https://github.com/debangshu919/gitwatch/releases/tag/v1.0.0) "
                "in [debangshu919/gitwatch](https://github.com/debangshu919/gitwatch)",
            )


if __name__ == "__main__":
    unittest.main()
