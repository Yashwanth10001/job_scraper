# Job Scraper — Step-by-Step Guide

Scrapes software engineer jobs in Bangalore from Naukri, Internshala, and LinkedIn.
Filters by role keywords and saves results to CSV.

---

## Project Structure

```
job_scraper/
├── config.py            ← Edit this — role, location, keywords
├── main.py              ← Run this
├── scrapers.py          ← One scraper per site (requests + BS4)
├── playwright_scraper.py← Browser-based scraper for JS-heavy sites
├── fetcher.py           ← HTTP fetch with retry + delay logic
├── filters.py           ← Keyword filtering + deduplication
└── requirements.txt     ← Dependencies
```

---

## Step 1 — Install dependencies

```bash
pip install -r requirements.txt

# Only needed if you want to use playwright_scraper.py:
playwright install chromium
```

---

## Step 2 — Configure your search

Open `config.py` and edit:

```python
ROLE     = "software engineer"      # what job you want
LOCATION = "bangalore"              # city

KEYWORDS_INCLUDE = ["python", "backend", "fullstack"]   # title must match one
KEYWORDS_EXCLUDE = ["senior", "lead", "manager"]        # title must NOT match any

PAGES_TO_SCRAPE = 3    # pages per site (more = slower but more results)
OUTPUT_FILE = "bangalore_jobs.csv"
```

---

## Step 3 — Run

```bash
# Scrape all sites
python main.py

# Scrape one site only
python main.py --sites naukri

# Scrape two specific sites
python main.py --sites naukri internshala
```

---

## Step 4 — View results

Open `bangalore_jobs.csv` in Excel or any spreadsheet app.

Columns: `#`, `title`, `company`, `location`, `experience`, `link`, `source`

---

## Step 5 (optional) — Browser-based scraping for LinkedIn

If `requests` gets blocked, use Playwright:

```python
from playwright_scraper import scrape_linkedin_playwright
from filters import apply_filters, save_results

jobs = scrape_linkedin_playwright(pages=3)
df   = apply_filters(jobs)
save_results(df, "linkedin_jobs.csv")
```

---

## Troubleshooting

| Problem | Fix |
|---|---|
| 403 Forbidden | Site is blocking — try again later or use playwright_scraper.py |
| 0 jobs found | CSS class names changed — inspect site with DevTools and update scrapers.py |
| Too slow | Reduce `PAGES_TO_SCRAPE` or `DELAY_MIN/MAX` in config.py |
| No keyword matches | Remove or loosen `KEYWORDS_INCLUDE` in config.py |

---

## Notes

- Always check a site's `robots.txt` before scraping (e.g. `naukri.com/robots.txt`)
- Add delays between requests — never hammer a server (already handled by `fetcher.py`)
- CSS class names on job sites change frequently — update `scrapers.py` when they do
