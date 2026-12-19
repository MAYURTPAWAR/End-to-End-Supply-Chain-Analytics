# End-to-End Supply Chain Analytics

A reproducible analytics project that turns order-level supply-chain data into practical views of sales, fulfilment, inventory pressure, and delivery performance. It includes a sample-data generator, Python analysis, and SQL queries so the workflow can be explored without downloading a proprietary dataset.

## Business questions
- How do revenue and order volume change over time?
- Which products and regions contribute most to sales?
- What is the order fulfilment and late-delivery rate?
- Which products may need replenishment based on stock and demand?

## Tools
Python (pandas, NumPy, Matplotlib), SQL, CSV. The outputs can also be connected to Power BI or Tableau.

## Quick start
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/generate_data.py
python src/analyze.py
```
On Windows, activate with `.venv\\Scripts\\activate`.

Generated sample data is saved in `data/supply_chain_orders.csv`; summary tables and charts are saved in `outputs/`. The sample is synthetic and is intended to demonstrate the workflow, not represent a real company.

## SQL
Import `data/supply_chain_orders.csv` into a table named `supply_chain_orders`, then run `sql/queries.sql`. Minor syntax adjustments may be needed for your database.

## Suggested dashboard pages
1. Executive overview: revenue, orders, average order value, late-delivery rate.
2. Product performance: revenue and units by product/category.
3. Geography: revenue and late-delivery rate by region.
4. Operations: inventory on hand, units sold, and replenishment flags.

## Repository structure
- `src/generate_data.py` — creates a reproducible sample dataset.
- `src/analyze.py` — produces KPI summaries and charts.
- `sql/queries.sql` — business analysis queries.
- `data/` and `outputs/` — generated locally; not committed.

## Next steps
Replace the synthetic dataset with an authorized business dataset, validate the data definitions, and build a Power BI/Tableau dashboard using the generated summary tables.
