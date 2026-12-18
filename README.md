# Nashville General Government Base Salaries - $920.74 Million on the Current Roster, Median $73,827.57 (Machine Readable brief, 2026-12-18)

Analysis of Metro Nashville's General Government Employees Titles and Base Annual Salaries view (11,622 records pulled 2026-12-18): the 11,616 records with a recorded base annual salary sum to $920,737,952.54 in base payroll, with a median base salary of $73,827.57. Police (2,243 rows, $205,021,244.25) and Fire (1,594 rows, $144,223,422.03) hold 37.93 percent of the base payroll (derived). Full-time regular records are 10,350 of 11,616 rows with a median of $78,064.00; the brief also sets these base-salary rates, with their population and definition caveats, alongside the actual-pay figures published in the December 4, 2026 employee earnings brief. Aggregation is by department, title, and status only; no individual is named.

## Contents
- brief-draft.md - the brief
- stats.json - every figure in the brief
- sources.md - per-figure source audit
- verification.md - pre-flight audit record, methods checklist, verification ledger, story gate
- reviewer-notes.md - thesis (recorded before the analysis) and challenge list
- charts/ - three data charts (matplotlib)
- hero.png - generated illustration with the headline composited over a dark scrim; generated via code/hero_composite.py from hero-headline.txt (art and compositing completed by the parent run)
- code/ - pull_data.py, audit.py, build_stats.py, charts.py, verify_independent.py, hero_composite.py
- data/ - salaries_raw.csv and salaries_raw.csv.gz (11,622 rows, as published by the city, including the Name field as published), audit_output.txt, pull_log.json, verify_independent_output.json

## Dependencies (matches code imports, sync gate section 10.3)
- pull_data.py: requests (plus standard library csv, gzip, json, os, shutil, time)
- audit.py: pandas, numpy (plus standard library os, collections)
- build_stats.py: pandas, numpy (plus standard library json, os, collections)
- charts.py: matplotlib (plus standard library json, os, textwrap)
- verify_independent.py: standard library only (csv, json, os, statistics, collections, math)
- hero_composite.py: Pillow (plus standard library glob, os)

## Reproduce
python3 code/pull_data.py && python3 code/audit.py && python3 code/build_stats.py && python3 code/verify_independent.py && python3 code/charts.py

## License
Brief text and derived data products: CC BY 4.0 (see LICENSE). Underlying records are Metro Nashville government open data.

## Reuse and citation
Please cite: Machine Readable, "Nashville general government base salaries: $920.74 million on the current roster, median $73,827.57" (2026-12-18)

Part of Machine Readable: https://adowlen.github.io/machine-readable/
