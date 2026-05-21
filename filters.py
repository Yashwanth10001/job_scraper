# filters.py — clean, filter, and deduplicate job results

import pandas as pd
import config


def clean(text):
    """Normalize whitespace and lowercase for comparisons."""
    return " ".join(str(text).lower().split())


def apply_filters(jobs: list) -> pd.DataFrame:
    """
    Takes raw list of job dicts, returns a filtered + deduplicated DataFrame.
    Applies keyword include/exclude rules from config.py.
    """
    if not jobs:
        print("No jobs to filter.")
        return pd.DataFrame()

    df = pd.DataFrame(jobs)
    total_raw = len(df)
    print(f"\n--- Filtering {total_raw} raw results ---")

    # 1. Drop rows with no title
    df = df[df["title"].notna() & (df["title"] != "N/A")]
    print(f"  After dropping blank titles: {len(df)}")

    # 2. Apply INCLUDE filter — keep rows matching at least one keyword
    if config.KEYWORDS_INCLUDE:
        pattern = "|".join(config.KEYWORDS_INCLUDE)
        df = df[df["title"].str.contains(pattern, case=False, na=False)]
        print(f"  After include filter ({pattern}): {len(df)}")

    # 3. Apply EXCLUDE filter — drop rows matching any excluded keyword
    if config.KEYWORDS_EXCLUDE:
        pattern = "|".join(config.KEYWORDS_EXCLUDE)
        df = df[~df["title"].str.contains(pattern, case=False, na=False)]
        print(f"  After exclude filter ({pattern}): {len(df)}")

    # 4. Deduplicate by (title + company) — same job posted on multiple sites
    before_dedup = len(df)
    df["_key"] = df["title"].apply(clean) + "|" + df["company"].apply(clean)
    df = df.drop_duplicates(subset="_key").drop(columns="_key")
    print(f"  After dedup: {len(df)} (removed {before_dedup - len(df)} duplicates)")

    # 5. Sort by source then title
    df = df.sort_values(["source", "title"]).reset_index(drop=True)

    # 6. Add a rank column
    df.insert(0, "#", range(1, len(df) + 1))

    print(f"\n✓ Final count: {len(df)} jobs matching your criteria")
    return df


def save_results(df: pd.DataFrame, filename=config.OUTPUT_FILE):
    """Save filtered results to CSV."""
    if df.empty:
        print("Nothing to save.")
        return

    df.to_csv(filename, index=False)
    print(f"✓ Saved to {filename}")
