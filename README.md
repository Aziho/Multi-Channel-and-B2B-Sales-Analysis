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
## Data Architecture

The original data was provided as a CSV file containing 18,045 transaction records. Using Python and Pandas, I cleaned the data, removed duplicate records, and validated data quality.

The cleaned dataset was then loaded into Snowflake, a cloud data warehouse. I connected dbt to Snowflake to transform the data and build a dimensional data model based on a star schema, consisting of one fact table and four dimension tables.

I implemented data quality tests and defined standardized business metrics in the dbt semantic layer.

Finally, I imported the fact and dimension tables from Snowflake into Power BI, where I established table relationships, created DAX measures, and developed interactive reports.
![Data Architecture](screenshots/retail_data_architecture.png)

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

