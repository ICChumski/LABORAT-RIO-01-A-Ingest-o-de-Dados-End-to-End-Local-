# Relatório de Qualidade de Dados

## Tamanho da base
- Linhas finais: 999508
- Colunas finais: 14

## Tipos de dados antes do tratamento
- event_time: object
- event_type: object
- product_id: int64
- category_id: int64
- category_code: object
- brand: object
- price: float64
- user_id: int64
- user_session: object

## Valores nulos antes do tratamento
- event_time: 0
- event_type: 0
- product_id: 0
- category_id: 0
- category_code: 316977
- brand: 147197
- price: 0
- user_id: 0
- user_session: 0

## Duplicatas antes do tratamento
- Linhas duplicadas: 492

## Tipos de dados depois do tratamento
- event_time: datetime64[ns, UTC]
- event_type: object
- product_id: int64
- category_id: int64
- category_code: object
- brand: object
- price: float64
- user_id: int64
- user_session: object
- event_date: object
- event_year: int32
- event_month: int32
- event_day: int32
- event_hour: int32

## Valores nulos depois do tratamento
- event_time: 0
- event_type: 0
- product_id: 0
- category_id: 0
- category_code: 0
- brand: 0
- price: 0
- user_id: 0
- user_session: 0
- event_date: 0
- event_year: 0
- event_month: 0
- event_day: 0
- event_hour: 0

## Duplicatas depois do tratamento
- Linhas duplicadas: 0

## Tratamentos realizados
- Padronização dos nomes das colunas para snake_case.
- Conversão de colunas de data e numéricas.
- Preenchimento de valores ausentes em colunas categóricas e numéricas.
- Remoção de linhas sem data válida.
- Remoção de duplicatas.
- Criação de colunas auxiliares de data.
