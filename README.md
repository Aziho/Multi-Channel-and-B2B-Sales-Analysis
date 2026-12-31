Welcome to your new dbt project!

### Using the starter project

Try running the following commands:
- dbt run
- dbt test


### Resources:
- Learn more about dbt [in the docs](https://docs.getdbt.com/docs/introduction)
- Check out [Discourse](https://discourse.getdbt.com/) for commonly asked questions and answers
- Join the [dbt community](https://getdbt.com/community) to learn from other analytics engineers
- Find [dbt events](https://events.getdbt.com) near you
- Check out [the blog](https://blog.getdbt.com/) for the latest news on dbt's development and best practices
## Project Overview

In this project, I analyzed retail sales data from multiple stores that used different sales channels to sell a variety of products to both individual and business customers. The dataset covers the period from 2022 to 2025.
I started by cleaning and validating the data using Python and Pandas. I then loaded the cleaned data into Snowflake, a cloud data warehouse, and connected dbt to Snowflake to perform data transformation, data modeling, and semantic layer development.
Using SQL, I investigated data anomalies and validated data integrity. I used SQL and Jinja in dbt to build a star schema consisting of fact and dimension tables, implement data quality tests, and define business metrics in the semantic layer.
After completing the data modeling and semantic layer, I imported the data from Snowflake into Power BI. I created DAX measures and developed four interactive report pages to analyze key business metrics, including net sales, total profit, profit margin, total orders, average order value, return rate, repeat customer rate, and sales and profitability across products, stores, regions, and sales channels.
The goal of this project was to build an end-to-end analytics solution that transforms raw retail data into meaningful and actionable business insights.
## Business Questions

This project was designed to answer the following business questions:
1. How have sales changed over time?
2. How do different product categories perform?
3. How does sales performance vary across countries?
4. How does the discount rate relate to profitability?
5. Which stores generate the highest profit?
6. Which sales channels generate the highest revenue and profit?
7. Which customer age groups contribute the most to sales?
8. Which customer segments generate the highest revenue?
9. What is the overall return rate?
10. What percentage of customers are repeat customers?
11. What is the average order value?
12. What are the top five products by profit?
13. How does the average delivery time vary across shipping methods?
14. What is the average customer satisfaction rating?

## Dataset Overview

The original dataset contained 18,045 retail transaction records from 2022 to 2025. After removing duplicate records and performing data cleaning, the final dataset contained 18,000 unique transactions.

The dataset includes the following categories of information:

- **Transaction Details:** Transaction ID, Order ID, Order Date, and Order Status.
- **Customer Information:** Customer ID, Age, Gender, and Customer Segment.
- **Product Information:** Product ID, Product Name, Category, and Subcategory.
- **Store Information:** Store ID, Store Name, Country, Region, and City.
- **Financial Information:** Sales Amount, Cost Amount, Profit, Quantity, Unit Price, and Discount Percentage.
- **Operational Information:** Sales Channel, Payment Method, Shipping Method, Delivery Days, Return Status, Customer Rating, and Inventory Level.

A data dictionary is also included in the repository to describe the dataset's fields.
The dataset was obtained from Kaggle and contains retail sales transactions from 2022 to 2025
Data Source: https://www.kaggle.com/datasets/danielsowah123/retail-sales-dataset
## Data Architecture

The original data was provided as a CSV file containing 18,045 transaction records. Using Python and Pandas, I cleaned the data, removed duplicate records, and validated data quality.

The cleaned dataset was then loaded into Snowflake, a cloud data warehouse. I connected dbt to Snowflake to transform the data and build a dimensional data model based on a star schema, consisting of one fact table and four dimension tables.

I implemented data quality tests and defined standardized business metrics in the dbt semantic layer.

Finally, I imported the fact and dimension tables from Snowflake into Power BI, where I established table relationships, created DAX measures, and developed interactive reports.
![Data Architecture](Screenshots/retail_data_architecture.png)

## Data Cleaning & Preparation
I used Python, Pandas, and Matplotlib to perform data profiling, cleaning, outlier detection, and data validation before loading the data into Snowflake.
### Data Cleaning Steps
- **Data Type Conversion:** Converted date, numeric, and string columns to appropriate data types.
- **Duplicate Removal:** Identified and removed 45 duplicate records, reducing the dataset from 18,045 to 18,000 unique transactions.
- **Missing Value Handling:** Replaced missing customer ages with the mean age, handled missing categorical values, and recovered missing product names using their corresponding Product IDs.
- **Data Standardization:** Removed unnecessary whitespace, standardized text values, and corrected inconsistent payment methods and gender categories.
- **Outlier Detection:** Used descriptive statistics, skewness analysis, and box plots to identify unusual values.
- **Data Correction:** Investigated and corrected invalid customer ages, negative and zero quantities, incorrect discount percentages, and unit price inconsistencies.
- **Financial Validation:** Recalculated profit for 110 inconsistent records using sales and cost amounts, with a rounding tolerance of 0.01.
- **Business Logic Validation:** Identified 76 records with sales calculation discrepancies greater than 0.05. I retained the original sales amounts because there was insufficient evidence to determine the correct values.
### Final Data Validation
Before exporting the cleaned dataset, I checked transaction identifiers, record counts, financial calculations, and consistency between the original and cleaned dataset The final dataset contained 18,000 unique transactions and was exported as `Retail_Sales_Cleaned.csv` for further processing in Snowflake.

## Data Modeling, Quality & Semantic Layer

Using SQL and Jinja in dbt, I designed a star schema consisting of one fact table (FACT_SALES) and four dimension tables (DIM_CUSTOMER, DIM_PRODUCT, DIM_STORE, and DIM_DATE).
I implemented uniqueness, not-null, and relationship tests to ensure data quality and referential integrity.
I also defined seven business metrics in the dbt semantic layer: Net Sales, Total Profit, Total Orders, Profit Margin, Average Order Value, Sales YoY Growth, and Profit YoY Growth.
The main financial KPIs were validated by comparing dbt results with Power BI calculations.
## Technology Stack

- Python, Pandas, Matplotlib
- Snowflake
- dbt, SQL, Jinja, YAML
- Power BI, Power Query, DAX
- Git & GitHub

## Power BI Dashboards

I developed four interactive report pages in Power BI to analyze business performance from different perspectives. The reports include DAX measures, dynamic filters, tooltips, conditional formatting, and page navigation.

### 1. Retail Sales Overview

Provides an overview of financial KPIs, annual and monthly sales trends, geographical performance, and product category sales.

![Retail Sales Overview](Screenshots/Overview.png)

### 2. Product & Profitability Analysis

Analyzes product profitability, discount rates, profit margins, return rates, and top-performing products.

![Product Analysis](Screenshots/Product%26profitability%20Analysis.png)

### 3. Customer Insights

Explores customer demographics, purchasing behavior, customer loyalty, average order value, customer ratings, and top customers by revenue.

![Customer Insights](Screenshots/Customer%20Insights.png)

### 4. Store & Channel Performance

Compares store profitability, sales channels, delivery performance, and operational KPIs.

![Store and Channel Performance](Screenshots/Store%20%26%20Channel%20Performance.png)

## Key Business Insights

- Total net sales reached approximately 5.18 million, with a total profit of 1.04 million and an overall profit margin of 20.08%.
- Sales increased by 22.08% in 2025 compared with 2024.
- Electronics accounted for approximately 59.4% of total net sales.
- Online was the leading sales channel, generating approximately 1.91 million in net sales.
- Approximately 64.68% of customers made repeat purchases.
- Customers aged 35–44 contributed the most to sales.
- The Los Angeles store generated the highest total profit.
- Transactions with a 30% discount recorded a negative profit margin of 7.45%. However, this group contained only six orders, highlighting the importance of sample size when interpreting results.

## Lessons Learned

This project strengthened my practical experience in data cleaning, cloud data warehousing, dimensional modeling, data quality testing, semantic layer development, and business intelligence.
One of the most important lessons was the importance of consistent KPI definitions, data validation, and understanding business context before drawing conclusions from data.

## Power BI Report

The Power BI report is available in this repository and can be downloaded and opened in Power BI Desktop.

[Download Power BI Report](Retail_Sales_Intelligence.pbix)

## Author
Azadeh Taati

Data Analytics | Business Intelligence | Analytics Engineering
