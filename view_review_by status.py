# Databricks notebook source
# MAGIC %sql
# MAGIC CREATE OR REPLACE VIEW workspace.default.v_review_by_status AS
# MAGIC SELECT
# MAGIC     CASE WHEN o.order_delivered_customer_date > o.order_estimated_delivery_date
# MAGIC          THEN 'Late' ELSE 'On Time' END AS delivery_status,
# MAGIC     r.review_score
# MAGIC FROM olist_orders_dataset o
# MAGIC JOIN olist_order_reviews_dataset r ON o.order_id = r.order_id
# MAGIC WHERE o.order_status = 'delivered'
# MAGIC   AND o.order_delivered_customer_date IS NOT NULL;