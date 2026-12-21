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

## Automatic sync

The GitHub Actions workflow synchronizes the space daily at 03:00 UTC, on pushes
to `main`, and when manually dispatched. Add these repository secrets under
**Settings → Secrets and variables → Actions**:

- `CONFLUENCE_BASE_URL` — `https://analog.atlassian.net/wiki`
- `CONFLUENCE_EMAIL` — Atlassian account email
- `CONFLUENCE_API_TOKEN` — API token for an account that can access the space

The workflow commits generated changes and publishes the MkDocs site through
GitHub Pages. Configure **Settings → Pages → Source** as **GitHub Actions**.

Site: https://darul-061290.github.io/confluence-testing/
