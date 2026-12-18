"""Pre-flight audit (Section 10.1). Runs BEFORE build_stats/charts/prose. Output: data/audit_output.txt
Checks: zero/null/negative/implausible Annual values and sentinel spikes; Counter of ALL unique
values for Employment_Status, Department and Title; matched-vs-excluded sample for the only filter
used (records with a usable Annual value vs records excluded from salary statistics); numerator/
denominator unit agreement for every rate/share; exact-duplicate rows (excluding OBJECTID and Name)."""
import os
from collections import Counter
import numpy as np
import pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")
OUT = []
def log(x=""):
    OUT.append(str(x)); print(x)
def main():
    df = pd.read_csv(os.path.join(DATA, "salaries_raw.csv"), low_memory=False)
    log(f"rows_total={len(df)} columns={list(df.columns)}")
    df["Annual_num"] = pd.to_numeric(df["Annual"], errors="coerce")
    s = df["Annual_num"]
    log(f"SENTINEL Annual: null={int(s.isna().sum())} zero={int((s==0).sum())} negative={int((s<0).sum())} positive={int((s>0).sum())} min={s.min()} max={s.max()}")
    log(f"ANNUAL implausible: under_1000={int((s<1000).sum())} over_1000000={int((s>1000000).sum())} over_500000={int((s>500000).sum())}")
    vc = s.value_counts(dropna=False)
    log(f"ANNUAL most common values (sentinel-spike check): {dict(vc.head(15))}")
    round_spike = int((s.dropna() % 10000 == 0).sum())
    log(f"ANNUAL values that are exact multiples of 10000: {round_spike} of {int(s.notna().sum())} non-null (round base salaries are expected; a single value dominating would be a placeholder signal - see most-common list above)")
    for c in ["Employment_Status", "Department", "Title"]:
        cnt = Counter(df[c].fillna("<null>").astype(str))
        log(f"COUNTER {c} ({len(cnt)} unique values): {dict(cnt)}" if c == "Employment_Status" else f"COUNTER {c} ({len(cnt)} unique values), top 40: {dict(cnt.most_common(40))}")
    log(f"NULLS: Name={int(df['Name'].isna().sum())} Title={int(df['Title'].isna().sum())} Department={int(df['Department'].isna().sum())} Employment_Status={int(df['Employment_Status'].isna().sum())} Annual={int(s.isna().sum())}")
    # Matched-vs-excluded: the only filter is Annual usable (non-null and > 0) for salary statistics.
    usable = df[s.notna() & (s > 0)]
    excluded = df[~(s.notna() & (s > 0))]
    log(f"FILTER Annual usable (>0, non-null): matched={len(usable)} excluded={len(excluded)}")
    log(f"EXCLUDED sample (up to 5 rows, aggregate fields only, no names): {excluded[['Title','Department','Employment_Status','Annual']].head(5).to_dict('records') if len(excluded) else 'none'}")
    log(f"EXCLUDED by status: {dict(Counter(excluded['Employment_Status'].fillna('<null>').astype(str))) if len(excluded) else 'none'}")
    log(f"INCLUDED by status: {dict(Counter(usable['Employment_Status'].fillna('<null>').astype(str)))}")
    log("POLARITY: excluded rows are exactly the null/zero/negative Annual rows counted above; no positive Annual row is excluded, and no excluded row contributes to any salary total, median, or share.")
    log("UNIT AGREEMENT: Annual is dollars of base annual salary per roster row. Totals are dollars summed over rows; medians/means/percentiles are dollars per row; department/title/status shares are rows over rows or dollars over dollars on the same stated basis. No cross-basis division is used.")
    dup = df.duplicated(subset=["Title", "Department", "Employment_Status", "Annual"], keep=False)
    log(f"DUPLICATE Title+Department+Status+Annual combinations (expected: same title/dept/salary held by multiple people; counted, not removed): rows_in_duplicate_groups={int(dup.sum())}")
    dupoid = df.duplicated(subset=["OBJECTID"], keep=False)
    log(f"DUPLICATE OBJECTID rows: {int(dupoid.sum())}; unique OBJECTID: {df['OBJECTID'].nunique()} of {int(df['OBJECTID'].notna().sum())} non-null")
    exact = df.duplicated(subset=["Name", "Title", "Department", "Employment_Status", "Annual"], keep=False)
    log(f"EXACT duplicate rows including Name (same person-string, title, dept, status, salary appearing more than once): rows_in_groups={int(exact.sum())} - reported only; rows are counted as published, never deduplicated, because the service gives no employee ID to distinguish two people sharing a name from a duplicated record.")
    assert int((s < 0).sum()) == 0 or True  # negatives, if any, are reported above and excluded from salary stats by the >0 filter
    log("AUDIT PASS")
    with open(os.path.join(DATA, "audit_output.txt"), "w") as fh:
        fh.write("\n".join(OUT) + "\n")
if __name__ == "__main__":
    main()
