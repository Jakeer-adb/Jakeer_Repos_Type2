# Databricks notebook source
from pyspark.sql.functions import *
columns=["customer_id","product_id"]
data=[(1,5),(2,6),(3,5),(3,6),(1,6),(1,6)]
df=spark.createDataFrame(data,columns)
df.show()
df1=df.groupBy("customer_id").agg(collect_list("product_id").alias("number_of_products"))
df1.show()
df2=df.groupBy("customer_id").agg(countDistinct("product_id").alias("number_of_products"))\
    .filter(col("number_of_products")>1)
df2.show()
# df2.filter(df2["number_of_products"]>1).show()

# COMMAND ----------

from pyspark.sql.functions import *

df1=df.groupBy("customer_id").agg(count("*"))
df1.show()


# COMMAND ----------

from pyspark.sql.functions import *

df.select(collect_set(col("product_id"))).show()
df.agg(collect_set(col("product_id"))).show()

# COMMAND ----------

