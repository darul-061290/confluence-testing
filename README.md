# confluence-testing

Confluence pages migrated to a MkDocs Material site, published on GitHub Pages.

## Migrate

The migration reads every accessible page in the `ENGITKB` space using the
Confluence REST API, converts page content and attachments, and generates the
navigation beneath **Confluence Docs**.
Scoped API tokens are also supported through Atlassian's API gateway.

For local migration:

```powershell
pip install -r requirements.txt
$env:CONFLUENCE_BASE_URL = "https://analog.atlassian.net/wiki"
$env:CONFLUENCE_EMAIL = "you@example.com"
$env:CONFLUENCE_API_TOKEN = "<token from id.atlassian.com>"
python scripts/migrate_confluence.py --config migration.yml --clean
mkdocs build --strict
mkdocs serve
```

The `--clean` option only replaces generated files under `docs/confluence/`;
the hand-maintained landing page and other documentation are left untouched.

## Attachments

Pages load Confluence files only from `docs/confluence/assets/`. When the sync
account cannot download an attachment, the sync reuses an identical copy from
another page if one exists; otherwise images show an "Image not available"
placeholder and the file is listed in
`docs/confluence/migration-attachment-report.json`. To supply a missing file,
commit it as `attachments/<page_id>/<filename>` using the names in that report.

To fix a missing file permanently, either give the sync account view access to
the page named in the run log, or attach the file (same filename) to the
migrated page that shows it. The next sync then stores it under `assets/`.

## Automatic sync

The GitHub Actions workflow synchronizes the space every 15 minutes, on pushes
to `main`, and when manually dispatched. To trigger an immediate sync from
Confluence, configure an Atlassian Automation rule for page/attachment changes
to `POST` to
`https://api.github.com/repos/darul-061290/confluence-testing/dispatches` with
the JSON body `{"event_type":"confluence_content_changed"}`. Include
`Accept: application/vnd.github+json`, `X-GitHub-Api-Version: 2022-11-28`, and
an `Authorization: Bearer ...` header. The GitHub credential needs access to
dispatch events for this repository (for a fine-grained token, grant
**Contents: Read and write**). Keep it in an approved Atlassian secret store;
never put it in the URL or repository files. The 15-minute poll remains as a
fallback if an event is missed or the rule is not configured.

Add these repository secrets under **Settings → Secrets and variables → Actions**:

- `CONFLUENCE_BASE_URL` — `https://analog.atlassian.net/wiki`
- `CONFLUENCE_EMAIL` — Atlassian account email
- `CONFLUENCE_API_TOKEN` — API token for an account that can access the space

The workflow commits generated changes and publishes the MkDocs site through
GitHub Pages. It preserves the last successful migration if a new Confluence
sync fails, and it still deploys generated content if a documentation commit is
rejected because `main` advanced concurrently. Before the first deployment, a
repository administrator must enable Pages at **Settings → Pages → Build and
deployment → Source → GitHub Actions**. The workflow token cannot create the
Pages site itself.

For external images that require authentication, upload the image to the same
ENGITKB page as an attachment. Use the original URL filename when available.
For ServiceNow `sys_attachment.do?sys_id=...` images, name the uploaded file
`servicenow-<sys_id>.<extension>` (for example, `servicenow-abc123.png`). The
next sync will use the Confluence attachment as a local site asset instead of
linking to the protected source.

Site: https://darul-061290.github.io/confluence-testing/
