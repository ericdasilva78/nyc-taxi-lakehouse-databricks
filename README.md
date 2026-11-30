# NYC Taxi Lakehouse no Databricks

Pipeline de dados em arquitetura medalhao (bronze, prata e ouro) no Databricks, usando as corridas de taxi de Nova York disponibilizadas nativamente no catalogo samples (samples.nyctaxi.trips).

Projeto em andamento. Este README e preenchido aos poucos, conforme cada fase termina.

## Fonte de dados

Os dados ja vem no workspace do Databricks, no catalogo samples. Nao ha download nem upload de arquivos: a bronze le direto de samples.nyctaxi.trips.

## Perguntas que o projeto responde

Pergunta 1. Em quais horarios do dia ha mais corridas e qual o valor medio em cada horario?

Pergunta 2. Quais regioes (CEPs) de origem e destino concentram mais corridas?

Pergunta 3. Qual a relacao entre distancia, duracao e valor da corrida?

Pergunta 4. Como a demanda varia entre dias da semana?

Pergunta 5. Quais sao as rotas mais frequentes e as mais caras?

## Arquitetura

Fonte: samples.nyctaxi.trips -> Bronze -> Prata -> Ouro -> Dashboard e Job.

Bronze: copia da tabela de origem em Delta, com data de carga.

Prata: tipos corrigidos, calculo de duracao, filtros de qualidade (valores invalidos).

Ouro: tabelas de analise por hora, por dia da semana e por rota.

Dashboard e Job: graficos no AI/BI Dashboards; o Job roda bronze, prata e ouro em sequencia.

## Estrutura do repositorio

README.md: vitrine do projeto.

notebooks/: 00_setup.sql, 01_bronze.py, 02_prata.py, 03_ouro.sql.

docs/diario-de-bordo.md: o que foi feito, problemas e solucoes.

docs/dicionario.md: colunas e regras de cada camada.

docs/imagens/: prints e graficos.

## Como reproduzir

Passo 1. Crie uma conta no Databricks Free Edition e conecte o GitHub em Settings > Linked accounts.

Passo 2. Em Workspace, crie um Git folder apontando para este repositorio.

Passo 3. Rode notebooks/00_setup.sql para criar o schema workspace.nyctaxi.

Passo 4. Rode os notebooks 01_bronze, 02_prata e 03_ouro, nessa ordem.

## Tecnologias

Databricks, PySpark, Delta Lake, Unity Catalog, SQL, AI/BI Dashboards.

## Desafios e decisoes

Em breve: os melhores trechos do diario de bordo.

## Proximos passos

Em breve.
