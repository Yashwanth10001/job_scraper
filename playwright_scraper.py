# playwright_scraper.py — use this for JS-rendered sites (LinkedIn, Glassdoor)
# Requires: pip install playwright && playwright install chromium
#
# Usage: from playwright_scraper import scrape_linkedin_playwright

import config
from playwright.sync_api import sync_playwright


def scrape_linkedin_playwright(
    role=config.ROLE,
    location=config.LOCATION,
    pages=config.PAGES_TO_SCRAPE
):
    """
    Scrapes LinkedIn using a real headless browser.
    More reliable than requests for JS-rendered pages.
    Does NOT require login — uses public search results only.
    """
    jobs = []
    role_encoded     = role.replace(" ", "%20")
    location_encoded = f"{location}, Karnataka, India"

    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent=config.USER_AGENTS[0],
            locale="en-US",
        )
        page = context.new_page()

        for p in range(pages):
            start = p * 25
            url   = (
                f"https://www.linkedin.com/jobs/search/"
                f"?keywords={role_encoded}"
                f"&location={location_encoded.replace(' ', '%20')}"
                f"&start={start}"
            )

            print(f"[Playwright/LinkedIn] Page {p+1}/{pages}")
            page.goto(url, wait_until="domcontentloaded", timeout=20000)

            # scroll to trigger lazy loading
            for _ in range(3):
                page.keyboard.press("End")
                page.wait_for_timeout(1500)

            # wait for cards to appear
            try:
                page.wait_for_selector(".job-search-card", timeout=10000)
            except Exception:
                print("  ⚠ No job cards found on this page")
                continue

            cards = page.query_selector_all(".job-search-card")
            print(f"  Found {len(cards)} cards")

            for card in cards:
                try:
                    title   = card.query_selector("h3.base-search-card__title")
                    company = card.query_selector("h4.base-search-card__subtitle")
                    loc     = card.query_selector("span.job-search-card__location")
                    link    = card.query_selector("a.base-card__full-link")

                    jobs.append({
                        "title":      title.inner_text().strip()   if title   else "N/A",
                        "company":    company.inner_text().strip() if company else "N/A",
                        "location":   loc.inner_text().strip()     if loc     else location,
                        "experience": "N/A",
                        "link":       link.get_attribute("href")   if link    else "N/A",
                        "source":     "LinkedIn (browser)",
                    })
                except Exception as e:
                    print(f"  ⚠ Card parse error: {e}")

            page.wait_for_timeout(3000)  # polite delay

        browser.close()

    print(f"[Playwright/LinkedIn] Total: {len(jobs)}")
    return jobs


# ── Quick test ─────────────────────────────────────────────────────
if __name__ == "__main__":
    from filters import apply_filters, save_results
    jobs = scrape_linkedin_playwright(pages=2)
    df   = apply_filters(jobs)
    save_results(df, "linkedin_jobs.csv")
