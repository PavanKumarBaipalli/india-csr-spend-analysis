"""India CSR spend analysis, FY2020-21 to FY2024-25. Run: python analysis.py"""
import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

YEARS = ["FY2020-21", "FY2021-22", "FY2022-23", "FY2023-24", "FY2024-25"]
FIRST, LAST = YEARS[0], YEARS[-1]
NOT_A_STATE = ["NEC/Not Mentioned", "PAN India", "Other Centralized Funds"]

# 1. Load
states_all = pd.read_csv("data/state_wise_raw.csv")
sectors = pd.read_csv("data/sector_wise_raw.csv").fillna(0)

# 2. Keep only real states/UTs for rankings
states = states_all[~states_all.state.isin(NOT_A_STATE)].copy()

# 3. Yearly totals (includes every row)
totals = states_all[YEARS].sum()
print("Total CSR spend (Rs crore):\n", totals.round(2))

# 4. Top 10 states and their share of state-attributed spend
states["share_pct"] = states[LAST] / states[LAST].sum() * 100
top10 = states.nlargest(10, LAST)
print("\nTop 10 states:\n", top10[["state", LAST, "share_pct"]].round(2).to_string(index=False))
print("Top 5 share %:", round(states.nlargest(5, LAST).share_pct.sum(), 1))
print("Top 10 share %:", round(top10.share_pct.sum(), 1))

# 5. Top sectors
sectors["share_pct"] = sectors[LAST] / sectors[LAST].sum() * 100
top_sec = sectors.nlargest(8, LAST)
print("\nTop sectors:\n", top_sec[["development_sector", LAST, "share_pct"]].round(2).to_string(index=False))

# 6. Share of spend not tied to a single state
pan = states_all[states_all.state.isin(NOT_A_STATE)][YEARS].sum() / totals * 100
print("\nNot tied to one state, %:\n", pan.round(1))

# 7. Charts
def save(name, title):
    plt.title(title); plt.tight_layout(); plt.savefig(f"charts/{name}.png", dpi=150); plt.close()

plt.figure(figsize=(8, 4.5)); plt.bar(YEARS, totals); plt.ylabel("Rs crore")
save("1_total_by_year", "CSR spend by year")
plt.figure(figsize=(8, 5)); plt.barh(top10.state[::-1], top10[LAST][::-1]); plt.xlabel("Rs crore")
save("2_top_states", f"Top 10 states/UTs, {LAST}")
plt.figure(figsize=(9, 5)); plt.barh(top_sec.development_sector[::-1], top_sec[LAST][::-1]); plt.xlabel("Rs crore")
save("3_top_sectors", f"Top 8 sectors, {LAST}")
plt.figure(figsize=(8, 4.5)); plt.plot(YEARS, pan, marker="o"); plt.ylabel("% of total"); plt.ylim(0)
save("4_not_state_specific", "Spend not tied to one state")
