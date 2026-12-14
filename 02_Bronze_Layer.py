# Databricks notebook source
data=[
    (101,"Ravi","Mobile",2,10000),
    (102,"priya","Laptop",1,50000),
    (103,"John","Mobile",1,10000),
    (104,"Kiran","Keyboard",3,2000),
    (105,"Anu","Headphones",2,3000)
]
columns=["id","name","product","quantity","price"]
df=spark.createDataFrame(data,columns)
df.show()





#create schema
spark.sql("""
CREATE SCHEMA IF NOT EXISTS retail_project """)
#save DataFrames as tables
df.write \
    .format("delta")\
    .mode("overwrite")\
    .saveAsTable("retail_project.bronze_sales")
#Read Bronze table 
bronze_df=spark.table("retail_project.bronze_sales")
#Display table 
display(bronze_df)

 #count records 
print("Total Bronze Records:",bronze_df.count())            
