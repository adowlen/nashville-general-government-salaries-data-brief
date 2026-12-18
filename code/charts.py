"""Data charts for the Nashville general government salaries brief. Brand palette: dark charcoal / amber / teal.
All labels and footnotes are drawn inside the axes/figure with constrained layout."""
import json, os, textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.join(HERE, "..")
CH = os.path.join(PKG, "charts")
CHARCOAL = "#23272b"; AMBER = "#e8a33d"; TEAL = "#2a9d8f"; GREY = "#8a8f98"
plt.rcParams.update({"font.size": 10, "axes.edgecolor": GREY, "text.color": CHARCOAL,
                     "axes.labelcolor": CHARCOAL, "xtick.color": CHARCOAL, "ytick.color": CHARCOAL})
FOOT = "Source: Metro Nashville General Government Employees Titles and Base Annual Salaries view, pulled 2026-12-18. Base annual salary as published."
def save(fig, name):
    os.makedirs(CH, exist_ok=True)
    fig.savefig(os.path.join(CH, name), dpi=200, facecolor="white", bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)
def main():
    s = json.load(open(os.path.join(PKG, "stats.json")))
    # Chart 1: base payroll by department (top 10)
    deps = s["by_department"][:10][::-1]
    fig, ax = plt.subplots(figsize=(7.4, 5.0), constrained_layout=True)
    ax.barh([textwrap.fill(d["department"], 30) for d in deps], [d["total_base_payroll"] / 1e6 for d in deps], color=AMBER, height=0.62)
    for i, d in enumerate(deps):
        ax.text(d["total_base_payroll"] / 1e6 + 1.2, i, f"${d['total_base_payroll']/1e6:.1f}M ({d['rows']:,} rows)", va="center", fontsize=9)
    ax.set_xlabel("Total base annual salary, $ millions")
    ax.set_xlim(0, max(d["total_base_payroll"] for d in deps) / 1e6 * 1.30)
    ax.set_title("Base payroll by department, top 10 of %d departments\nRoster snapshot: base annual salary rates as published" % s["departments_count"], loc="left", fontsize=11)
    fig.text(0.01, -0.04, textwrap.fill(FOOT, 105), fontsize=7.5, color=GREY)
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "chart_payroll_by_department.png")
    # Chart 2: salary bands
    bands = s["salary_bands"]
    labels = ["Under\n$25k", "$25k-\n$39,999", "$40k-\n$54,999", "$55k-\n$69,999", "$70k-\n$89,999", "$90k-\n$119,999", "$120k-\n$174,999", "$175k+"]
    vals = [b["rows"] for b in bands]
    fig, ax = plt.subplots(figsize=(7.4, 4.6), constrained_layout=True)
    ax.bar(labels, vals, color=TEAL, width=0.62)
    for i, v in enumerate(vals):
        ax.text(i, v + max(vals) * 0.02, f"{v:,}", ha="center", fontsize=9)
    ax.set_ylabel("Roster rows")
    ax.set_ylim(0, max(vals) * 1.16)
    ax.set_title("Where base salaries sit: roster rows by base annual salary band\nMedian base salary $%s (see brief)" % f"{s['totals']['median_annual']:,.2f}", loc="left", fontsize=11)
    fig.text(0.01, -0.04, textwrap.fill(FOOT, 105), fontsize=7.5, color=GREY)
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "chart_salary_bands.png")
    # Chart 3: median base salary by employment status
    sts = [x for x in s["by_employment_status"] if x["rows"] >= 1][::-1]
    fig, ax = plt.subplots(figsize=(7.4, max(3.2, 0.62 * len(sts) + 1.8)), constrained_layout=True)
    ax.barh([textwrap.fill(x["employment_status"], 34) for x in sts], [x["median_annual"] for x in sts], color=TEAL, height=0.6)
    for i, x in enumerate(sts):
        ax.text(x["median_annual"] + 1800, i, f"${x['median_annual']:,.0f} ({x['rows']:,} rows)", va="center", fontsize=9)
    ax.set_xlabel("Median base annual salary, $")
    ax.set_xlim(0, max(x["median_annual"] for x in sts) * 1.34)
    ax.set_title("Median base salary by employment status, as recorded\nStatuses are the service's own values, not collapsed", loc="left", fontsize=11)
    fig.text(0.01, -0.04, textwrap.fill(FOOT, 105), fontsize=7.5, color=GREY)
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "chart_median_by_status.png")
    print("charts written")
if __name__ == "__main__":
    main()
