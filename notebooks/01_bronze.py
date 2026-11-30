# Databricks notebook source
# 01_bronze: copia samples.nyctaxi.trips para uma tabela Delta propria, com data de carga

from pyspark.sql import functions as F

# COMMAND ----------

df = spark.table("samples.nyctaxi.trips").withColumn("dt_carga", F.current_timestamp())

# COMMAND ----------

df.write.mode("overwrite").saveAsTable("workspace.nyctaxi.bronze_trips")

# COMMAND ----------

# Conferencia: contagem de linhas (anote no diario de bordo)
print(spark.table("workspace.nyctaxi.bronze_trips").count())
