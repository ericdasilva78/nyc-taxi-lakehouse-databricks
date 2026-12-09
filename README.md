# NYC Taxi Lakehouse no Databricks

Projeto de engenharia de dados que implementa uma arquitetura Lakehouse com o padrão Medallion (Bronze, Silver e Gold) no Databricks, utilizando dados reais de corridas de táxi de Nova York.

A fonte de dados é a tabela `samples.nyctaxi.trips`, disponibilizada nativamente no catálogo `samples` do Databricks.

**Status:** Em desenvolvimento. Camadas Bronze, Silver e Gold implementadas; faltam o dashboard AI/BI e o Job de orquestração.

Este README será atualizado gradualmente, acompanhando a evolução de cada etapa do projeto.

## Fonte de dados

O projeto utiliza uma base de dados disponibilizada diretamente no workspace do Databricks, no catálogo `samples`.

**Tabela de origem:** `samples.nyctaxi.trips`

Não é necessário realizar download ou upload de arquivos. A camada Bronze acessa diretamente a tabela de origem e armazena os dados em formato Delta Lake.

## Objetivos e perguntas de análise

O projeto busca explorar os dados das corridas de táxi para responder às seguintes perguntas:

1. **Demanda por horário:** em quais horários do dia ocorrem mais corridas e qual é o valor médio das viagens em cada período?
2. **Distribuição geográfica:** quais regiões (CEPs) de origem e destino concentram o maior número de corridas?
3. **Relação entre distância, duração e valor:** como essas variáveis se relacionam e quais padrões podem ser identificados?
4. **Demanda por dia da semana:** como o volume de corridas varia entre os dias da semana?
5. **Análise de rotas:** quais são as rotas mais frequentes e quais apresentam os maiores valores médios?

## Arquitetura de dados

O pipeline segue a arquitetura Medallion, organizando os dados em três camadas de processamento:

` samples.nyctaxi.trips → Bronze → Silver → Gold → Dashboard`

### Bronze – Dados de origem

- Leitura dos dados diretamente da tabela `samples.nyctaxi.trips`.
- Cópia dos dados para uma tabela Delta.
- Registro da data e hora de carga dos dados.
- Preservação dos dados originais para rastreabilidade.

### Silver – Dados tratados

- Padronização e correção dos tipos de dados.
- Cálculo da duração das corridas.
- Aplicação de filtros e regras de qualidade.
- Remoção ou tratamento de registros com valores inválidos.
- Criação de colunas calculadas: distância em km, período do dia, dia da semana, rota, velocidade média e valor por milha e por km.
- Regras de qualidade: campos obrigatórios, desembarque após o embarque, duração de 1 a 180 minutos, distância de 0,1 a 100 milhas, tarifa de US$ 2,50 a US$ 500 e velocidade média de até 80 mph.
- Saída: tabela `workspace.nyctaxi.silver_trips`.

### Gold – Dados analíticos

- Consolidação de indicadores para análise.
- Criação de tabelas agregadas por horário.
- Análise de demanda por dia da semana.
- Consolidação de informações por rota.
- Preparação dos dados para visualização.
- Tabelas geradas: `gold_demanda_por_horario`, `gold_demanda_por_dia_semana`, `gold_distribuicao_geografica`, `gold_rotas`, `gold_correlacoes`, `gold_faixas_distancia_milhas` e `gold_faixas_distancia_km`.

### Dashboard e Job

- Desenvolvimento de gráficos e indicadores utilizando AI/BI Dashboards.
- Orquestração das etapas Bronze, Silver e Gold por meio de um Databricks Job.
- Execução sequencial das etapas do pipeline.

## Estrutura do repositório

```text
nyc-taxi-lakehouse/
│
├── README.md
│
├── notebooks/
│   ├── 00_setup.sql
│   ├── 01_bronze_trips.py
│   ├── 02_prata_trips.ipynb
│   └── 03_ouro_trips.ipynb
│
└── docs/
    ├── diario-de-bordo.md
    ├── dicionario.md
    └── imagens/
```

**Descrição dos arquivos:**

- `README.md`: apresentação e documentação geral do projeto.
- `00_setup.sql`: configuração inicial e criação do schema.
- `01_bronze_trips.py`: implementação da camada Bronze.
- `02_prata_trips.ipynb`: implementação da camada Silver.
- `03_ouro_trips.ipynb`: implementação da camada Gold.
- `diario-de-bordo.md`: registro das atividades, desafios encontrados e soluções adotadas.
- `dicionario.md`: documentação das colunas, tabelas e regras de transformação.
- `imagens/`: capturas de tela, gráficos e evidências das etapas do projeto.

## Como reproduzir o projeto

### Pré-requisitos

- Conta no [Databricks Free Edition](https://www.databricks.com/learn/free-edition).
- Conta no GitHub (https://github.com/ericdasilva78/nyc-taxi-lakehouse-databricks/).
- Acesso ao catálogo `samples` do Databricks.

### Configuração

**Passo 1 – Criar a conta**

Crie uma conta no Databricks Free Edition e acesse seu workspace.

**Passo 2 – Conectar ao GitHub**

Configure a integração com o GitHub em `Settings > Linked accounts`.

**Passo 3 – Clonar o repositório**

No workspace do Databricks, acesse `Workspace` e crie um Git Folder apontando para este repositório.

**Passo 4 – Preparar o ambiente**

Execute o notebook `notebooks/00_setup.sql` para criar o schema `workspace.nyctaxi`.

**Passo 5 – Executar o pipeline**

Execute os notebooks na seguinte ordem:

1. `01_bronze_trips.py`
2. `02_prata_trips.ipynb`
3. `03_ouro_trips.ipynb`

Ao final, as tabelas estarão disponíveis para exploração e construção dos dashboards.

## Tecnologias utilizadas

- **Databricks:** plataforma de processamento e análise de dados.
- **PySpark:** processamento e transformação de dados em Python.
- **Delta Lake:** armazenamento e gerenciamento de tabelas Delta.
- **Unity Catalog:** organização e governança dos dados.
- **SQL:** consultas e transformações analíticas.
- **AI/BI Dashboards:** visualização de dados e construção de indicadores.
- **GitHub:** versionamento e documentação do projeto.

## Desafios e decisões técnicas

Esta seção registra as principais decisões técnicas do projeto.

- **Milhas e quilômetros:** os dados de origem usam milhas. Na Silver foi criada a coluna `distancia_km` (milhas × 1,609344) e, na Gold, as faixas de distância foram entregues nas duas unidades (`gold_faixas_distancia_milhas` e `gold_faixas_distancia_km`), padronizando a unidade para leitura em quilômetros.
- **Regras de qualidade na Silver:** cada regra gera uma coluna booleana, o que permite medir quantos registros cada uma reprova antes do filtro final.
- **Execução:** os notebooks em Python precisam rodar em computação serverless ou em um cluster, pois um SQL warehouse executa apenas células SQL.

## Próximos passos

- [x] Finalizar a configuração inicial do ambiente.
- [x] Implementar a camada Bronze.
- [x] Implementar a camada Silver.
- [x] Implementar a camada Gold.
- [ ] Desenvolver os dashboards analíticos.
- [ ] Configurar a execução automatizada com Databricks Jobs.
- [ ] Documentar os resultados e as decisões técnicas.

*Projeto desenvolvido para estudo e prática de Engenharia de Dados, com foco em arquitetura Lakehouse, processamento distribuído e análise de dados utilizando Databricks.*
