# Databricks notebook source
# MAGIC %sql
# MAGIC CREATE OR REPLACE VIEW workspace.default.v_state_delivery AS
# MAGIC SELECT
# MAGIC     c.customer_state,
# MAGIC     COUNT(*) AS delivered_orders,
# MAGIC     SUM(CASE WHEN o.order_delivered_customer_date > o.order_estimated_delivery_date
# MAGIC              THEN 1 ELSE 0 END) AS late_orders,
# MAGIC     ROUND(AVG(datediff(o.order_delivered_customer_date, o.order_purchase_timestamp)), 1) AS avg_delivery_days
# MAGIC FROM olist_orders_dataset o
# MAGIC JOIN olist_customers_dataset c ON o.customer_id = c.customer_id
# MAGIC WHERE o.order_status = 'delivered'
# MAGIC   AND o.order_delivered_customer_date IS NOT NULL
# MAGIC GROUP BY c.customer_state;