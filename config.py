# config.py — edit this file to change what you're searching for

# --- Search Settings ---
ROLE     = "software engineer"
LOCATION = "bangalore, bengaluru"

# --- Filter: keep jobs whose title contains ANY of these
KEYWORDS_INCLUDE = ["python", "backend", "fullstack", "full stack", "django", "flask", "fastapi"]

# --- Filter: drop jobs whose title contains ANY of these
# KEYWORDS_EXCLUDE = ["senior", "lead", "manager", "intern", "director", "head of", "vp"]
KEYWORDS_EXCLUDE = []

# --- Scraping Settings ---
PAGES_TO_SCRAPE = 5          # how many result pages to scrape per site
DELAY_MIN       = 2.0        # minimum seconds between page requests
DELAY_MAX       = 4.0        # maximum seconds between page requests
REQUEST_TIMEOUT = 15         # seconds before giving up on a request

# --- Output ---
OUTPUT_FILE = "bangalore_jobs.csv"

# --- User-Agent rotation pool ---
# USER_AGENTS = [
#     "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
#     "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
#     "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36",
# ]

USER_AGENTS = [
    # Chrome on Windows (most common — always include)
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36",
    # Chrome on Mac
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_4_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 13_6_6) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36",
    # Firefox on Windows (different engine — good for variety)
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:125.0) Gecko/20100101 Firefox/125.0",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:124.0) Gecko/20100101 Firefox/124.0",
    # Safari on Mac (different engine entirely)
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_4_1) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4.1 Safari/605.1.15",
    # Edge on Windows
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36 Edg/124.0.0.0",
]