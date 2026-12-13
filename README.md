# Where does India's CSR money go? (FY2020-21 to FY2024-25)

## Questions
1. How has total CSR spend changed over five years?
2. Which states and sectors receive the most?
3. How much spend is not tied to a single state?

## Data
Ministry of Corporate Affairs, answer to Lok Sabha Unstarred Question No. 161 (20-07-2026), data updated to 31-03-2026.
[Source PDF](https://sansad.in/getFile/lsapps/loksabhaquestions/annex/188/AU161_1zCBRl.pdf). Unit: Rs crore.

## Key findings
- Total spend rose from Rs 26,211 crore to Rs 40,794 crore (about 56%).
- Maharashtra received Rs 8,631 crore in FY2024-25, 22% of state-attributed spend.
- The top five states took 56% of state-attributed spend; the top ten took 77%.
- Education (34%) and health care (21%) made up over half of all spend.
- Spend not tied to one state fell from 43.7% to 3.9%.

![Total by year](charts/1_total_by_year.png)
![Top states](charts/2_top_states.png)
![Top sectors](charts/3_top_sectors.png)
![Not state specific](charts/4_not_state_specific.png)

## Limitations
- The sharp fall in "PAN India" spend suggests reporting or classification changed (an inference, not confirmed).
  State-level growth over time is therefore not a like-for-like comparison.
- Amounts are nominal (not adjusted for inflation).
- State totals are not adjusted for population or need.
- Figures come from company filings and may be revised.

## Files and tools
- `analysis.py` (Python, pandas, matplotlib)
- `sql/queries.sql` (SQLite)
- `CSR_Spend_Analysis.xlsx` (Excel formulas and dashboard)
- `data/` (source tables as CSV)
