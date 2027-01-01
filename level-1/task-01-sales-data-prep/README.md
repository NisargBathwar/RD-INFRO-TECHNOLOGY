# Task 1: Retail Sales Data Preparation

**Problem:** turn three months of messy sales files into one clean table.
**Data:** synthetic (seed 42).
**Method:** remove duplicates, parse two date formats, tidy store names, fill missing values, add columns, merge regions.
**Results:** run `task1.py` or the notebook for the answers to the 5 business questions.

Run: `pip install -r requirements.txt`, then `python task1.py`.

## Data dictionary (data/clean/sales_clean.csv)
| Column | Meaning |
|---|---|
| order_id | Unique order number |
| date | Sale date |
| store | Store name |
| product | Product name |
| price | Unit price (currency unspecified) |
| quantity | Units sold |
| quantity_imputed | True if quantity was filled with the median |
| category | Product category |
| revenue | price x quantity |
| month | Month name |
| weekday | Day name |
| region | Store region |
