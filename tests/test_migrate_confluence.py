import unittest
from unittest.mock import Mock

from scripts.migrate_confluence import Confluence, assign_paths, build_nav


class ConfluenceMigrationTests(unittest.TestCase):
    def test_space_pages_fetches_every_page_across_batches(self):
        batches = [
            [{"id": str(i)} for i in range(100)],
            [{"id": "100"}],
        ]
        cf = Confluence("https://example.atlassian.net/wiki", "user", "token")
        cf.get = Mock(
            side_effect=[
                Mock(json=Mock(return_value={"results": batch}))
                for batch in batches
            ]
        )

        pages = cf.space_pages("ENGITKB")

        self.assertEqual(len(pages), 101)
        starts = [call.kwargs["start"] for call in cf.get.call_args_list]
        self.assertEqual(starts, [0, 100])
        self.assertEqual(cf.get.call_args_list[0].kwargs["spaceKey"], "ENGITKB")

    def test_navigation_keeps_parent_and_child_hierarchy(self):
        nodes = [
            {"id": "1", "title": "Parent", "parent": None},
            {"id": "2", "title": "Child", "parent": "1"},
        ]

        assign_paths(nodes)

        self.assertEqual(
            build_nav(nodes),
            [{
                "Parent": [
                    {"Overview": "parent/index.md"},
                    {"Child": "parent/child.md"},
                ]
            }],
        )


if __name__ == "__main__":
    unittest.main()
