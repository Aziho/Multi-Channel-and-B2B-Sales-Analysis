{{config(materialized='table')}}
select
customer_id,
coalesce(max(nullif(customer_gender,'unknown')),'unknown') as customer_gender,
coalesce(max(nullif(customer_name,'unknown')),'unknown') as customer_name
from {{ref('stg_retail_sales') }}
group by customer_id