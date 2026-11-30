-- Databricks notebook source
-- 00_setup: cria o schema do projeto e confere a tabela de origem

CREATE SCHEMA IF NOT EXISTS workspace.nyctaxi;

-- COMMAND ----------

SELECT COUNT(*) AS linhas FROM samples.nyctaxi.trips;

-- COMMAND ----------

-- Databricks notebook source
-- MAGIC %md
-- MAGIC # 00 - Setup do ambiente
-- MAGIC Cria o schema do projeto no catálogo `workspace` e confere se a tabela de origem está acessível.
-- MAGIC
-- MAGIC **Fonte:** `samples.nyctaxi.trips` (catálogo `samples`, nativo do Databricks).

-- COMMAND ----------

CREATE SCHEMA IF NOT EXISTS workspace.nyctaxi
COMMENT 'Projeto NYC Taxi Lakehouse - arquitetura Medallion (Bronze, Silver, Gold)';

-- COMMAND ----------

-- Confere a estrutura da tabela de origem
DESCRIBE TABLE samples.nyctaxi.trips;

-- COMMAND ----------

-- Volume e período disponíveis na origem (anote no diário de bordo)
SELECT
  COUNT(*)                      AS total_corridas,
  MIN(tpep_pickup_datetime)     AS primeira_corrida,
  MAX(tpep_pickup_datetime)     AS ultima_corrida,
  COUNT(DISTINCT pickup_zip)    AS ceps_origem,
  COUNT(DISTINCT dropoff_zip)   AS ceps_destino
FROM samples.nyctaxi.trips;

-- COMMAND ----------

-- Lista todas as tabelas 
SHOW TABLES IN workspace.nyctaxi;

-- COMMAND ----------

--Lista toda a estrutura (colunas e tipos de dados) de todas as tabelas que existem dentro do schema nyctaxi, no catálogo workspace
SELECT table_name, ordinal_position, column_name, data_type
FROM workspace.information_schema.columns
WHERE table_schema = 'nyctaxi'
ORDER BY table_name, ordinal_position;