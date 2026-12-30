{{config(materialized='table')}}

select DISTINCT
    store_id,
    store_name,
    country,
    city,
(case 
when region='north east' then 'northeast'
when region='nrw' then 'north rhine-westphalia'
else region
end) as region
from {{ref('stg_retail_sales')}}