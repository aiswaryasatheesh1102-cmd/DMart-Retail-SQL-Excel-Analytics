# DMart-inspired retail business intelligence

Independent synthetic case study; not affiliated with DMart or based on actual company records.

## Results
- 216,174 sales lines; 15 simulated stores, 150 SKUs, April 2024–March 2026.
- Revenue INR 1,621,808,857; modeled operating profit INR 23,493,087; margin 1.45%.
- Lowest-margin store: Surat (-6.13%).
- A 10% discount cap yields INR 17,135,361 incremental profit assuming fixed units and costs.

## Recommendations
Pilot discount changes in the lowest-margin store; monitor units, gross profit and customer response. Prioritize inventory replenishment using unmet demand and shrink reports. Negotiate procurement for low-margin categories.

## Reproduce
Run data/generate.py with Python 3 (standard library only), or open sql/dmart.sqlite in DB Browser for SQLite and execute sql/analysis.sql one statement at a time. Compare report CSVs. Excel contains SQL-derived summaries, charts and a formula-driven scenario.

## Excel dashboard
Open excel/DMart_Analysis.xlsx, Dashboard tab. Four native Excel charts show SQL-derived monthly revenue, store profit, category margin and unmet demand. KPI formulas reference summary sheets. Change the scenario realisation input in B40. No Power BI or HTML is required. Summary sheets are snapshots of SQL results, not live database connections or PivotTables.

## Limitations
Sales lines are simulated bulk sales observations, not unique customer baskets. No customer-level or supplier-level data is included. Prices and expenses are assumptions, not company disclosures. Operating profit excludes tax, interest and depreciation. Inventory unmet demand is simulated, not observed.

## 90-day plan
Days 1–30: validate store cost and discount drivers. Days 31–60: pilot pricing and replenishment changes. Days 61–90: compare against control stores and scale only if profit improves without unacceptable volume losses.
