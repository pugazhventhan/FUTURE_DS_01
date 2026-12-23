# Task-1: Superstore Sales Analysis Report

## Executive Summary
Analyzed **9,994** order rows (`2014-01-03` to `2017-12-30`) across **5,009** unique orders.
- **Total Sales:** 2,297,200.86
- **Total Profit:** 286,397.02 (12.47% margin)
- **Average Order Value (AOV):** 458.61
- **Discount vs Profit Correlation:** -0.2195

## Key Findings
- **Categories:** Technology leads sales (`836,154.03`) and profit (`145,454.95`). Furniture has high sales (`742,000.80` approx. / `741,999.80`) but weak profit (`18,451.27`).
- **Regions:** West (`725,457.82`, profit `108,418.45`) and East (`678,781.24`, profit `91,522.78`) carry the bulk; Central profit (`39,706.36`) lags relative to sales (`501,239.89`).
- **Loss-making items:** `Cubify CubeX 3D Printer Double Head Print` (`-8,879.97`), `Lexmark MX611dhe Monochrome Laser Printer` (`-4,589.97`), `Cubify CubeX 3D Printer Triple Head Print` (`-3,839.99`).

## Visuals
![Monthly Revenue Trend](outputs/01_monthly_revenue_trend.png)
![Top 10 Products](outputs/02_top_products.png)
![Category Sales vs Profit](outputs/03_category_sales_profit.png)
![Regional Sales Performance](outputs/04_regional_performance.png)

## Recommendations
1. Cap heavy discounting on low-margin / loss-making hardware and review Furniture pricing.
2. Audit Central and South sub-category shipping/discount rules to lift profit conversion.
3. Reinvest marketing budget toward high-margin Technology SKUs and West/East repeat buyers.