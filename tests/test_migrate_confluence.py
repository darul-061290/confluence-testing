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
    localize_attachments,
    summarize_unavailable,
    order_like_confluence,
    nav_ranks,
    fix_cross_references,
    safe_attachment_filename,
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
        <h2>Don't yet have a /nobackup area at a site?</h2>
        <p><a href="#Don-t_yet_have_a_nobackup_area_at_a_site">Jump to area</a></p>
        <h2>What happens if my Quota expires before I'm done with it?</h2>
        <p><a href="#What_happens_if_my_Quota_expires_before_I-m_done_with_it">Jump to quota</a></p>
        """

        soup, _ = preprocess(storage, "1", {}, {})
        markdown = to_markdown(soup)

        self.assertIn('<span id="mcetoc_123abc"></span>', markdown)
        self.assertIn("[Jump to resolutions](#screen-resolutions)", markdown)
        self.assertIn("[Jump to anchor](#mcetoc_123abc)", markdown)
        self.assertIn(
            "[Jump to area](#dont-yet-have-a-nobackup-area-at-a-site)",
            markdown,
        )
        self.assertIn(
            "[Jump to quota](#what-happens-if-my-quota-expires-before-im-done-with-it)",
            markdown,
        )

    def test_named_html_anchors_survive_conversion(self):
        storage = """
        <a name="propdata"></a>
        <p><a href="#propdata">Proprietary data</a></p>
        """

        soup, _ = preprocess(storage, "1", {}, {})

        self.assertIn('<span id="propdata"></span>', to_markdown(soup))

    def test_toc_fragments_are_attached_to_headings_and_tables(self):
        storage = """
        <p><a href="#mcetoc_missing">Missing section</a></p>
        <p><a href="#mcetoc_purpose">Purpose</a></p>
        <p><a href="#mcetoc_related">Related KBs</a></p>
        <h2>Purpose</h2>
        <table>
          <tr><th>Related KBs</th><th>Version History</th></tr>
          <tr><td>None</td><td>Updated</td></tr>
        </table>
        """

        soup, _ = preprocess(storage, "1", {}, {})
        markdown = to_markdown(soup)

        self.assertIn("[Purpose](#purpose)", markdown)
        self.assertIn('<span id="mcetoc_missing"></span>', markdown)
        related_anchor = markdown.index('<span id="mcetoc_related"></span>')
        related_table = markdown.index("<table")
        self.assertLess(related_anchor, related_table)
        self.assertIn("<th>Related KBs</th>", markdown)

    def test_table_links_resolve_to_table_header_anchors(self):
        storage = """
        <p><a href="#related-kbs">Related KBs</a></p>
        <table>
          <tr><th>Related KBs</th><th>Version History</th></tr>
          <tr><td>None</td><td>Updated</td></tr>
        </table>
        """

        soup, _ = preprocess(storage, "1", {}, {})
        markdown = to_markdown(soup)

        self.assertIn("[Related KBs](#related-kbs)", markdown)
        self.assertIn('<span id="related-kbs"></span>', markdown)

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

    def test_service_now_attachment_images_become_absolute(self):
        storage = """
        <p><a href="https://analogdevicesprod.service-now.com/kb_view.do?id=1">Original</a></p>
        <ac:image>
          <ri:url ri:value="/sys_attachment.do?sys_id=abc123" />
        </ac:image>
        """

        soup, _ = preprocess(storage, "1", {}, {})

        self.assertEqual(
            soup.find("img")["src"],
            "https://analogdevicesprod.service-now.com/sys_attachment.do?sys_id=abc123",
        )

    def test_external_image_urls_use_matching_page_attachments(self):
        storage = """
        <p><a href="https://analog.atlassian.net/wiki/download/attachments/1/capture.png">Image</a></p>
        <ac:image>
          <ri:url ri:value="https://analog.atlassian.net/wiki/download/attachments/1/capture.png" />
        </ac:image>
        """

        soup, files = preprocess(
            storage,
            "1",
            {"capture.png": "/rest/api/content/1/child/attachment/2/download"},
            {},
        )

        self.assertEqual(soup.find("img")["src"], "../assets/1/capture.png")
        self.assertEqual(soup.find("a", string="Image")["href"], "../assets/1/capture.png")
        self.assertIn("capture.png", files)

    def test_plain_html_images_use_matching_page_attachments(self):
        storage = """
        <img src="/wiki/download/attachments/2/diagram.png" alt="Diagram" />
        """

        refs = {}
        soup, files = preprocess(
            storage,
            "1",
            {"diagram.png": "/rest/api/content/1/child/attachment/2/download"},
            {},
            attachment_refs=refs,
        )

        self.assertEqual(soup.find("img")["src"], "../assets/2/diagram.png")
        self.assertEqual(files, {})
        self.assertIn(("", "2", "diagram.png"), refs)

    def test_resized_attachment_urls_use_the_original_filename(self):
        storage = """
        <img src="https://analog-ee.atlassian.net/wiki/download/attachments/2/resize/diagram.png" />
        """

        refs = {}
        soup, _ = preprocess(
            storage,
            "1",
            {},
            {},
            attachment_refs=refs,
        )

        self.assertEqual(soup.find("img")["src"], "../assets/2/diagram.png")
        self.assertIn(
            (
                "https://analog-ee.atlassian.net/wiki",
                "2",
                "diagram.png",
            ),
            refs,
        )

    def test_confluence_page_urls_use_page_ids(self):
        storage = """
        <p><a href="/wiki/pages/viewpage.action?pageId=2">Page by ID</a></p>
        <p><a href="/wiki/spaces/ENGITKB/pages/3/Related+Page">Page by path</a></p>
        """

        soup, _ = preprocess(
            storage,
            "1",
            {},
            {},
            {"2": "../engineering/page-2.md", "3": "../engineering/page-3.md"},
        )

        links = {link.get_text(): link["href"] for link in soup.find_all("a")}
        self.assertEqual(links["Page by ID"], "../engineering/page-2.md")
        self.assertEqual(links["Page by path"], "../engineering/page-3.md")

    def test_original_source_link_targets_the_github_page(self):
        storage = """
        <p><strong>Original:</strong>
          <a href="https://analog-ee.atlassian.net/spaces/EEKMS/pages/1/Source">Source</a>
        </p>
        <p><a href="https://analog-ee.atlassian.net/spaces/EEKMS/pages/2/Related">Related</a></p>
        """

        soup, _ = preprocess(
            storage,
            "1",
            {},
            {},
            {"1": "current-page.md", "2": "related-page.md"},
        )

        links = {link.get_text(): link["href"] for link in soup.find_all("a")}
        self.assertEqual(
            links["Source"],
            "./",
        )
        self.assertEqual(links["Related"], "related-page.md")

    def test_confluence_url_as_link_text_targets_the_local_page(self):
        source_url = (
            "https://analog-ee.atlassian.net/wiki/spaces/EEKMS/"
            "pages/2/Secure+Development+Cloud+VPN"
        )
        storage = (
            f'<p><a href="{source_url}">{source_url}</a></p>'
        )

        soup, _ = preprocess(
            storage,
            "1",
            {},
            {},
            page_ids={"2": "../vpn/secure-development.md"},
        )

        self.assertEqual(soup.find("a")["href"], "../vpn/secure-development.md")

    def test_ac_link_page_id_is_preserved(self):
        storage = """
        <ac:link>
          <ri:page ri:content-id="2" ri:content-title="Fallback title" />
          <ac:plain-text-link-body>Related page</ac:plain-text-link-body>
        </ac:link>
        """

        soup, _ = preprocess(
            storage,
            "1",
            {},
            {"Fallback title": "../wrong-title.md"},
            {"2": "../page-2.md"},
        )

        self.assertEqual(soup.find("a")["href"], "../page-2.md")

    def test_unresolved_ac_page_link_becomes_plain_text(self):
        storage = """
        <ac:link>
          <ri:page ri:content-id="999" ri:content-title="External Topic" />
          <ac:plain-text-link-body>External Topic</ac:plain-text-link-body>
        </ac:link>
        """

        soup, _ = preprocess(storage, "1", {}, {})

        self.assertIsNone(soup.find("a"))
        self.assertIn("External Topic", soup.get_text())

    def test_legacy_display_title_urls_resolve_locally(self):
        storage = """
        <p><a href="https://analog.atlassian.net/wiki/display/ENGITKB/How+To+Deploy">How To Deploy</a></p>
        """

        soup, _ = preprocess(
            storage,
            "1",
            {},
            {"How To Deploy": "../how-to-deploy.md"},
        )

        self.assertEqual(soup.find("a")["href"], "../how-to-deploy.md")

    def test_cross_page_attachment_urls_resolve_to_target_asset(self):
        storage = """
        <p><a href="https://analog.atlassian.net/wiki/download/attachments/2/diagram.png">Diagram</a></p>
        """

        refs = {}
        soup, files = preprocess(
            storage,
            "1",
            {},
            {},
            attachment_refs=refs,
        )

        self.assertEqual(soup.find("a")["href"], "../assets/2/diagram.png")
        self.assertEqual(files, {})
        self.assertIn(
            (
                "https://analog.atlassian.net/wiki",
                "2",
                "diagram.png",
            ),
            refs,
        )

    def test_unresolved_confluence_page_links_become_plain_text(self):
        storage = """
        <p><a href="https://analog.atlassian.net/wiki/spaces/OTHER/pages/999/External+Topic">External Topic</a></p>
        """

        soup, _ = preprocess(storage, "1", {}, {})

        self.assertIsNone(soup.find("a"))
        self.assertIn("External Topic", soup.get_text())

    def test_unresolved_modern_confluence_page_links_become_plain_text(self):
        storage = """
        <p><a href="https://analog-ee.atlassian.net/spaces/OTHER/pages/999/External+Topic">External Topic</a></p>
        """

        soup, _ = preprocess(storage, "1", {}, {})

        self.assertIsNone(soup.find("a"))
        self.assertIn("External Topic", soup.get_text())

    def test_external_hyperlinks_are_not_rewritten_by_matching_page_title(self):
        storage = """
        <p><a href="https://example.com/how-to-deploy">External guide</a></p>
        """

        soup, _ = preprocess(
            storage,
            "1",
            {},
            {"How To Deploy": "../how-to-deploy.md"},
        )

        self.assertEqual(
            soup.find("a")["href"],
            "https://example.com/how-to-deploy",
        )

    def test_legacy_attachment_paths_are_downloaded_from_original_page_site(self):
        storage = """
        <p><strong>Original:</strong>
          <a href="https://analog-ee.atlassian.net/spaces/EEKMS/pages/99/Guide">Guide</a>
        </p>
        <p><em>[attachment not copied: screen.png]</em>
          <a href="../../../assets/99/screen.png">open the file</a>
        </p>
        """
        references = {}

        soup, _ = preprocess(
            storage,
            "99",
            {},
            {},
            attachment_refs=references,
            confluence_base="https://analog.atlassian.net/wiki",
        )

        self.assertIn(
            (
                "https://analog-ee.atlassian.net/wiki",
                "99",
                "screen.png",
            ),
            references,
        )
        self.assertIn(
            "![screen.png](../assets/99/screen.png)",
            to_markdown(soup),
        )

    def test_non_image_attachment_placeholder_remains_a_download_link(self):
        markdown = to_markdown(
            preprocess(
                '<p><em>[attachment not copied: manual.pdf]</em> '
                '<a href="../../../assets/99/manual.pdf">open the file</a></p>',
                "99",
                {},
                {},
            )[0]
        )

        self.assertIn("[manual.pdf](../assets/99/manual.pdf)", markdown)
        self.assertNotIn("![manual.pdf]", markdown)

    def test_unlisted_ri_attachment_uses_original_page_site(self):
        storage = """
        <p><strong>Original:</strong>
          <a href="https://analog-ee.atlassian.net/spaces/EEKMS/pages/99/Guide">Guide</a>
        </p>
        <ac:image><ri:attachment ri:filename="diagram.png" /></ac:image>
        """
        references = {}

        soup, _ = preprocess(
            storage,
            "99",
            {},
            {},
            attachment_refs=references,
            confluence_base="https://analog.atlassian.net/wiki",
        )

        self.assertEqual(
            soup.find("img")["src"],
            "../assets/99/diagram.png",
        )
        self.assertIn(
            (
                "https://analog-ee.atlassian.net/wiki",
                "99",
                "diagram.png",
            ),
            references,
        )

    def test_external_space_attachments_are_queued_for_download(self):
        storage = """
        <img src="https://analog-ee.atlassian.net/wiki/download/attachments/109849119/etx%20screen.png?token=abc" />
        """
        references = {}

        soup, _ = preprocess(
            storage,
            "1",
            {},
            {},
            attachment_refs=references,
            confluence_base="https://analog.atlassian.net/wiki",
        )

        self.assertEqual(
            soup.find("img")["src"],
            "../assets/109849119/etx%20screen.png",
        )
        self.assertEqual(
            references[
                (
                    "https://analog-ee.atlassian.net/wiki",
                    "109849119",
                    "etx screen.png",
                )
            ],
            "https://analog-ee.atlassian.net/wiki/download/attachments/"
            "109849119/etx%20screen.png?token=abc",
        )

    def test_legacy_confluence_host_attachments_are_queued_locally(self):
        storage = """
        <img src="https://confluence.analog.com/download/attachments/99/diagram.png" />
        """
        references = {}

        soup, _ = preprocess(
            storage,
            "1",
            {},
            {},
            attachment_refs=references,
        )

        self.assertEqual(soup.find("img")["src"], "../assets/99/diagram.png")
        self.assertIn(
            (
                "https://confluence.analog.com",
                "99",
                "diagram.png",
            ),
            references,
        )

    def test_inaccessible_legacy_attachment_host_uses_original_cloud_page(self):
        storage = """
        <p><strong>Original:</strong>
          <a href="https://analog-ee.atlassian.net/spaces/EEKMS/pages/99/Guide">Guide</a>
        </p>
        <img src="https://confluence.analog.com/download/attachments/99/diagram.png" />
        """
        references = {}

        soup, _ = preprocess(
            storage,
            "99",
            {},
            {},
            attachment_refs=references,
            confluence_base="https://analog.atlassian.net/wiki",
        )

        self.assertIn(
            (
                "https://analog-ee.atlassian.net/wiki",
                "99",
                "diagram.png",
            ),
            references,
        )
        self.assertEqual(
            references[
                (
                    "https://analog-ee.atlassian.net/wiki",
                    "99",
                    "diagram.png",
                )
            ],
            "https://analog-ee.atlassian.net/wiki/download/attachments/99/diagram.png",
        )

    def test_attachment_links_preserve_url_tenant_and_fallback_to_original(self):
        storage = """
        <p><strong>Original:</strong>
          <a href="https://analog-ee.atlassian.net/spaces/EEKMS/pages/99/Guide">Guide</a>
        </p>
        <img src="https://analog.atlassian.net/wiki/download/attachments/222134496/cicpi-cheat-sheet_0.pdf?version=1&api=v2" />
        """
        references = {}
        fallbacks = {}

        soup, _ = preprocess(
            storage,
            "99",
            {},
            {},
            attachment_refs=references,
            confluence_base="https://analog.atlassian.net/wiki",
            attachment_fallbacks=fallbacks,
        )

        self.assertIn(
            (
                "https://analog.atlassian.net/wiki",
                "222134496",
                "cicpi-cheat-sheet_0.pdf",
            ),
            references,
        )
        self.assertEqual(
            references[
                (
                    "https://analog.atlassian.net/wiki",
                    "222134496",
                    "cicpi-cheat-sheet_0.pdf",
                )
            ],
            "https://analog.atlassian.net/wiki/download/attachments/"
            "222134496/cicpi-cheat-sheet_0.pdf?version=1&api=v2",
        )
        self.assertEqual(
            fallbacks[
                (
                    "https://analog.atlassian.net/wiki",
                    "222134496",
                    "cicpi-cheat-sheet_0.pdf",
                )
            ],
            "https://analog-ee.atlassian.net/wiki/download/attachments/"
            "222134496/cicpi-cheat-sheet_0.pdf?version=1&api=v2",
        )

    def test_legacy_confluence_page_links_become_plain_text(self):
        storage = """
        <p><a href="https://confluence.analog.com/display/OTHER/Old+Topic">Old Topic</a></p>
        """

        soup, _ = preprocess(storage, "1", {}, {})

        self.assertIsNone(soup.find("a"))
        self.assertIn("Old Topic", soup.get_text())

    def test_attachment_filenames_are_portable(self):
        filename = safe_attachment_filename("screenshot?token=secret.png")

        self.assertNotRegex(filename, r'[<>:"/\\|?*\x00-\x1f]')
        self.assertTrue(filename.endswith(".png"))
        self.assertLessEqual(len(filename.encode("utf-8")), 180)

        long_suffix = safe_attachment_filename(
            f"image_token={'a' * 160}.{'b' * 160}"
        )
        self.assertLessEqual(len(long_suffix.encode("utf-8")), 180)

        unicode_name = safe_attachment_filename(f"{'📷' * 70}.png")
        self.assertLessEqual(len(unicode_name.encode("utf-8")), 180)
        self.assertTrue(unicode_name.endswith(".png"))

    def test_attachment_references_are_served_from_assets(self):
        url = "https://analog.atlassian.net/wiki/download/attachments"
        name = "image-2025-10-24_15-48-52.png"
        with tempfile.TemporaryDirectory() as temp:
            docs = Path(temp) / "docs"
            overrides = Path(temp) / "attachments"
            assets = docs / "confluence" / "assets"
            for path in (assets / "1" / name, overrides / "3" / "manual.png"):
                path.parent.mkdir(parents=True)
                path.write_bytes(b"png")
            page = docs / "confluence" / "page.md"
            page.write_text(
                f"![a]({url}/2/{name})\n![b]({url}/3/manual.png)\n"
                f"![c]({url}/4/gone.png)\n[d]({url}/4/gone.pdf)\n"
                f'<img src="{url}/2/{name}"/>\n',
                encoding="utf-8",
            )

            missing = localize_attachments(docs, overrides)
            first = page.read_text(encoding="utf-8")
            localize_attachments(docs, overrides)

            self.assertEqual(missing, ["4/gone.pdf", "4/gone.png"])
            self.assertEqual(
                first,
                f"![a](assets/2/{name})\n![b](assets/3/manual.png)\n"
                f"![c]({url}/4/gone.png)\n[d]({url}/4/gone.pdf)\n"
                f'<img src="../assets/2/{name}"/>\n',
            )
            self.assertEqual(page.read_text(encoding="utf-8"), first)
            self.assertTrue((assets / "2" / name).is_file())

    def test_cross_references_resolve_in_the_built_site(self):
        with tempfile.TemporaryDirectory() as temp:
            docs = Path(temp) / "docs"
            root = docs / "confluence"
            root.mkdir(parents=True)
            (root / "other.md").write_text("# Other\n", encoding="utf-8")
            page = root / "page.md"
            page.write_text(
                "[a](#portal-analog-com) [b](#l1-5) [c](#nowhere)\n\n"
                "## Portal (analog.com)\n\n**L1.5: Support**\n\n"
                '<p><a href="other.md">other</a></p>\n',
                encoding="utf-8",
            )

            unresolved = fix_cross_references(docs)
            text = page.read_text(encoding="utf-8")

            self.assertEqual(unresolved, ["confluence/page.md#nowhere"])
            self.assertIn("[a](#portal-analogcom)", text)
            self.assertIn('<span id="l1-5"></span>\n\n**L1.5', text)
            self.assertIn('href="../other/"', text)

    def test_missing_local_fragments_get_targets(self):
        markdown = to_markdown(
            preprocess(
                '<p><a href="#legacy-section">Jump</a></p><p>Content</p>',
                "1",
                {},
                {},
            )[0]
        )

        self.assertIn('<span id="legacy-section"></span>', markdown)
        self.assertIn("[Jump](#legacy-section)", markdown)

    def test_service_now_images_match_uploaded_attachment_by_sys_id(self):
        storage = """
        <p><a href="https://analogdevicesprod.service-now.com/kb_view.do?id=1">Original</a></p>
        <ac:image>
          <ri:url ri:value="/sys_attachment.do?sys_id=abc123" />
        </ac:image>
        """

        soup, files = preprocess(
            storage,
            "1",
            {"servicenow-abc123.png": "/rest/api/content/1/child/attachment/2/download"},
            {},
        )

        self.assertEqual(soup.find("img")["src"], "../assets/1/servicenow-abc123.png")
        self.assertIn("servicenow-abc123.png", files)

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
            "wiki/rest/api/content/1/child/attachment/2/download",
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
                         "https://api.atlassian.com/ex/confluence/cloud-id/wiki/rest/api/content")

    def test_external_wiki_download_uses_tenant_gateway_path(self):
        cf = Confluence("https://example.atlassian.net/wiki", "user", "token")
        unauthorized = Mock(status_code=401)
        success = Mock(status_code=200)
        cf.s.get = Mock(side_effect=[unauthorized, success])
        tenant_info = Mock(
            status_code=200,
            json=Mock(return_value={"cloudId": "external-cloud-id"}),
        )

        with patch("scripts.migrate_confluence.requests.get", return_value=tenant_info):
            response = cf._request(
                "https://analog-ee.atlassian.net/wiki/download/attachments/2/diagram.png?token=abc",
                stream=True,
            )

        self.assertIs(response, success)
        self.assertEqual(
            cf.s.get.call_args_list[1].args[0],
            "https://api.atlassian.com/ex/confluence/external-cloud-id/"
            "wiki/download/attachments/2/diagram.png?token=abc",
        )

    def test_attachment_404_retries_through_tenant_gateway(self):
        cf = Confluence("https://analog.atlassian.net/wiki", "user", "token")
        not_found = Mock(status_code=404)
        success = Mock(status_code=200)
        cf.s.get = Mock(side_effect=[not_found, success])
        tenant_info = Mock(
            status_code=200,
            json=Mock(return_value={"cloudId": "analog-cloud-id"}),
        )

        with patch("scripts.migrate_confluence.requests.get", return_value=tenant_info):
            response = cf._request(
                "https://analog.atlassian.net/wiki/download/attachments/222/diagram.png",
                stream=True,
            )

        self.assertIs(response, success)
        self.assertEqual(
            cf.s.get.call_args_list[1].args[0],
            "https://api.atlassian.com/ex/confluence/analog-cloud-id/"
            "wiki/download/attachments/222/diagram.png",
        )

    def test_attachment_403_retries_through_tenant_gateway(self):
        cf = Confluence("https://analog.atlassian.net/wiki", "user", "token")
        forbidden = Mock(status_code=403)
        success = Mock(status_code=200)
        cf.s.get = Mock(side_effect=[forbidden, success])
        tenant_info = Mock(
            status_code=200,
            json=Mock(return_value={"cloudId": "analog-cloud-id"}),
        )

        with patch("scripts.migrate_confluence.requests.get", return_value=tenant_info):
            response = cf._request(
                "https://analog.atlassian.net/wiki/download/attachments/222/diagram.png",
                stream=True,
            )

        self.assertIs(response, success)
        self.assertEqual(
            cf.s.get.call_args_list[1].args[0],
            "https://api.atlassian.com/ex/confluence/analog-cloud-id/"
            "wiki/download/attachments/222/diagram.png",
        )

    def test_attachment_api_fallback_uses_attachment_id(self):
        cf = Confluence("https://analog.atlassian.net/wiki", "user", "token")
        response = Mock(
            status_code=200,
            json=Mock(
                return_value={
                    "results": [{"id": "987", "title": "diagram.png"}],
                }
            ),
        )
        cf.s.get = Mock(return_value=response)

        url = cf.attachment_api_download_url(
            "222", "diagram.png", "https://analog.atlassian.net/wiki"
        )

        self.assertEqual(
            url,
            "https://analog.atlassian.net/wiki/rest/api/content/222/"
            "child/attachment/987/download",
        )

    def test_attachment_api_fallback_caches_page_attachment_listing(self):
        cf = Confluence("https://analog.atlassian.net/wiki", "user", "token")
        response = Mock(
            status_code=200,
            json=Mock(
                return_value={
                    "results": [
                        {"id": "987", "title": "diagram.png"},
                        {"id": "988", "title": "chart.png"},
                    ],
                }
            ),
        )
        cf.s.get = Mock(return_value=response)

        first = cf.attachment_api_download_url("222", "diagram.png")
        second = cf.attachment_api_download_url("222", "chart.png")

        self.assertIn("/child/attachment/987/download", first)
        self.assertIn("/child/attachment/988/download", second)
        self.assertEqual(cf.s.get.call_count, 1)

    def test_space_pages_follows_search_cursor_across_batches(self):
        batches = [
            {
                "results": [{"id": "1"}],
                "_links": {"next": "/rest/api/content/search?cql=x&cursor=abc"},
            },
            {"results": [{"id": "2"}], "_links": {}},
        ]
        cf = Confluence("https://example.atlassian.net/wiki", "user", "token")
        requests_made = []

        def get(path, **params):
            requests_made.append((path, dict(params)))
            return Mock(json=Mock(return_value=batches[len(requests_made) - 1]))

        cf.get = get

        pages = cf.space_pages("ENGITKB")

        self.assertEqual([page["id"] for page in pages], ["1", "2"])
        self.assertEqual(requests_made[0][0], "/rest/api/content/search")
        self.assertEqual(requests_made[0][1]["cql"], 'space="ENGITKB" and type=page')
        self.assertNotIn("cursor", requests_made[0][1])
        self.assertEqual(requests_made[1][1]["cursor"], "abc")

    def test_attachments_without_download_links_use_the_attachment_id(self):
        cf = Confluence("https://example.atlassian.net/wiki", "user", "token")
        cf.search = Mock(
            return_value=[
                {"id": "att1", "title": "a.png", "_links": {"download": "/d/a.png"}},
                {"id": "att2", "title": "b.png", "_links": {}},
            ]
        )

        self.assertEqual(
            cf.attachments("9"),
            {
                "a.png": "/d/a.png",
                "b.png": "/rest/api/content/9/child/attachment/att2/download",
            },
        )

    def test_view_time_elements_match_confluence(self):
        storage = (
            '<ac:structured-macro ac:name="toc"></ac:structured-macro>'
            '<p>See <ac:link ac:anchor="Set-Up"><ac:plain-text-link-body>'
            "<![CDATA[the setup]]></ac:plain-text-link-body></ac:link>"
            ' on <time datetime="2026-01-02" />.</p>'
            "<ac:task-list><ac:task><ac:task-status>complete</ac:task-status>"
            "<ac:task-body>Done</ac:task-body></ac:task></ac:task-list>"
            "<p><ac:placeholder>hidden hint</ac:placeholder></p>"
            '<ac:structured-macro ac:name="children"></ac:structured-macro>'
            '<p><ac:image ac:width="300"><ri:attachment ri:filename="a.png" />'
            "</ac:image></p><h2>Set Up</h2>"
        )

        soup, _ = preprocess(
            storage, "1", {"a.png": "/d/a.png"}, {}, child_links=[("Kid", "kid.md")]
        )
        markdown = to_markdown(soup)

        self.assertIn("[the setup](#set-up)", markdown)
        self.assertIn("- [Set Up](#set-up)", markdown)
        self.assertIn("2026-01-02", markdown)
        self.assertIn("\u2611 Done", markdown)
        self.assertIn("[Kid](kid.md)", markdown)
        self.assertIn('{ width="300" }', markdown)
        self.assertNotIn("hidden hint", markdown)

    def test_kept_addresses_and_self_links_are_reported_and_resolved(self):
        url = "https://analog.atlassian.net/wiki/download/thumbnails/5/t.png"
        with tempfile.TemporaryDirectory() as temp:
            docs = Path(temp) / "docs"
            (docs / "confluence").mkdir(parents=True)
            page = docs / "confluence" / "page.md"
            page.write_text(
                f'<img src="{url}"/>\n\n## My Part\n\n<a href="page.md#MyPart">x</a>\n',
                encoding="utf-8",
            )
            sources = {}

            missing = localize_attachments(docs, Path(temp) / "none", sources)
            fix_cross_references(docs)

            self.assertEqual(missing, ["5/t.png"])
            self.assertEqual(sources, {"5/t.png": url})
            self.assertIn('href="#my-part"', page.read_text(encoding="utf-8"))

    def test_menu_order_falls_back_to_the_previous_menu(self):
        cf = Confluence("https://example.atlassian.net/wiki", "user", "token")
        cf.child_order = Mock(return_value=[])
        nodes = [
            {"id": "1", "title": "Hub", "parent": None},
            {"id": "2", "title": "B", "parent": "1"},
            {"id": "3", "title": "A", "parent": "1"},
        ]
        previous = nav_ranks([{"Hub": [{"A": "a.md"}, {"B": "b.md"}]}])

        ordered = order_like_confluence(cf, nodes, previous)

        self.assertEqual([n["title"] for n in ordered], ["Hub", "A", "B"])

    def test_copy_on_the_page_replaces_a_restricted_attachment(self):
        storage = (
            '<img src="https://analog.atlassian.net/wiki/download/attachments/9/a.png"/>'
            '<ac:image><ri:attachment ri:filename="b.png">'
            '<ri:page ri:content-id="9"/></ri:attachment></ac:image>'
        )
        refs = {}

        soup, _ = preprocess(
            storage, "1", {"a.png": "/d/a", "b.png": "/d/b"}, {}, attachment_refs=refs
        )

        self.assertEqual(
            [img["src"] for img in soup.find_all("img")],
            ["../assets/1/a.png", "../assets/1/b.png"],
        )
        self.assertEqual(refs, {})

    def test_anchor_aliases_repair_links_and_summary_groups_pages(self):
        with tempfile.TemporaryDirectory() as temp:
            docs = Path(temp)
            (docs / "confluence").mkdir()
            page = docs / "confluence" / "p.md"
            page.write_text("[x](#gone)\n\n## Escalation\n", encoding="utf-8")

            self.assertEqual(fix_cross_references(docs, {"gone": "escalation"}), [])
            self.assertIn("[x](#escalation)", page.read_text(encoding="utf-8"))
        failure = {
            "page_id": "9",
            "status": "404",
            "source_url": "https://a.atlassian.net/wiki/download/attachments/9/a.png",
        }
        self.assertEqual(
            summarize_unavailable([failure, failure]),
            [
                "WARNING: 2 file(s) unavailable (HTTP 404): "
                "https://a.atlassian.net/wiki/pages/viewpageattachments.action?pageId=9"
            ],
        )

    def test_children_follow_confluence_page_order(self):
        cf = Confluence("https://example.atlassian.net/wiki", "user", "token")
        cf.search = Mock(
            return_value=[
                {"id": "3", "extensions": {"position": "none"}},
                {"id": "2", "extensions": {"position": 20}},
                {"id": "1", "extensions": {"position": 10}},
            ]
        )

        self.assertEqual([page["id"] for page in cf.children("9")], ["1", "2", "3"])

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
