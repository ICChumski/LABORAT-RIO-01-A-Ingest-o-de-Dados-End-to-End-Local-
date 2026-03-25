import pandas as pd
from sqlalchemy import create_engine

# conexão com o banco (Docker)
engine = create_engine(
    "postgresql+psycopg2://postgres:123456@localhost:5432/lab01_bigdata"
)

df = pd.read_parquet("data/silver/ecommerce_silver.parquet")

print("Conectado e dados carregados!")


# DIM PRODUCT
dim_product = df[["product_id", "category_id", "category_code", "brand"]].drop_duplicates()
dim_product.to_sql("dim_product", engine, if_exists="replace", index=False)

print("dim_product carregada.")


# DIM USER
dim_user = df[["user_id"]].drop_duplicates()
dim_user.to_sql("dim_user", engine, if_exists="replace", index=False)

print("dim_user carregada.")


# DIM DATE
df["date_id"] = (
    df["event_year"].astype(str) +
    df["event_month"].astype(str).str.zfill(2) +
    df["event_day"].astype(str).str.zfill(2) +
    df["event_hour"].astype(str).str.zfill(2)
).astype(int)

dim_date = df[["date_id", "event_date", "event_year", "event_month", "event_day", "event_hour"]].drop_duplicates()

dim_date = dim_date.rename(columns={
    "event_date": "full_date",
    "event_year": "year",
    "event_month": "month",
    "event_day": "day",
    "event_hour": "hour"
})

dim_date.to_sql("dim_date", engine, if_exists="replace", index=False)

print("dim_date carregada.")


# FACT EVENTS
fact = df[["product_id", "user_id", "date_id", "event_type", "price"]]

fact.to_sql("fact_events", engine, if_exists="replace", index=False)

print("fact_events carregada.")

print("FINALIZADO COM SUCESSO")