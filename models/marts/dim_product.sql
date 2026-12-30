{{config(materialized='table')}}


select distinct Product_ID, Product_Name, Product_category, Product_SubCategory

from {{ref('stg_retail_sales')}}