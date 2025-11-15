#Convert to pandas for visualization
import pandas as pd

revenue_by_category = pd.read_csv("../output_data/revenue_by_category.csv")
revenue_by_subcategory = pd.read_csv("../output_data/revenue_by_subcategory.csv")
top_products = pd.read_csv("../output_data/top_products.csv")
annual_sales = pd.read_csv("../output_data/annual_sales.csv")
store_sales = pd.read_csv("../output_data/store_sales.csv")
qty_by_category = pd.read_csv("../output_data/qty_by_category.csv")
qty_by_sub_category = pd.read_csv("../output_data/qty_by_sub_category.csv")

#Creating plots using matplotlib
import matplotlib.pyplot as plt

#PLot1: Revenue & Quantity by product category
plt.figure(figsize=(10,6))

plt.subplot(1,2,1)
plt.pie(revenue_by_category["total_revenue"], labels=revenue_by_category["Category"], autopct="%1.1f%%")
plt.title("Revenue Share by Category")


plt.subplot(1,2,2)
plt.pie(qty_by_category["Total_quantity"], labels=qty_by_category["Category"], autopct="%1.1f%%")
plt.title("Quantity Share by Category")
plt.tight_layout()
plt.show()

#PLot2: Revenue & Quantity by product sub-category
plt.figure(figsize=(12,6))

plt.subplot(1,2,1)
plt.bar(revenue_by_subcategory["Subcategory"], revenue_by_subcategory["total_revenue"])
plt.title("Revenue share by Subcategory")
plt.xlabel("Subcategory")
plt.ylabel("Revenue")
plt.xticks(rotation=45, ha="right")

plt.subplot(1,2,2)
plt.bar(qty_by_sub_category["Subcategory"], qty_by_sub_category["Total_quantity"])
plt.title("Quantity share by Subcategory")
plt.xlabel("Subcategory")
plt.ylabel("Revenue")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

#Plot3: Annual year sales
plt.figure(figsize=(10,6))
plt.plot(annual_sales["Annual_year"], annual_sales["annual_sales"], marker="o", linewidth=3)
plt.title("Annual Sales Trend")
plt.xlabel("Year")
plt.ylabel("Total Revenue")
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()

#Plot4: Store wise revenue
plt.figure(figsize=(10,6))
plt.bar(store_sales["Storeid"], store_sales["Store_revenue"])
plt.title("Store-wise Revenue Performance")
plt.xlabel("Store ID")
plt.ylabel("Revenue")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

#Plot5: Top 10 products
plt.figure(figsize=(10,6))
plt.bar(top_products["Productname"], top_products["revenue"])
plt.title("Top 10 Products by Revenue")
plt.xlabel("Product Name")
plt.ylabel("Revenue")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

