import os
import pandas as pd

# Caminhos
input_file = "data/raw/sample_1M.csv"
silver_dir = "data/silver"
report_dir = "reports"

os.makedirs(silver_dir, exist_ok=True)
os.makedirs(report_dir, exist_ok=True)


# Leitura
print("Lendo arquivo sample...")
df = pd.read_csv(input_file)

print("Leitura concluída.")
print(f"Linhas: {df.shape[0]}")
print(f"Colunas: {df.shape[1]}")


# Padronizar nomes de colunas
def to_snake_case(col):
    return (
        str(col)
        .strip()
        .lower()
        .replace(" ", "_")
        .replace("-", "_")
        .replace("/", "_")
    )

df.columns = [to_snake_case(col) for col in df.columns]


# Relatório inicial
tipos_antes = df.dtypes.astype(str)
nulos_antes = df.isnull().sum()
duplicados_antes = df.duplicated().sum()


# Conversão de tipos
# ajustar conforme os nomes reais das colunas
if "event_time" in df.columns:
    df["event_time"] = pd.to_datetime(df["event_time"], errors="coerce")

if "price" in df.columns:
    df["price"] = pd.to_numeric(df["price"], errors="coerce")

if "user_id" in df.columns:
    df["user_id"] = pd.to_numeric(df["user_id"], errors="coerce")

if "product_id" in df.columns:
    df["product_id"] = pd.to_numeric(df["product_id"], errors="coerce")


# Tratar valores ausentes
# price: preencher com mediana
if "price" in df.columns:
    df["price"] = df["price"].fillna(df["price"].median())

# brand e category_code: preencher com texto padrão
if "brand" in df.columns:
    df["brand"] = df["brand"].fillna("desconhecido")

if "category_code" in df.columns:
    df["category_code"] = df["category_code"].fillna("desconhecido")

# event_time: remover linhas sem data
if "event_time" in df.columns:
    df = df.dropna(subset=["event_time"])


# Remover duplicatas
df = df.drop_duplicates()

# Criar colunas auxiliares
if "event_time" in df.columns:
    df["event_date"] = df["event_time"].dt.date
    df["event_year"] = df["event_time"].dt.year
    df["event_month"] = df["event_time"].dt.month
    df["event_day"] = df["event_time"].dt.day
    df["event_hour"] = df["event_time"].dt.hour

# Estatísticas
tipos_depois = df.dtypes.astype(str)
nulos_depois = df.isnull().sum()
duplicados_depois = df.duplicated().sum()


# Salvar parquet
parquet_file = os.path.join(silver_dir, "ecommerce_silver.parquet")
df.to_parquet(parquet_file, index=False)

print(f"Arquivo Silver salvo em: {parquet_file}")

# Gerar relatório markdown
report_file = os.path.join(report_dir, "relatorio_qualidade.md")

with open(report_file, "w", encoding="utf-8") as f:
    f.write("# Relatório de Qualidade de Dados\n\n")
    f.write("## Tamanho da base\n")
    f.write(f"- Linhas finais: {df.shape[0]}\n")
    f.write(f"- Colunas finais: {df.shape[1]}\n\n")

    f.write("## Tipos de dados antes do tratamento\n")
    for col, tipo in tipos_antes.items():
        f.write(f"- {col}: {tipo}\n")
    f.write("\n")

    f.write("## Valores nulos antes do tratamento\n")
    for col, qtd in nulos_antes.items():
        f.write(f"- {col}: {qtd}\n")
    f.write("\n")

    f.write("## Duplicatas antes do tratamento\n")
    f.write(f"- Linhas duplicadas: {duplicados_antes}\n\n")

    f.write("## Tipos de dados depois do tratamento\n")
    for col, tipo in tipos_depois.items():
        f.write(f"- {col}: {tipo}\n")
    f.write("\n")

    f.write("## Valores nulos depois do tratamento\n")
    for col, qtd in nulos_depois.items():
        f.write(f"- {col}: {qtd}\n")
    f.write("\n")

    f.write("## Duplicatas depois do tratamento\n")
    f.write(f"- Linhas duplicadas: {duplicados_depois}\n\n")

    f.write("## Tratamentos realizados\n")
    f.write("- Padronização dos nomes das colunas para snake_case.\n")
    f.write("- Conversão de colunas de data e numéricas.\n")
    f.write("- Preenchimento de valores ausentes em colunas categóricas e numéricas.\n")
    f.write("- Remoção de linhas sem data válida.\n")
    f.write("- Remoção de duplicatas.\n")
    f.write("- Criação de colunas auxiliares de data.\n")

print(f"Relatório salvo em: {report_file}")
print("Processamento Silver finalizado com sucesso.")