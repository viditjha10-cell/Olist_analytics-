# Databricks notebook source
# MAGIC %sql
# MAGIC CREATE OR REPLACE VIEW workspace.default.v_seller_delivery AS
# MAGIC SELECT
# MAGIC     i.seller_id,
# MAGIC     COUNT(DISTINCT o.order_id) AS delivered_orders,
# MAGIC     COUNT(DISTINCT CASE WHEN o.order_delivered_customer_date > o.order_estimated_delivery_date
# MAGIC                         THEN o.order_id END) AS late_orders
# MAGIC FROM olist_orders_dataset o
# MAGIC JOIN olist_order_items_dataset i ON o.order_id = i.order_id
# MAGIC WHERE o.order_status = 'delivered'
# MAGIC   AND o.order_delivered_customer_date IS NOT NULL
# MAGIC GROUP BY i.seller_id
# MAGIC HAVING COUNT(DISTINCT o.order_id) >= 30;