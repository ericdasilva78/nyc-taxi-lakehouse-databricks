# Diario de bordo

A cada sessao, anote em duas ou tres linhas: o que fez, qual problema apareceu, como resolveu e os numeros. Este arquivo vira materia-prima para o README, para entrevistas e para os posts no LinkedIn.

## 2026-11-30 - Recomeco do projeto

O que fiz: troquei o projeto de microdados do ENEM por um projeto com dados nativos do Databricks (samples.nyctaxi.trips), porque o download do INEP estava bloqueado e o limite de 1 GB da Base dos Dados impedia a exportacao. Criei este repositorio com README, .gitignore, notebooks 00_setup.sql e 01_bronze.py.

Problema: acesso aos dados externos bloqueado.

Solucao: usar dados que ja vem no workspace, sem download nem upload.

Numeros: a contar na primeira execucao do 00_setup.
á 
