# Olist E-Commerce Delivery Performance & Customer Satisfaction Analysis

An end-to-end data analytics project evaluating logistics efficiency, delivery delays, and customer review impacts using the Brazilian E-Commerce Public Dataset by Olist. Data ingestion, transformation, and view creation were executed in **Databricks (Unity Catalog)**, feeding an interactive **Power BI** dashboard.

---

##  Project Overview

Late deliveries directly erode customer trust in e-commerce. This project investigates order fulfillment across Olist's marketplace to answer five core business questions:
1. **Late Delivery Rate:** What percentage of delivered orders arrive past their estimated delivery date?
2. **Customer Satisfaction Impact:** How significantly do late deliveries lower customer review scores compared to on-time orders?
3. **Regional Bottlenecks:** Which Brazilian states experience the longest average transit times and highest late delivery rates?
4. **Seller Accountability:** Which high-volume sellers (30+ delivered orders) exhibit the highest late shipment rates?
5. **SLA Accuracy:** How conservative or accurate are Olist's estimated delivery windows?

---

## Tech Stack

* **Data Warehouse & Compute:** Databricks (Serverless Starter Warehouse)
* **Catalog & Governance:** Databricks Unity Catalog (`workspace.default`)
* **Querying & Transformation:** Databricks SQL (`Olist_Dataset.dbquery.ipynb`)
* **Business Intelligence:** Power BI Desktop (`.pbix` connected to Databricks views)

---

##  Data Architecture (`workspace.default`)

The raw Olist relational dataset (9 base tables) was ingested into Databricks Unity Catalog, and 3 analytical SQL views were created to power downstream BI reporting:

### Base Tables
| Table Name | Description |
| :--- | :--- |
| `olist_orders_dataset` | Core order lifecycle timestamps (purchase, approval, carrier handoff, customer delivery, estimated delivery) |
| `olist_order_items_dataset` | Line-item details linking orders to products and sellers |
| `olist_order_payments_dataset` | Payment methods, installments, and transaction values |
| `olist_order_reviews_dataset` | Customer satisfaction scores (1–5) and review timestamps |
| `olist_customers_dataset` | Customer unique IDs, zip codes, cities, and states |
| `olist_sellers_dataset` | Seller locations (city and state) |
| `olist_products_dataset` | Product dimensions, weight, and Portuguese category names |
| `olist_geolocation_dataset` | Brazilian zip code prefix latitude/longitude mappings |
| `product_category_name_translation` | Portuguese-to-English product category lookup table |

### Analytical Views (BI Layer)
| View Name | Purpose |
| :--- | :--- |
| `v_review_by_status` | Compares average customer review scores and order volumes between `On Time` and `Late` deliveries |
| `v_state_delivery` | Aggregates delivered order counts, average delivery duration (days), and late delivery percentages by `customer_state` |
| `v_seller_delivery` | Evaluates seller-level fulfillment reliability and late delivery rates for sellers with $\ge 30$ delivered orders |

---

##  Repository Structure

```text
├── Olist_Dataset.dbquery.ipynb   # Databricks SQL notebook containing KPI queries and view logic
├── Olist_Delivery_Report.pbix    # Power BI dashboard file connected to Databricks views
└── README.md                     # Project documentation
