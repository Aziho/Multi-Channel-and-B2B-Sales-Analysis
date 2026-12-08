import sys
print(sys.executable)
import pandas as pd
import matplotlib.pyplot as plt
pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
path="D:\\Inteview&review\\DataAnalysis Project\\Data\\"
df=pd.read_csv(path+"Sales_transactions_2022_2025.csv")
df1=pd.read_csv(path+"Sales_transactions_2022_2025.csv")
print(df.head())
print(df.info())
"--------------------------------------DataType cleaning--------------------------------------"
for col in df.columns:
    if df[col].dtype == 'object':
        df[col]=df[col].astype('string')
df['Order_Date'] = pd.to_datetime(df['Order_Date'])
df['Delivery_Days'] = df['Delivery_Days'].astype('Int64')
df['Inventory_Level'] = df['Inventory_Level'].astype('Int64')
print(df.info())
"--------------------------------------CustomerAge nonvalues cleaning------------------------------"
print("nonvalues",df['Customer_Age'].isnull().sum())
print("nonvalues percentage",round((df['Customer_Age'].isnull().mean())*100,2))

print(df['Customer_Age'].describe())
"skewness between -0.5,0.5 is important for us"
print(df['Customer_Age'].skew())
"""
#print(df[df['Customer_Age'].isnull()])
print(df['Customer_Age'].isnull().sum())
"Need to check if the record with age==null are the same person"
names = df.loc[df['Customer_Age'].isnull(), 'Customer_Name'].dropna()
print(names.duplicated().sum())
"need to consider duplicated names are the same person"
ids=df.loc[df['Customer_Age'].isnull(), 'Customer_ID'].dropna()
#print(ids.duplicated().sum())
Persons their customer_ids are in the customer_id with null age ,but in the whole data, there are some 
records with their customer_ids and notnull customer age"""
#print(((df["Customer_ID"].isin(ids))&(df['Customer_Age'].notnull())).sum())
"records that their customer_ids are in ids and customer_age is not null"
#condition=((df["Customer_ID"].isin(ids))&(df['Customer_Age'].notnull()))
"how many of the records where their age is notnull are unique customers"
#print(df.loc[condition,'Customer_ID'].nunique() )
# Missing age values are filled with the mean because
# the distribution is approximately symmetric.
df['Customer_Age']=df['Customer_Age'].fillna(df['Customer_Age'].mean())
df['Customer_Name']=df['Customer_Name'].fillna('Unknown')
df['Customer_Gender']=df['Customer_Gender'].fillna('Unknown')
df['Payment_Method']=df['Payment_Method'].fillna('Unknown')
df.loc[df['Return_Flag'] == 'Yes', 'Return_Reason'] = (df.loc[df['Return_Flag'] == 'Yes', 'Return_Reason'].fillna('Unknown'))
df.loc[(df['Return_Flag'] == 'No') & (df['Return_Reason'].isnull()),'Return_Reason'] = 'Not Applicable'
"Validate missing value control"
print(df['Return_Reason'].isnull().sum())
"if the max is 1 it means all the product_ids have one product_name"
print(df.groupby('Product_ID')['Product_Name'].nunique().max())
"filling missed value based on the same product_id. Map searches based on the index like XLOOKUP"
#productnamenotnull=df.loc[df['Product_Name'].notnull(),'Product_ID'].unique()
products = df.groupby('Product_ID')['Product_Name'].first()
df['Product_Name'] = df['Product_Name'].fillna(df['Product_ID'].map(products))
print(df['Product_Name'].isnull().sum())
df['Customer_Age'] = df['Customer_Age'].round().astype(int)
print(df['Customer_Age'].dtypes)
df.info()
"---------------------------------------------Duplicates-------------------------------------------"
#print(df['Transaction_ID'].duplicated())
#print(df[df['Transaction_ID'].duplicated(keep=False)])
# Identified and removed 45 exact duplicate rows.
#print("extra duplicate rows:", df.duplicated().sum())
df=df.drop_duplicates()
#print(df.shape)
#print(df['Transaction_ID'].duplicated().sum())
"--------------------------------------------Standardization----------------------------------------"
for col in df.columns:
    if df[col].dtype == 'string':
        df[col]=df[col].str.strip()
        if col not in ['Transaction_ID','Order_ID','Customer_ID', 'Product_ID', 'Store_ID']:
            df[col]=df[col].str.lower()
        print(col,df[col].nunique())

print("-------",df['Payment_Method'].unique())
df['Payment_Method'] = df['Payment_Method'].replace('debitcard', 'debit card')
print("-------",df['Payment_Method'].unique())
print("////",df['Shipping_Method'].unique())
print(df['Customer_Gender'].unique())
df['Customer_Gender'] = df['Customer_Gender'].replace('non binary', 'non-binary')
print(df['Customer_Gender'].unique())
print(df['Order_Status'].unique())
print(df['Transaction_ID'].str.len().value_counts())
print(df['Order_ID'].str.len().value_counts())
print(df['Customer_ID'].str.len().value_counts())
print(df['Product_ID'].str.len().value_counts())
print(df['Order_Date'].min())
print(df['Order_Date'].max())
print(df['Order_Time'].str.len().value_counts())
print(df['Store_ID'].str.len().value_counts())
print(df['Store_ID'].unique())
"---------------------Outlier detection-------------------------"
print(df.describe())
"Based on what we had on describe, we had - values for quantity. After checking sale_amount the quantity should be like this:"
df.loc[df['Quantity'] < 0, 'Quantity'] = (
    df['Sales_Amount'] /
    (df['Unit_Price'] * (1 - df['Discount_Percentage'] / 100))
).round()
print(df.describe())
print(df.loc[df['Profit'] < 0,
    ['Sales_Amount', 'Cost_Amount', 'Profit',
     'Discount_Percentage', 'Return_Flag', 'Order_Status']])
print(
    (df['Profit'].round(2) !=
    (df['Sales_Amount'] - df['Cost_Amount']).round(2)).sum()
)
difference = df['Profit'] - (df['Sales_Amount'] - df['Cost_Amount'])

print(difference.round(2).value_counts())
print((difference.round(2).abs()<0.01).sum())
difference = df['Profit'] - (df['Sales_Amount'] - df['Cost_Amount'])
print((difference.round(2).abs() > 0.01).sum())
# A tolerance of 0.01 was accepted for rounding differences.
# Recalculated profit for 110 inconsistent records.18000-(13455+2234+2201)
# using sales amount and cost amount.
df.loc[difference.round(2).abs() > 0.01, 'Profit'] = (
    df['Sales_Amount'] - df['Cost_Amount']
).round(2)
difference = df['Profit'] - (df['Sales_Amount'] - df['Cost_Amount'])
print((difference.round(2).abs() > 0.01).sum())
print((df['Sales_Amount'] <0).sum())
difference_sale=df['Sales_Amount'] - df['Quantity'] * df['Unit_Price'] * (1-df['Discount_Percentage']/100)
print(difference_sale.round(2).sum())
print((difference_sale.round(2).abs()>0.01).sum())
print(difference_sale.round(2).value_counts())
print((difference_sale.round(2).abs() > 0.01).sum())

print((difference_sale.round(2).abs() > 0.05).sum())

print((difference_sale.round(2).abs() > 0.10).sum())
# Identified 76 records with sales calculation
# differences greater than 0.05.
# Original values were retained because the
# source of the discrepancies could not be verified.
print(df.loc[
    difference_sale.round(2).abs() > 0.05,
    ['Quantity', 'Unit_Price', 'Discount_Percentage',
     'Sales_Amount']
])
# Identified 5 records with zero quantity and positive sales amounts.
# Recalculated quantities using unit price, discount, and sales amount.
df.loc[df['Quantity'] ==0, 'Quantity']=(df['Sales_Amount']/(df['Unit_Price']*(1-df['Discount_Percentage']/100))).round(2)
print((df['Quantity'] <= 0).sum())



print(df.describe())
df.boxplot(column='Customer_Age')
plt.show()
print(df.loc[df['Customer_ID'] == 'C02947',
    ['Customer_Age', 'Order_Date']])
# Corrected the customer age from 112 to 35 based on consistent age values in other transactions for the same customer ID.
df.loc[
    (df['Customer_ID'] == 'C02947') &
    (df['Customer_Age'] == 112),
    'Customer_Age'] = 35
print(df.loc[df['Customer_ID'] == 'C02947'])
print(df.loc[(df['Customer_Age']==4)])
print(df.loc[df['Customer_ID'] == 'C00821',
    ['Customer_Age', 'Order_Date']])
# Corrected the customer age from 112 to 35 based on consistent age values in other transactions for the same customer ID.
df.loc[
    (df['Customer_ID'] == 'C00821') &
    (df['Customer_Age'] == 4),
    'Customer_Age'] = 27
print(df.loc[df['Customer_ID'] == 'C00821',
    ['Customer_Age', 'Order_Date']])

df.boxplot(column='Cost_Amount')
plt.show()
#considering sales amount by product category
"I identified statistical outliers, but there was insufficient evidence to classify them as data errors. "
"Therefore, I retained them to preserve the integrity of the sales analysi"
df.boxplot(column='Sales_Amount',by='Product_Subcategory')
plt.xticks(rotation=45)
plt.show()
plt.boxplot(df['Discount_Percentage'])
plt.show()
print((df['Discount_Percentage'] > 100).sum())
print((df.loc[df['Discount_Percentage']>100]))
# Corrected the invalid discount from 110% to 15%
# based on the sales calculation and promotion code.
df.loc[df['Discount_Percentage'] > 100,
       'Discount_Percentage'] = 15
df.boxplot(column='Unit_Price', by='Product_Subcategory'
           )
plt.xticks(rotation=45)
plt.show()
df.boxplot(column='Unit_Price')
plt.show()
# Corrected the laptop unit price from 87.198 to 871.98 based on the sales calculation, indicating a likely decimal point error.
print(df.loc[(df['Product_Subcategory']=='laptops')&(df['Unit_Price']<100)])
df.loc[(df['Unit_Price']<100) &(df['Product_Subcategory']=='laptops'),'Unit_Price']=871.98
print(df.loc[(df['Product_Subcategory']=='laptops')&(df['Unit_Price']==871.98)])
# Corrected the laptop unit price from 968.4 to 96.84 based on the sales calculation, indicating a likely decimal point error.
print(df.loc[(df['Product_Subcategory']=='tablets')&(df['Unit_Price']<100)])
df.loc[(df['Unit_Price']<100) &(df['Product_Subcategory']=='tablets'),'Unit_Price']=96.84
print(df.loc[(df['Product_Subcategory']=='tablets')&(df['Unit_Price']==96.84)])
print(df.loc[(df['Customer_Age']>100)])
"-----------------------------------------------Data Consistency & Final Validation----------------------------------------------"
print(df1.duplicated().sum())
df1=df1.drop_duplicates()
print(df1.duplicated().sum())
merge_df=pd.merge(df,df1,on='Transaction_ID')
print(merge_df.shape)
print(merge_df.columns)
print((merge_df['Sales_Amount_x'] != merge_df['Sales_Amount_y']).sum())
#check the number of ID is valid
print(set(df['Transaction_ID']) == set(df1['Transaction_ID']))
print((merge_df['Profit_x'] != merge_df['Profit_y']).sum())

df.to_csv('Retail_Sales_Cleaned.csv', index=False)

#EDA:Approximately 65% of customers placed more than one completed order during the analysis period, indicating a high level of repeat purchasing
completed = df.loc[df['Order_Status'] == 'completed']
total=completed['Customer_ID'].nunique()
repeatcustomer=completed.groupby('Customer_ID')['Order_ID'].nunique()>1
print(round(repeatcustomer.sum()/total*100,2))
