# Olist E-Commerce Delivery Performance & Customer Satisfaction Analysis

An end-to-end analytics project that measures how late deliveries affect customer review scores on the Olist marketplace. Data was prepared in Databricks SQL and visualized in an interactive Power BI dashboard.

![Dashboard](dashboard.png)

## Business Questions

1. **Late delivery rate:** What share of delivered orders arrive after their estimated delivery date?
2. **Satisfaction impact:** How much do late deliveries lower review scores compared with on-time orders?
3. **Regional bottlenecks:** Which Brazilian states have the longest average transit times and the highest late delivery rates?
4. **Seller accountability:** Which high-volume sellers (30+ delivered orders) have the highest late shipment rates?
5. **SLA accuracy:** How conservative or accurate are Olist's estimated delivery windows?

## Key Findings

- **Late deliveries:** 8.1% of delivered orders arrived after the estimated date.
- **Review impact:** On-time orders averaged 4.3 stars, compared with 2.6 stars for late orders.
- **Regional gap:** AL had the longest average transit time at 24.5 days, and AL had the highest late rate at 24%.
- **Seller performance:** 10 high-volume sellers had late rates above 25%.
- **Delivery estimates:** Olist's estimates were [early / accurate / late] by an average of 19 days.


## Tech Stack

- **Data warehouse and compute:** Databricks (Serverless Starter Warehouse)
- **Catalog and governance:** Databricks Unity Catalog (`workspace.default`)
- **Querying and transformation:** Databricks SQL (`Olist_Dataset.dbquery.ipynb`)
- **Business intelligence:** Power BI Desktop (`Olist_data_viz.pbix`)

## Data Architecture

The raw Olist dataset (9 tables) was loaded into Databricks Unity Catalog. Three analytical views power the dashboard.

**Base tables**

| Table | Description |
|---|---|
| `olist_orders_dataset` | Order lifecycle timestamps: purchase, approval, carrier handoff, delivery, and estimated delivery |
| `olist_order_items_dataset` | Line items linking orders to products and sellers |
| `olist_order_payments_dataset` | Payment methods, installments, and transaction values |
| `olist_order_reviews_dataset` | Customer review scores (1–5) and timestamps |
| `olist_customers_dataset` | Customer IDs, zip codes, cities, and states |
| `olist_sellers_dataset` | Seller locations |
| `olist_products_dataset` | Product dimensions, weight, and category names |
| `olist_geolocation_dataset` | Zip code prefix to latitude and longitude mapping |
| `product_category_name_translation` | Portuguese-to-English category lookup |

**Analytical views**

| View | Purpose |
|---|---|
| `v_review_by_status` | Compares average review scores and order volume for on-time and late deliveries |
| `v_state_delivery` | Delivered order counts, average delivery days, and late percentage by customer state |
| `v_seller_delivery` | Late delivery rates for sellers with 30 or more delivered orders |

## Repository Structure

```
├── Olist_Dataset.dbquery.ipynb   # Databricks SQL notebook: ingestion, KPI queries, and view logic
├── Olist_data_viz.pbix           # Power BI dashboard connected to the Databricks views
├── dashboard.png                 # Dashboard screenshot
├── view_review_by status.py      # Script: review scores by delivery status
├── view_seller_delivery.py       # Script: seller delivery performance
├── view_state_delivery.py        # Script: state-level delivery performance
└── README.md
```

## How to Run

1. **Get the data.** Download the Brazilian E-Commerce Public Dataset by Olist from [Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce).
2. **Load the tables.** In Databricks, upload the nine CSV files to Unity Catalog under `workspace.default`, using the table names listed above.
3. **Create the views.** Open `Olist_Dataset.dbquery.ipynb` and run it on a SQL warehouse. This creates the three analytical views.
4. **Open the dashboard.** Open `Olist_data_viz.pbix` in Power BI Desktop. In Power BI, connect to your Databricks workspace and refresh the data.

## Dataset

Brazilian E-Commerce Public Dataset by Olist, available on [Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce). It contains about 100,000 orders placed between 2016 and 2018.



