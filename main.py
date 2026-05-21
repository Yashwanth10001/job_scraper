#!/usr/bin/env python3
# main.py — run this file to start scraping
#
# Usage:
#   python main.py                  # scrape all sites
#   python main.py --sites naukri   # scrape one site only
#   python main.py --sites naukri linkedin
#
# Edit config.py to change role, location, keywords, and output file.

import argparse
import sys
import pandas as pd

import config
from scrapers import scrape_naukri, scrape_internshala, scrape_linkedin
from filters  import apply_filters, save_results


SITES = {
    "naukri":      scrape_naukri,
    "internshala": scrape_internshala,
    "linkedin":    scrape_linkedin,
}


def main():
    parser = argparse.ArgumentParser(description="Scrape software engineer jobs in Bangalore")
    parser.add_argument(
        "--sites",
        nargs="+",
        choices=SITES.keys(),
        default=list(SITES.keys()),
        help="Which sites to scrape (default: all)"
    )
    args = parser.parse_args()

    print("=" * 55)
    print(f"  Job Scraper")
    print(f"  Role    : {config.ROLE}")
    print(f"  Location: {config.LOCATION}")
    print(f"  Sites   : {', '.join(args.sites)}")
    print(f"  Pages   : {config.PAGES_TO_SCRAPE} per site")
    print("=" * 55)

    all_jobs = []

    for site_name in args.sites:
        scrape_fn = SITES[site_name]
        print(f"\n{'─' * 40}")
        print(f"Scraping {site_name.upper()}...")
        print(f"{'─' * 40}")

        try:
            jobs = scrape_fn()
            all_jobs.extend(jobs)
            print(f"  → {len(jobs)} raw jobs from {site_name}")
        except Exception as e:
            print(f"  ✗ {site_name} failed: {e}")

    if not all_jobs:
        print("\n✗ No jobs collected. Sites may be blocking or network is restricted.")
        sys.exit(1)

    # Filter and deduplicate
    df = apply_filters(all_jobs)

    if df.empty:
        print("\n✗ No jobs matched your filters. Try relaxing KEYWORDS_INCLUDE in config.py")
        sys.exit(0)

    # Show preview
    print("\n── Preview (top 10) ──────────────────────────────")
    preview_cols = ["#", "title", "company", "experience", "source"]
    print(df[preview_cols].head(10).to_string(index=False))
    print()

    # Save
    save_results(df)

    # Summary by site
    print("\n── Results by site ───────────────────────────────")
    print(df.groupby("source")["title"].count().rename("jobs found").to_string())
    print("\nDone! Open", config.OUTPUT_FILE, "to see all results.")


if __name__ == "__main__":
    main()
