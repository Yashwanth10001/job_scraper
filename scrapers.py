# scrapers.py — one scraper function per job site
# Each function returns a list of dicts: {title, company, location, experience, link, source}

import config
from fetcher import fetch_page, polite_delay


# ─────────────────────────────────────────────
# NAUKRI.COM
# ─────────────────────────────────────────────
def scrape_naukri(role=config.ROLE, location=config.LOCATION, pages=config.PAGES_TO_SCRAPE):
    """
    Scrapes Naukri.com for job listings.
    URL pattern: /software-engineer-jobs-in-bangalore-{page}
    """
    jobs = []
    role_slug     = role.replace(" ", "-")
    location_slug = location.replace(" ", "-")

    for page in range(1, pages + 1):
        if page == 1:
            url = f"https://www.naukri.com/{role_slug}-jobs-in-{location_slug}"
        else:
            url = f"https://www.naukri.com/{role_slug}-jobs-in-{location_slug}-{page}"

        print(f"\n[Naukri] Page {page}/{pages}")
        soup = fetch_page(url)
        if soup is None:
            continue

        # Naukri wraps each job in a <article class="jobTuple ...">
        cards = soup.find_all("article", class_=lambda c: c and "jobTuple" in c)
        print(f"  Found {len(cards)} cards")

        for card in cards:
            try:
                title_tag   = card.find("a", class_="title")
                company_tag = card.find("a", class_="subTitle")
                loc_tag     = card.find("li", class_="location")
                exp_tag     = card.find("li", class_="experience")

                jobs.append({
                    "title":      title_tag.text.strip()   if title_tag   else "N/A",
                    "company":    company_tag.text.strip() if company_tag else "N/A",
                    "location":   loc_tag.text.strip()     if loc_tag     else location,
                    "experience": exp_tag.text.strip()     if exp_tag     else "N/A",
                    "link":       title_tag["href"]        if title_tag   else "N/A",
                    "source":     "Naukri",
                })
            except Exception as e:
                print(f"  ⚠ Error parsing card: {e}")

        polite_delay()

    print(f"[Naukri] Total scraped: {len(jobs)}")
    return jobs


# ─────────────────────────────────────────────
# INTERNSHALA
# ─────────────────────────────────────────────
def scrape_internshala(role=config.ROLE, location=config.LOCATION, pages=config.PAGES_TO_SCRAPE):
    """
    Scrapes Internshala for job listings (good for fresher/junior roles).
    URL pattern: /jobs/software-engineer-jobs-in-bangalore/page-{n}
    """
    jobs = []
    role_slug     = role.replace(" ", "-")
    location_slug = location.replace(" ", "-")

    for page in range(1, pages + 1):
        if page == 1:
            url = f"https://internshala.com/jobs/{role_slug}-jobs-in-{location_slug}"
        else:
            url = f"https://internshala.com/jobs/{role_slug}-jobs-in-{location_slug}/page-{page}"

        print(f"\n[Internshala] Page {page}/{pages}")
        soup = fetch_page(url)
        if soup is None:
            continue

        # Internshala uses <div class="internship_meta"> or <div class="job-internship-card">
        cards = soup.find_all("div", class_=lambda c: c and "job" in c and "card" in c)
        if not cards:
            # fallback: try older class names
            cards = soup.find_all("div", class_="individual_internship")
        print(f"  Found {len(cards)} cards")

        for card in cards:
            try:
                title_tag   = card.find("h3", class_="job-internship-name") or card.find("h3")
                company_tag = card.find("p",  class_="company-name")        or card.find("p")
                loc_tag     = card.find("div", class_="location_link")
                link_tag    = card.find("a",  class_="view_detail_button")  or card.find("a")

                jobs.append({
                    "title":      title_tag.text.strip()   if title_tag   else "N/A",
                    "company":    company_tag.text.strip() if company_tag else "N/A",
                    "location":   loc_tag.text.strip()     if loc_tag     else location,
                    "experience": "Fresher/0-2 yrs",
                    "link":       "https://internshala.com" + link_tag["href"] if link_tag and link_tag.get("href") else "N/A",
                    "source":     "Internshala",
                })
            except Exception as e:
                print(f"  ⚠ Error parsing card: {e}")

        polite_delay()

    print(f"[Internshala] Total scraped: {len(jobs)}")
    return jobs


# ─────────────────────────────────────────────
# LINKEDIN (unauthenticated — public listings only)
# ─────────────────────────────────────────────
def scrape_linkedin(role=config.ROLE, location=config.LOCATION, pages=config.PAGES_TO_SCRAPE):
    """
    Scrapes LinkedIn public job search (no login required).
    Uses the /jobs/search endpoint with 25 results per page (start=0, 25, 50...).
    Note: LinkedIn heavily rate-limits scrapers; only a few pages work reliably.
    """
    jobs = []
    role_encoded     = role.replace(" ", "%20")
    location_encoded = f"{location}%2C%20Karnataka%2C%20India"

    for page in range(pages):
        start = page * 25
        url   = (
            f"https://www.linkedin.com/jobs/search/"
            f"?keywords={role_encoded}&location={location_encoded}&start={start}"
        )

        print(f"\n[LinkedIn] Page {page + 1}/{pages} (start={start})")
        soup = fetch_page(url)
        if soup is None:
            continue

        cards = soup.find_all("div", class_="job-search-card")
        print(f"  Found {len(cards)} cards")

        for card in cards:
            try:
                title_tag   = card.find("h3", class_="base-search-card__title")
                company_tag = card.find("h4", class_="base-search-card__subtitle")
                loc_tag     = card.find("span", class_="job-search-card__location")
                link_tag    = card.find("a", class_="base-card__full-link")

                jobs.append({
                    "title":      title_tag.text.strip()   if title_tag   else "N/A",
                    "company":    company_tag.text.strip() if company_tag else "N/A",
                    "location":   loc_tag.text.strip()     if loc_tag     else location,
                    "experience": "N/A",
                    "link":       link_tag["href"]         if link_tag    else "N/A",
                    "source":     "LinkedIn",
                })
            except Exception as e:
                print(f"  ⚠ Error parsing card: {e}")

        polite_delay()

    print(f"[LinkedIn] Total scraped: {len(jobs)}")
    return jobs
