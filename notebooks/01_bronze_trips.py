# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# 01_bronze: copia samples.nyctaxi.trips para uma tabela Delta propria, com data de carga

from pyspark.sql import functions as F

# COMMAND ----------

df = spark.table("samples.nyctaxi.trips").withColumn("dt_carga", F.current_timestamp())

# COMMAND ----------

df.write.mode("overwrite").saveAsTable("workspace.nyctaxi.bronze_trips")

# COMMAND ----------

# Conferencia: contagem de linhas (anote no diario de bordo)
print(spark.table("workspace.nyctaxi.bronze_trips").count())

# COMMAND ----------

# Databricks notebook source
# %md
# # 01 - Camada Bronze
# Copia os dados de `samples.nyctaxi.trips` para uma tabela Delta própria workspace.nyctaxi.bronze_trips, **sem alterar os valores**,
# Acrescentando colunas de rastreabilidade (data/hora da carga e origem).
# **Saída:** `workspace.nyctaxi.bronze_trips`

from pyspark.sql import functions as F

#Faz a leitura da estrutura original
ORIGEM = "samples.nyctaxi.trips"

# Cria a tabela Bronze
DESTINO = "workspace.nyctaxi.bronze_trips"

df_origem = spark.table(ORIGEM)

df_bronze = (
    df_origem
    .withColumn("dt_carga", F.current_timestamp())
    .withColumn("fonte", F.lit(ORIGEM))
)

(
    df_bronze.write
    .format("delta")
    .mode("overwrite")
    .option("overwriteSchema", "true")
    .saveAsTable(DESTINO)
)

# Validação: a contagem da Bronze deve ser igual à da origem
qtd_origem = df_origem.count()
qtd_bronze = spark.table(DESTINO).count()

print(f"Origem: {qtd_origem:,} | Bronze: {qtd_bronze:,}")
assert qtd_origem == qtd_bronze, "A contagem da Bronze difere da origem!"

display(spark.table(DESTINO).limit(10))

#  %sql
# -- Histórico de versões da tabela Delta (time travel)
#  DESCRIBE HISTORY workspace.nyctaxi.bronze_trips;