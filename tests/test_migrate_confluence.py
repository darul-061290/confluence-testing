import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock
from unittest.mock import patch

from scripts.migrate_confluence import Confluence, assign_paths, build_nav


class ConfluenceMigrationTests(unittest.TestCase):
    def test_scoped_token_retries_attachment_download_through_gateway(self):
        cf = Confluence("https://example.atlassian.net/wiki", "user", "token")
        unauthorized = Mock(status_code=401)
        success = Mock(status_code=200)
        success.raw = io.BytesIO(b"attachment data")
        cf.s.get = Mock(side_effect=[unauthorized, success])
        tenant_info = Mock(
            status_code=200,
            json=Mock(return_value={"cloudId": "cloud-id"}),
        )

        with tempfile.TemporaryDirectory() as tmp, patch(
            "scripts.migrate_confluence.requests.get", return_value=tenant_info
        ):
            destination = Path(tmp) / "attachment.bin"
            cf.download(
                "/rest/api/content/1/child/attachment/2/download", destination
            )

            self.assertEqual(destination.read_bytes(), b"attachment data")

        self.assertEqual(
            cf.s.get.call_args_list[1].args[0],
            "https://api.atlassian.com/ex/confluence/cloud-id/"
            "rest/api/content/1/child/attachment/2/download",
        )

    def test_scoped_token_retries_through_atlassian_api_gateway(self):
        cf = Confluence("https://example.atlassian.net/wiki", "user", "token")
        unauthorized = Mock(status_code=401)
        success = Mock(status_code=200)
        cf.s.get = Mock(side_effect=[unauthorized, success])
        tenant_info = Mock(
            status_code=200,
            json=Mock(return_value={"cloudId": "cloud-id"}),
        )

        with patch("scripts.migrate_confluence.requests.get", return_value=tenant_info):
            response = cf.get("/rest/api/content", spaceKey="ENGITKB")

        self.assertIs(response, success)
        self.assertEqual(cf.s.get.call_args_list[0].args[0],
                         "https://example.atlassian.net/wiki/rest/api/content")
        self.assertEqual(cf.s.get.call_args_list[1].args[0],
                         "https://api.atlassian.com/ex/confluence/cloud-id/rest/api/content")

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
