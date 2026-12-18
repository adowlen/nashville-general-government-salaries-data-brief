# Reviewer notes - Nashville General Government Employees Titles and Base Annual Salaries, 2026-12-18

## Thesis (recorded before the pull, audit, and analysis - story gate 13.1)
The current base-salary roster shows how Nashville prices its general-government workforce in base annual salary alone - the roster count, the total base payroll, and the median base salary, split by department, title, and employment status - and those base figures describe a different quantity from the actual pay recorded in the 2026-12-04 employee earnings brief, which summed regular, overtime, supplemental, longevity, bonus, payout, and other pay actually paid across fiscal years.

## Claims most likely to be challenged
- Base salary is not actual pay: Annual is a base annual salary rate on a current roster snapshot. It excludes overtime, supplemental, longevity, bonus, payout, and other pay, and it is not a sum of amounts paid in any year. Any comparison with the earnings brief must keep the two definitions separate.
- Population mismatch: this roster is general government only (11,622 records as published). The earnings brief covered 304,832 earnings records across fiscal years 2015-2025 for the wider Metro government, including units outside general government. No individual record is joined between the two datasets; the comparison is aggregate-level only, between published figures.
- Snapshot, not a time series: this service is a current roster snapshot with no hire, effective, or fiscal-year field. No trend, growth, or change over time can be computed from it.
- Annual values need sentinel screening before any total: zero, null, negative, or round placeholder values, if present, would move the total base payroll and every median. The pre-flight audit counters them before any figure is printed.
- Employment_Status values must be countered exhaustively before any full-time / part-time claim: statuses are reported exactly as recorded, never collapsed into a binary the source does not record.
- Department and Title strings are reported as recorded: no spelling variant is merged without an audit note, and groups under about 30 records are flagged and not ranked.
- Privacy: Name is a personal-name field. This brief aggregates by department, title, and status only and names no individual; no name appears in the brief, stats, charts, or social copy.

## Methods checks that could not be completed at recording time
- Exposure: no external denominator (city population served, budgeted positions, vacancies, or hours) is published in this service, so per-department shares are shares of this roster only. No rate against an external exposure base is computed.
- Actual-pay reconciliation at the person level is not possible and is not attempted: the two datasets use different populations and definitions, and this package does not join individual records.

## Findings that surprised us
- No zero or negative Annual value is recorded anywhere; the only unusable salary values are 6 nulls, all Part-time regular (5 Election Commissioner records and 1 Parks Seasonal/Part-time/Temporary record).
- 48 records record a base salary under $1,000 (minimum $33.76), all in part-time or seasonal records under two titles - a reader who missed the status field could read them as salaries, so the brief flags them at the point of use.
- The Elected status median ($25,615.00) equals its own 25th percentile while its 75th percentile is $202,894.01: the group is two clusters, and the median describes only the lower one. The brief says so explicitly.
- Full-time regular is 89.10 percent of salary-carrying rows but 95.27 percent of the base payroll (both derived); Police Officer 2 alone is 939 rows, more than the next two largest titles combined by count except Fire Fighter 2 and Police Sergeant together.
- The roster's highest recorded base salary ($345,253.20) sits in Water Services, not in Police, Fire, or the Mayor's Office.
