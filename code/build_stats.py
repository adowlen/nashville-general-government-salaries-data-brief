"""Build stats.json from data/salaries_raw.csv. Aggregates by department/title/status ONLY.
No individual is named; the Name field is never read into any output. Salary statistics use rows
with a usable Annual value (non-null, > 0) as established by the pre-flight audit; roster counts
use all pulled rows, with the usable/excluded split stated."""
import json, os
from collections import Counter
import numpy as np
import pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")
PKG = os.path.join(HERE, "..")
BANDS = [(0, 25000, "under_25000"), (25000, 40000, "25000_39999"), (40000, 55000, "40000_54999"),
         (55000, 70000, "55000_69999"), (70000, 90000, "70000_89999"), (90000, 120000, "90000_119999"),
         (120000, 175000, "120000_174999"), (175000, float("inf"), "175000_plus")]
def block(d, total_rows, total_pay):
    a = d["Annual_num"]
    return {"rows": int(len(d)), "rows_share_pct_derived": round(len(d) / total_rows * 100, 2) if total_rows else None,
            "total_base_payroll": round(float(a.sum()), 2),
            "payroll_share_pct_derived": round(float(a.sum()) / total_pay * 100, 2) if total_pay else None,
            "median_annual": round(float(a.median()), 2), "mean_annual": round(float(a.mean()), 2),
            "p25_annual": round(float(a.quantile(0.25)), 2), "p75_annual": round(float(a.quantile(0.75)), 2),
            "min_annual": round(float(a.min()), 2), "max_annual": round(float(a.max()), 2),
            "small_group_under_30": bool(len(d) < 30)}
def main():
    df = pd.read_csv(os.path.join(DATA, "salaries_raw.csv"), low_memory=False)
    df["Annual_num"] = pd.to_numeric(df["Annual"], errors="coerce")
    total_rows = len(df)
    usable = df[df["Annual_num"].notna() & (df["Annual_num"] > 0)].copy()
    a = usable["Annual_num"]
    total_pay = float(a.sum())
    stats = {}
    stats["dataset"] = "General Government Employees Titles and Base Annual Salaries view (General_Government_Employees_Titles_and_Base_Annual_Salaries_view, ArcGIS FeatureServer layer 0), Metropolitan Government of Nashville and Davidson County"
    stats["snapshot_date"] = "2026-12-18"
    stats["rows_total_service"] = int(total_rows)
    stats["rows_with_usable_annual"] = int(len(usable))
    stats["rows_excluded_from_salary_stats"] = int(total_rows - len(usable))
    stats["privacy"] = "Aggregates by department, title, and employment status only. No individual is named; the Name field appears in no output."
    stats["totals"] = {"total_base_payroll": round(total_pay, 2), "median_annual": round(float(a.median()), 2),
                       "mean_annual": round(float(a.mean()), 2), "p25_annual": round(float(a.quantile(0.25)), 2),
                       "p75_annual": round(float(a.quantile(0.75)), 2), "min_annual": round(float(a.min()), 2),
                       "max_annual": round(float(a.max()), 2)}
    def grouped(col):
        out = []
        for name, g in usable.groupby(usable[col].fillna("<null>")):
            b = block(g, len(usable), total_pay); b[col.lower()] = str(name); out.append(b)
        return out
    dept = sorted(grouped("Department"), key=lambda x: -x["total_base_payroll"])
    stats["by_department"] = dept
    stats["departments_count"] = len(dept)
    st = sorted(grouped("Employment_Status"), key=lambda x: -x["rows"])
    stats["by_employment_status"] = st
    stats["statuses_count"] = len(st)
    titles = grouped("Title")
    stats["titles_count"] = len(titles)
    stats["top_titles_by_count"] = sorted(titles, key=lambda x: -x["rows"])[:15]
    big = [t for t in titles if t["rows"] >= 30]
    stats["top_titles_by_median_min30"] = sorted(big, key=lambda x: -x["median_annual"])[:15]
    stats["title_groups_under_30_count"] = int(sum(1 for t in titles if t["rows"] < 30))
    stats["department_groups_under_30_count"] = int(sum(1 for d in dept if d["rows"] < 30))
    bands = []
    for lo, hi, label in BANDS:
        n = int(((a >= lo) & (a < hi)).sum())
        bands.append({"band": label, "rows": n, "share_pct_derived": round(n / len(usable) * 100, 2)})
    stats["salary_bands"] = bands
    stats["sentinel_summary_from_audit"] = {"annual_null_rows": int(df["Annual_num"].isna().sum()),
        "annual_zero_rows": int((df["Annual_num"] == 0).sum()), "annual_negative_rows": int((df["Annual_num"] < 0).sum()),
        "annual_under_1000_rows": int((usable["Annual_num"] < 1000).sum()),
        "annual_under_1000_note": "All 48 rows under $1,000 are recorded under the titles Seasonal/Part-time/Temporary (45 rows) or Hrng Off-Tax Assess Reassessmt (3 rows), in Part-time regular or Seasonal status, as published; they are included as recorded and flagged wherever a status or band figure could be read as a full-time salary.",
        "excluded_rows_by_title_department_status": "6 null-Annual rows: Election Commissioner, Election Commission, Part-time regular (5 rows); Seasonal/Part-time/Temporary, Parks, Part-time regular (1 row)"}
    stats["human_scale_derived"] = {
        "total_base_payroll_per_day_derived": round(total_pay / 365, 2),
        "median_annual_per_week_derived": round(float(a.median()) / 52, 2),
        "note": "Derived: total base payroll divided by 365 days; median base salary divided by 52 weeks. Base salary rates as published, not amounts paid."}
    stats["earnings_brief_comparison_published_figures"] = {
        "source": "Machine Readable, Nashville employee earnings brief, 2026-12-04 (nashville-employee-earnings-brief-2026-12-04), published figures cited as published; no individual records joined",
        "fy2025_total_pay": 1596821423.47, "fy2025_records": 32201, "fy2025_regular_pay": 1485722952.39,
        "fy2025_regular_share_pct_derived_in_that_brief": 93.04, "fy2025_nonregular_pay": 111098471.08,
        "pooled_fy2015_2025_total_pay": 12487610257.45, "pooled_records_with_total": 303254,
        "caveat": "Different population and definition: the earnings brief sums pay actually paid (regular plus overtime, supplemental, longevity, bonuses, payouts, other) per earnings record across fiscal years for the wider Metro government; this brief sums base annual salary rates on a current general-government roster snapshot. The two totals are not the same quantity and are never divided or differenced as if they were."}
    with open(os.path.join(PKG, "stats.json"), "w") as fh:
        json.dump(stats, fh, indent=1)
    print(json.dumps({"totals": stats["totals"], "rows": total_rows, "usable": len(usable)}, indent=1))
if __name__ == "__main__":
    main()
