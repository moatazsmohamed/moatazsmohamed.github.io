# moatazsmohamed.github.io

My personal site: portfolio, CV and project pages, in Arabic and English. Static HTML, CSS and JavaScript, served by GitHub Pages.

## Layout

| Path | What it is |
| --- | --- |
| `index.html` | The site: intro, about, tech stack, languages, professional summary, projects |
| `11.css` | Main stylesheet |
| `script.js` | Page behaviour |
| `admin.html`, `admin.js` | Private admin screen |
| `sql/` | PostgreSQL tables behind the admin screen: `portfolio-leads.sql` and `portfolio-metrics.sql` |
| `img/` | Images |
| `manifest.json`, `sitemap.xml`, `robots.txt` | Manifest, sitemap and crawler rules |
| `.nojekyll` | Serves the files exactly as they are in the repository |

## Running it locally

No build step and no dependencies. Serve the folder and open it:

```bash
python3 -m http.server 8080
# http://localhost:8080
```

## Deploying

Push to the default branch. GitHub Pages serves the repository root.

## Admin screen

`admin.html` is the private admin screen. Its tables are defined in `sql/`; run those two files against the database the screen points at before using it.

## Publishing checklist

Preview locally before pushing. Verify Arabic/English navigation, narrow-screen layout, project links, sitemap and the certificate pages. Use only disposable accounts and sample data to test administration; client visibility is not an authorization boundary. Do not publish credentials. See [SECURITY.md](SECURITY.md).
