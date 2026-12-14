# Databricks notebook source
silver_df = spark.table("retail_project.silver_sales")

display(silver_df)
print("Total Records:", silver_df.count()) 

from pyspark.sql import functions as F

silver_df.select([
    F.count(
        F.when(F.col(c).isNull(), c)
    ).alias(c + "_null_count")
    for c in silver_df.columns
]).show()



duplicate_count = (
    silver_df.count() -
    silver_df.dropDuplicates(["id"]).count()
)

print("Duplicate Records:", duplicate_count)


silver_df.filter(
    F.col("price") < 0
).show()


silver_df.filter(
    F.col("quantity") <= 0
).show()

total_records = silver_df.count()

null_records = silver_df.filter(
    F.col("name").isNull()
).count()

duplicate_records = (
    total_records -
    silver_df.dropDuplicates(["id"]).count()
)

invalid_records = silver_df.filter(
    (F.col("price") < 0) |
    (F.col("quantity") <= 0)
).count()

if null_records == 0 and duplicate_records == 0 and invalid_records == 0:
    print("DATA QUALITY: PASSED")
else:
    print("DATA QUALITY: FAILED")
