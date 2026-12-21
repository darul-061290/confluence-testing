# confluence-testing

Confluence pages migrated to a MkDocs Material site, published on GitHub Pages.

## Migrate

```powershell
pip install -r requirements.txt
$env:CONFLUENCE_BASE_URL = "https://your-site.atlassian.net/wiki"
$env:CONFLUENCE_EMAIL = "you@example.com"
$env:CONFLUENCE_API_TOKEN = "<token from id.atlassian.com>"
python scripts/migrate_confluence.py --config migration.yml --clean
mkdocs serve
```

Edit `migration.yml` (page IDs / space key) first. Commit the generated `docs/` and `mkdocs.yml`; pushing to `main` publishes the site.

## Publish

Repo Settings → Pages → Source: **GitHub Actions**. Site: https://darul-061290.github.io/confluence-testing/
