# Diario de bordo

A cada sessao, anote em duas ou tres linhas: o que fez, qual problema apareceu, como resolveu e os numeros. Este arquivo vira materia-prima para o README, para entrevistas e para os posts no LinkedIn.

## 2026-11-30 - Recomeco do projeto

O que fiz: troquei o projeto de microdados do ENEM por um projeto com dados nativos do Databricks (samples.nyctaxi.trips), porque o download do INEP estava bloqueado e o limite de 1 GB da Base dos Dados impedia a exportacao. Criei este repositorio com README, .gitignore, notebooks 00_setup.sql e 01_bronze.py.

Problema: acesso aos dados externos bloqueado.

Solucao: usar dados que ja vem no workspace, sem download nem upload.

Numeros: a contar na primeira execucao do 00_setup.
á 

## 2026-12-08 - Revisao do pipeline e da documentacao

O que fiz: revisei o pipeline Bronze, Silver e Gold no Databricks e atualizei o README e os documentos. Na Silver, mantive as colunas em milhas e criei as colunas em km (milhas x 1,609344). Na Gold, entreguei as faixas de distancia nas duas unidades (gold_faixas_distancia_milhas e gold_faixas_distancia_km) e removi do notebook 03_ouro_trips o codigo da tabela duplicada gold_faixas_distancia, que continua existindo no catalogo. Corrigi tambem o cabecalho do 03_ouro_trips, que tinha um nome de tabela corrompido.

Problema: a Silver apareceu com falha de execucao porque foi rodada em um SQL warehouse, que so executa celulas SQL.

Solucao: rodar os notebooks Python em computacao serverless ou em um cluster.

Numeros: a preencher com as contagens da Bronze, Silver e Gold na proxima execucao.
