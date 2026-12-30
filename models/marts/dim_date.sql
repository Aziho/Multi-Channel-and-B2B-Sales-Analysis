{{ config(materialized='table') }}

WITH calendar AS (
    SELECT DATEADD(
        day,
        ROW_NUMBER() OVER (ORDER BY SEQ4()) - 1,
        TO_DATE('2022-01-01')
    ) AS order_date
    FROM TABLE(GENERATOR(ROWCOUNT => 1461))
)

SELECT
    order_date,
    YEAR(order_date) AS year,
    QUARTER(order_date) AS quarter,
    MONTH(order_date) AS month_number,
    MONTHNAME(order_date) AS month_name,
    DAY(order_date) AS day,
    DAYNAME(order_date) AS day_of_week
FROM calendar