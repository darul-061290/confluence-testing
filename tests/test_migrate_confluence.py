import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock
from unittest.mock import patch

from scripts.migrate_confluence import (
    Confluence,
    assign_paths,
    build_nav,
    preprocess,
    to_markdown,
)


class ConfluenceMigrationTests(unittest.TestCase):
    def test_anchor_macros_and_heading_fragments_survive_conversion(self):
        storage = """
        <ac:structured-macro ac:name="anchor">
          <ac:parameter ac:name="">mcetoc_123abc</ac:parameter>
        </ac:structured-macro>
        <h2>Screen Resolutions</h2>
        <p><a href="#Screen_Resolutions">Jump to resolutions</a></p>
        <p><a href="#mcetoc_123abc">Jump to anchor</a></p>
        """

        soup, _ = preprocess(storage, "1", {}, {})
        markdown = to_markdown(soup)

        self.assertIn('<span id="mcetoc_123abc"></span>', markdown)
        self.assertIn("[Jump to resolutions](#screen-resolutions)", markdown)
        self.assertIn("[Jump to anchor](#mcetoc_123abc)", markdown)

    def test_long_titles_keep_generated_paths_within_safe_length(self):
        nodes = []
        parent = None
        for page_id in range(8):
            nodes.append({
                "id": str(page_id),
                "title": f"Long page title {page_id} " * 10,
                "parent": parent,
            })
            parent = str(page_id)

        assign_paths(nodes)

        longest_output = max(
            len(f"confluence/{node['path'].replace('.md', '.html')}")
            for node in nodes
        )
        self.assertLessEqual(longest_output, 180)

    def test_service_now_attachment_links_become_absolute(self):
        storage = """
        <p><a href="https://analogdevicesprod.service-now.com/kb_view.do?id=1">Original</a></p>
        <p><a href="sys_attachment.do?sys_id=abc123">Download attachment</a></p>
        <p><a href="/sys_attachment.do?sys_id=def456">Download another attachment</a></p>
        """

        soup, _ = preprocess(storage, "1", {}, {})

        self.assertEqual(
            soup.find("a", string="Download attachment")["href"],
            "https://analogdevicesprod.service-now.com/sys_attachment.do?sys_id=abc123",
        )
        self.assertEqual(
            soup.find("a", string="Download another attachment")["href"],
            "https://analogdevicesprod.service-now.com/sys_attachment.do?sys_id=def456",
        )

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
