# Dicionario de dados

Registre aqui as colunas de samples.nyctaxi.trips e as regras aplicadas em cada camada (tipos, filtros de qualidade e colunas calculadas).

## Colunas da origem

A preencher apos rodar DESCRIBE samples.nyctaxi.trips no Databricks.

## Regras da prata

Tabela `workspace.nyctaxi.silver_trips`, criada a partir de `workspace.nyctaxi.bronze_trips`. Cada regra abaixo e aplicada e so os registros aprovados em todas permanecem.

| Regra | Condicao |
| --- | --- |
| Campos obrigatorios | datas de embarque e desembarque e CEPs de origem e destino nao nulos |
| Ordem das datas | desembarque depois do embarque |
| Duracao | entre 1 e 180 minutos |
| Distancia | entre 0,1 e 100 (milhas e km) |
| Valor | tarifa entre US$ 2,50 e US$ 500 |
| Velocidade | ate 80 (calculada em milhas por hora e em km por hora) |

## Colunas da prata

| Coluna | Tipo | Descricao |
| --- | --- | --- |
| dt_embarque | timestamp | data e hora do embarque |
| dt_desembarque | timestamp | data e hora do desembarque |
| distancia_milhas | double | distancia da corrida em milhas, arredondada a 2 casas |
| distancia_km | double | distancia em km (milhas x 1,609344), arredondada a 2 casas |
| valor_tarifa | double | valor da tarifa em dolares |
| cep_origem | string | CEP de origem |
| cep_destino | string | CEP de destino |
| dt_carga | timestamp | data e hora da carga na Bronze |
| duracao_minutos | double | duracao da corrida em minutos |
| data_embarque | date | data do embarque |
| hora_embarque | int | hora do embarque (0 a 23) |
| dia_semana_num | int | dia da semana, de 1 (segunda) a 7 (domingo) |
| dia_semana | string | nome do dia da semana |
| periodo_dia | string | Madrugada, Manha, Tarde ou Noite |
| rota | string | CEP de origem e CEP de destino |
| velocidade_mph_milhas | double | velocidade media a partir da distancia em milhas |
| valor_por_milha | double | tarifa dividida pela distancia em milhas |
| velocidade_mph_km | double | velocidade media a partir da distancia em km |
| valor_por_km | double | tarifa dividida pela distancia em km |
| dt_processamento | timestamp | data e hora do processamento na Silver |
