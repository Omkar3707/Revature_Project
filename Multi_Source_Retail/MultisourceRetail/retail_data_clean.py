import pandas as pd
import numpy as np

#Load the datasets
sales_cdf = pd.read_csv("../data/transactions.csv")
product_cdf = pd.read_csv("../data/products.csv")


#Remove duplicates
sales_cdf = sales_cdf.drop_duplicates(subset='TransactionID')
product_cdf = product_cdf.drop_duplicates(subset='ProductID')

#Remove nulls in key column
sales_cdf = sales_cdf.dropna(subset=["TransactionID"])
product_cdf = product_cdf.dropna(subset=["ProductID"])

#Fill other null values
sales_cdf["CustomerID"] = sales_cdf["CustomerID"].fillna("Unknown")
sales_cdf["ProductID"] = sales_cdf["ProductID"].fillna("Unknown")
sales_cdf["StoreID"] = sales_cdf["StoreID"].fillna("Unknown")
sales_cdf["PaymentMethod"] = sales_cdf["PaymentMethod"].fillna("Unknown")
sales_cdf["Quantity"] = sales_cdf["Quantity"].fillna(0)
sales_cdf["Discount"] = sales_cdf["Discount"].fillna(0)

product_cdf["ProductName"] = product_cdf["ProductName"].fillna("Unknown")
product_cdf["Category"] = product_cdf["Category"].fillna("Unknown")
product_cdf["SubCategory"] = product_cdf["SubCategory"].fillna("Unknown")
product_cdf["UnitPrice"] = product_cdf["UnitPrice"].fillna(0)
product_cdf["CostPrice"] = product_cdf["CostPrice"].fillna(0)

#Converting columns to Title case
sales_cdf.columns = sales_cdf.columns.str.title()
product_cdf.columns =product_cdf.columns.str.title()

#Convert numeric values
sales_cdf["Quantity"] = pd.to_numeric(sales_cdf["Quantity"], errors="coerce").fillna(0)
sales_cdf["Discount"] = pd.to_numeric(sales_cdf["Discount"], errors="coerce").fillna(0)

product_cdf["Unitprice"] = pd.to_numeric(product_cdf["Unitprice"], errors="coerce").fillna(0)
product_cdf["Costprice"] = pd.to_numeric(product_cdf["Costprice"], errors="coerce").fillna(0)

#Convert date column
sales_cdf["Date"] = pd.to_datetime(sales_cdf["Date"], errors="coerce")

#write to the folder
sales_cdf.to_csv("../clean data/sales.csv", index=False)
product_cdf.to_csv("../clean data/product.csv", index=False)
