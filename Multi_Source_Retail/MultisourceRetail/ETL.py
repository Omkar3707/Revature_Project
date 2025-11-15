import os
import sys
import shutil

os.environ["JAVA_HOME"] = "C:/Program Files/Java/jdk-18.0.1.1"
os.environ["SPARK_HOME"] = "D:/Revature_Project/Multi_Source_Retail/.venv/Lib/site-packages/pyspark"
os.environ['PYSPARK_PYTHON'] = sys.executable
os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable

#Create Spark session
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("Retail_Sales").getOrCreate()

#Load the cleaned datasets
sales_df = spark.read.csv("../clean data/sales.csv", header=True, inferSchema=True)
product_df = spark.read.csv("../clean data/product.csv", header=True, inferSchema=True)

print("Retail sales data: ")
sales_df.show()

print("Products data: ")
product_df.show()

#Create Total amount column and combine two datasets
from pyspark.sql.functions import *

joined_df = sales_df.join(product_df, on="Productid", how="inner").withColumn("Total_amount",col("Quantity")*col("Unitprice")*(1-col("Discount")))
print("Combined Sales Data: ")
joined_df.show()

#TRANSFORMATIONS
#Total Revenue
sales_revenue = joined_df.withColumn("Total_amount",
                                     col("Quantity")*col("Unitprice")*(1-col("Discount")))


#Total revenue by category & subcategory
revenue_by_category = sales_revenue.groupBy("Category").agg(
    sum("Total_amount").alias("total_revenue")).orderBy(
    col("total_revenue").desc())

print("Total revenue by product category: ")
revenue_by_category.show()

revenue_by_subcategory = sales_revenue.groupBy("Subcategory").agg(
    sum("Total_amount").alias("total_revenue")).orderBy(
    col("total_revenue").desc())

print("Total revenue by product subcategory: ")
revenue_by_subcategory.show()

#Top 10 Products by revenue
top_products = (sales_revenue.groupBy("Productname").agg
                (sum("total_amount").alias("revenue")).orderBy
                (col("revenue").desc()) .limit(10))

print("Top 10 products sold: ")
top_products.show()

#Annual sales trends
annual_sales = sales_revenue.groupBy(
    year("Date").alias("Annual_year")
).agg(sum("Total_amount").alias("annual_sales")).orderBy("Annual_year")

print("Total sales in every year: ")
annual_sales.show()

#Store wise performance
store_sales = (joined_df.groupBy("Storeid").agg
               (sum("Total_amount").alias("Store_revenue")).orderBy
               (col("Store_revenue").desc()))

print("Total revenue by store: ")
store_sales.show()


#Profit Margin
profit_df = product_df.withColumn(
    "profit_margin",
    (col("Unitprice") - col("Costprice")) / col("Unitprice")
).orderBy(col("profit_margin").desc())

profit_df.show()

#Quantity sold by category & subcategory
qty_by_category = (joined_df.groupBy("Category").agg
                   (sum("Quantity").alias("Total_quantity")).orderBy
                   (col("Total_quantity").desc()))

qty_by_sub_category = (joined_df.groupBy("Subcategory").agg
                   (sum("Quantity").alias("Total_quantity")).orderBy
                   (col("Total_quantity").desc()))

print("Quantity of products sold by category: ")
qty_by_category.show()
print("Quantity of products sold by subcategory: ")
qty_by_sub_category.show()

#Save Insights
output_dir = "../output_data"
os.makedirs(output_dir, exist_ok=True)

for subdir in ["revenue_by_category", "revenue_by_subcategory", "top_products", "annual_sales", "store_sales","qty_by_category", "qty_by_sub_category"]:
    path = os.path.join(output_dir, subdir)
    if os.path.exists(path):
        shutil.rmtree(path)


print("\nConverting spark CSV to Pandas and write to output_data")

revenue_by_category.toPandas().to_csv("../output_data/revenue_by_category.csv", index=False)
revenue_by_subcategory.toPandas().to_csv("../output_data/revenue_by_subcategory.csv", index=False)
top_products.toPandas().to_csv("../output_data/top_products.csv", index=False)
annual_sales.toPandas().to_csv("../output_data/annual_sales.csv", index=False)
store_sales.toPandas().to_csv("../output_data/store_sales.csv", index=False)
qty_by_category.toPandas().to_csv("../output_data/qty_by_category.csv", index=False)
qty_by_sub_category.toPandas().to_csv("../output_data/qty_by_sub_category.csv", index=False)

print("Output written successfully")

#DIM_DATE
dim_date = sales_df.select("Date").dropDuplicates()\
    .withColumn("date_key", date_format("date","yyyyMMdd").cast("int"))\
    .withColumn("year",year("date"))\
    .withColumn("month",month("date"))\
    .withColumn("day",day("date"))
print("Dimension date table: ")
dim_date.show()

#Dim_product
from pyspark.sql import functions as F
dim_product = product_df.withColumn("start_date", F.current_date())\
    .withColumn("end_date", F.lit(None).cast("date"))\
    .withColumn("is_current", F.lit(1))
print("Dimension product table: ")
dim_product.show()


#Fact Table
fact_sales = sales_df.join(product_df, "Productid", "left")\
    .join(dim_date.select("date","date_key"), "date","left")\
    .withColumn("total_amount",
                col("Quantity")*col("Unitprice")*(1 -col("Discount")))\
    .select(
    "Transactionid",
    "date_key",
    "Customerid",
    "Productid",
    "Storeid",
    "Quantity",
    "Discount",
    "total_amount",
    "Paymentmethod"
)
print("Fact sales table: ")
fact_sales.show()

output_dir = "../star_schema"
os.makedirs(output_dir, exist_ok=True)

for subdir in ["dim_date", "dim_product", "fact_sales"]:
    path = os.path.join(output_dir, subdir)
    if os.path.exists(path):
        shutil.rmtree(path)

dim_date.toPandas().to_csv("../star_schema/dim_date.csv", index=False)
dim_product.toPandas().to_csv("../star_schema/dim_product.csv", index=False)
fact_sales.toPandas().to_csv("../star_schema/fact_sales.csv", index=False)



