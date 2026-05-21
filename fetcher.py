# fetcher.py — handles HTTP requests with retries, delays, and User-Agent rotation

import time
import random
import requests
from bs4 import BeautifulSoup
import config


def get_headers():
    """Return headers with a random User-Agent to reduce blocking."""
    return {
        "User-Agent": random.choice(config.USER_AGENTS),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
        "Accept-Encoding": "gzip, deflate, br",
        "Connection": "keep-alive",
    }


def fetch_page(url, retries=3):
    """
    Fetch a URL and return a BeautifulSoup object.
    Retries up to `retries` times on failure.
    Returns None if all attempts fail.
    """
    for attempt in range(1, retries + 1):
        try:
            print(f"  Fetching (attempt {attempt}): {url}")
            response = requests.get(
                url,
                headers=get_headers(),
                timeout=config.REQUEST_TIMEOUT
            )

            if response.status_code == 200:
                return BeautifulSoup(response.text, "lxml")
            elif response.status_code == 403:
                print(f"  ⚠ 403 Forbidden — site is blocking. Skipping.")
                return None
            elif response.status_code == 429:
                wait = 10 * attempt
                print(f"  ⚠ 429 Rate limited. Waiting {wait}s...")
                time.sleep(wait)
            else:
                print(f"  ⚠ Status {response.status_code}. Retrying...")

        except requests.exceptions.Timeout:
            print(f"  ✗ Timeout on attempt {attempt}")
        except requests.exceptions.ConnectionError as e:
            print(f"  ✗ Connection error: {e}")

        # wait before retrying
        time.sleep(random.uniform(config.DELAY_MIN, config.DELAY_MAX))

    print(f"  ✗ All {retries} attempts failed for: {url}")
    return None


def polite_delay():
    """Sleep a random amount between requests to avoid hammering servers."""
    delay = random.uniform(config.DELAY_MIN, config.DELAY_MAX)
    print(f"  Waiting {delay:.1f}s...")
    time.sleep(delay)
