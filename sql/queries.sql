-- Load (SQLite):  .mode csv
--                 .import data/state_wise_raw.csv states
--                 .import data/sector_wise_raw.csv sectors

-- 1. Top 10 states in FY2024-25
SELECT state, CAST("FY2024-25" AS REAL) AS spend_cr
FROM states
WHERE state NOT IN ('PAN India','Other Centralized Funds','NEC/Not Mentioned')
ORDER BY spend_cr DESC LIMIT 10;

-- 2. Change in spend by state, FY2020-21 to FY2024-25
SELECT state,
       ROUND("FY2024-25" - "FY2020-21", 2) AS change_cr
FROM states
WHERE state NOT IN ('PAN India','Other Centralized Funds','NEC/Not Mentioned')
  AND "FY2020-21" <> ''
ORDER BY change_cr DESC LIMIT 10;

-- 3. Sector share in FY2024-25
SELECT development_sector,
       ROUND(100.0 * "FY2024-25" / (SELECT SUM("FY2024-25") FROM sectors), 1) AS share_pct
FROM sectors
ORDER BY share_pct DESC LIMIT 8;
