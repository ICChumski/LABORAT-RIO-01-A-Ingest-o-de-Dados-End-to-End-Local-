# LABORATÓRIO 01-A: Ingestão de Dados End-to-End (Local)

Universidade de São Paulo - USP  
Curso de Especialização Engenharia de Dados e Big Data  
Disciplina de Modelagem de Dados  
Março/2026

## Objetivo

Este projeto tem como objetivo implementar um pipeline de dados baseado na arquitetura Medallion (Raw → Silver → Gold), utilizando uma base pública de e-commerce com grande volume de dados.

O fluxo contempla ingestão, tratamento, padronização, armazenamento em Parquet e carga em banco PostgreSQL, permitindo análises através de consultas SQL.

## Arquitetura

Fluxo do pipeline:

Fonte CSV (Kaggle)
        ↓
Python (Ingestão)
        ↓
Camada RAW
        ↓
Python (Tratamento)
        ↓
Camada SILVER (Parquet)
        ↓
Python (Carga)
        ↓
PostgreSQL (Camada GOLD)
        ↓
Consultas SQL

## Base de dados utilizada

Dataset: E-commerce Behavior Data from Multi Category Store
Fonte: Kaggle

Características:

Dados de comportamento de usuários em e-commerce
Eventos: view, cart, purchase
Grande volume de dados (milhões de registros)

Devido ao tamanho da base original (~8GB), foi utilizada uma amostra de 1 milhão de linhas, suficiente para simular um cenário de Big Data.

## Estrutura do projeto

Lab01_PART1_NUSP/
├── data/
│   ├── raw/
│   │   ├── 2019-Nov.csv
│   │   └── sample_1M.csv
│   └── silver/
│       └── ecommerce_silver.parquet
│
├── reports/
│   ├── relatorio_qualidade.md
│   └── graficos/
│
├── scripts/
│   ├── 01_raw_sample.py
│   ├── 02_silver_processing.py
│   ├── 03_graficos_silver.py
│   └── 04_load_gold.py
│
├── sql/
│   ├── create_tables.sql
│   └── business_queries.sql
│
├── requirements.txt
└── README.md

## Camada RAW

Leitura do CSV original
Geração de amostra de 1 milhão de registros
Armazenamento sem alteração

Arquivo:

data/raw/sample_1M.csv

## Camada SILVER (Tratamento)

Foram realizados os seguintes tratamentos:

Padronização de colunas para snake_case
Conversão de tipos (datas e números)
Tratamento de valores nulos
Remoção de duplicatas
Criação de colunas auxiliares (ano, mês, dia, hora)

Persistência:

data/silver/ecommerce_silver.parquet

## Relatório de Qualidade

Foi gerado um relatório contendo:

Tipos de dados
Quantidade de valores nulos
Duplicatas
Estatísticas básicas

Arquivo:

reports/relatorio_qualidade.md

## Gráficos (Camada Silver)

Foram gerados 5 gráficos:

1. Eventos por tipo

Mostra a distribuição dos tipos de interação dos usuários.
![Eventos](reports/graficos/grafico_1_eventos.png)


2. Top 10 marcas

Identifica as marcas mais frequentes.
![Eventos](reports/graficos/grafico_2_marcas.png)


3. Top 10 categorias

Apresenta as categorias com maior volume de eventos.
![Eventos](reports/graficos/grafico_3_categorias.png)


4. Distribuição de preços

Mostra a concentração dos valores dos produtos.
![Eventos](reports/graficos/grafico_4_preco.png)


5. Eventos por hora

Identifica os horários de maior atividade dos usuários.
![Eventos](reports/graficos/grafico_5_hora.png)




## Camada GOLD (PostgreSQL)

Os dados foram modelados utilizando um modelo dimensional simples:

Tabelas
dim_product
product_id
category_id
category_code
brand
dim_user
user_id
dim_date
date_id
full_date
year
month
day
hour
fact_events
product_id
user_id
date_id
event_type
price

## Consultas de Negócio

1. Tipo de evento mais comum

Identifica o comportamento predominante dos usuários.

2. Produtos mais visualizados

Permite identificar os produtos com maior interesse.

3. Marcas com mais compras

Avalia o desempenho das marcas.

4. Horários com maior atividade

Ajuda a entender padrões de uso.

5. Ticket médio

Mede o valor médio das compras realizadas.

## Dicionário de Dados

Coluna	          Descrição
event_time	      Data e hora do evento
event_type	      Tipo de evento
product_id	      Identificador do produto
category_id	      Identificador da categoria
category_code	  Categoria textual
brand	          Marca do produto
price	          Preço
user_id	          Identificador do usuário
user_session	  Sessão do usuário

## Problemas de Qualidade

Valores nulos em brand e category_code
Datas originalmente como texto
Duplicatas
Base muito grande (necessidade de amostragem)

## Instruções de Execução

1. Instalar dependências
pip install -r requirements.txt
2. Gerar amostra
python scripts/01_raw_sample.py
3. Processar Silver
python scripts/02_silver_processing.py
4. Gerar gráficos
python scripts/03_graficos_silver.py
5. Subir PostgreSQL (Docker)
docker run --name postgres-lab -e POSTGRES_PASSWORD=123456 -p 5432:5432 -d postgres:15
6. Criar banco
docker exec -it postgres-lab psql -U postgres -c "CREATE DATABASE lab01_bigdata;"
7. Criar tabelas
docker exec -i postgres-lab psql -U postgres -d lab01_bigdata < sql/create_tables.sql
8. Carregar dados
python scripts/04_load_gold.py

## Considerações Finais

O projeto demonstrou a aplicação prática de conceitos de engenharia de dados, incluindo ingestão, tratamento, modelagem e análise de dados em um cenário de e-commerce com grande volume de registros.

Foram utilizados Python, Parquet e PostgreSQL para construção de um pipeline completo, seguindo boas práticas de organização e arquitetura de dados.