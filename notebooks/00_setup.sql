-- Databricks notebook source
-- 00_setup: cria o schema do projeto e confere a tabela de origem

CREATE SCHEMA IF NOT EXISTS workspace.nyctaxi;

-- COMMAND ----------

SELECT COUNT(*) AS linhas FROM samples.nyctaxi.trips;
