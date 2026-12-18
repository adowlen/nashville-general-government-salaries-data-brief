"""Independent verifier: standard library only, recomputes headline figures from the raw CSV.
Never emits any Name value; aggregates only."""
import csv, json, os, statistics
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")
PKG = os.path.join(HERE, "..")
def pct(vals, q):
    s = sorted(vals); 
    import math
    k = (len(s) - 1) * q; f = math.floor(k); c = math.ceil(k)
    return s[int(k)] if f == c else s[int(f)] * (c - k) + s[int(c)] * (k - f)
def main():
    with open(os.path.join(DATA, "salaries_raw.csv"), newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    stats = json.load(open(os.path.join(PKG, "stats.json")))
    def f(v):
        try: return float(v)
        except (TypeError, ValueError): return None
    usable = [r for r in rows if f(r["Annual"]) is not None and f(r["Annual"]) > 0]
    vals = [f(r["Annual"]) for r in usable]
    checks = []
    def chk(name, got, want):
        checks.append({"check": name, "got": got, "want": want, "pass": got == want})
    chk("rows_total", len(rows), stats["rows_total_service"])
    chk("rows_usable", len(usable), stats["rows_with_usable_annual"])
    chk("total_base_payroll", round(sum(vals), 2), stats["totals"]["total_base_payroll"])
    chk("median_annual", round(statistics.median(vals), 2), stats["totals"]["median_annual"])
    chk("mean_annual", round(statistics.mean(vals), 2), stats["totals"]["mean_annual"])
    chk("p25_annual", round(pct(vals, 0.25), 2), stats["totals"]["p25_annual"])
    chk("p75_annual", round(pct(vals, 0.75), 2), stats["totals"]["p75_annual"])
    chk("min_annual", round(min(vals), 2), stats["totals"]["min_annual"])
    chk("max_annual", round(max(vals), 2), stats["totals"]["max_annual"])
    chk("rows_excluded", len(rows) - len(usable), stats["rows_excluded_from_salary_stats"])
    dept = defaultdict(list)
    for r in usable: dept[r["Department"] or "<null>"].append(f(r["Annual"]))
    top_dept = max(dept.items(), key=lambda kv: sum(kv[1]))
    chk("top_department_by_payroll", top_dept[0], stats["by_department"][0]["department"])
    chk("top_department_payroll", round(sum(top_dept[1]), 2), stats["by_department"][0]["total_base_payroll"])
    chk("top_department_median", round(statistics.median(top_dept[1]), 2), stats["by_department"][0]["median_annual"])
    status = Counter(r["Employment_Status"] or "<null>" for r in usable)
    chk("status_counter", dict(status), {s["employment_status"]: s["rows"] for s in stats["by_employment_status"]})
    titles = Counter(r["Title"] or "<null>" for r in usable)
    chk("top_title_by_count", titles.most_common(1)[0][0], stats["top_titles_by_count"][0]["title"])
    chk("top_title_count", titles.most_common(1)[0][1], stats["top_titles_by_count"][0]["rows"])
    chk("payroll_per_day_derived", round(sum(vals) / 365, 2), stats["human_scale_derived"]["total_base_payroll_per_day_derived"])
    out = {"checks": checks, "pass": all(c["pass"] for c in checks), "passed": sum(c["pass"] for c in checks), "total": len(checks)}
    with open(os.path.join(DATA, "verify_independent_output.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps(out, indent=1))
if __name__ == "__main__":
    main()
