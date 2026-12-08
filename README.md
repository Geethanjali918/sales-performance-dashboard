# Sales Performance Dashboard

Practice project using **synthetic sample data** (not real business data).

## Run
    pip install pandas
    python make_data.py
    python clean.py
Open `sales.db` in DB Browser for SQLite and run `queries.sql`.

## Cleaning steps
Removed duplicates, standardised region names and date formats, dropped rows with missing quantity, added a `sales` column.

## Dashboard (Power BI Desktop)
1. Get Data > Text/CSV > `sales_clean.csv`.
2. Add cards: total sales, count of orders.
3. Add a line chart (sales by month), bar charts (sales by region and by product) and a region slicer.
4. Save as `dashboard.pbix`, take a screenshot, and upload both here.
