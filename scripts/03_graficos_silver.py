import os
import pandas as pd
import matplotlib.pyplot as plt

# Caminhos
input_file = "data/silver/ecommerce_silver.parquet"
output_dir = "reports/graficos"

os.makedirs(output_dir, exist_ok=True)

# Ler dados
df = pd.read_parquet(input_file)

print("Dados carregados!")


# GRÁFICO 1 - eventos por tipo
df["event_type"].value_counts().plot(kind="bar")
plt.title("Eventos por tipo")
plt.xlabel("Tipo")
plt.ylabel("Quantidade")
plt.tight_layout()
plt.savefig(f"{output_dir}/grafico_1_eventos.png")
plt.close()


# GRÁFICO 2 - top 10 marcas
df["brand"].value_counts().head(10).plot(kind="bar")
plt.title("Top 10 marcas")
plt.xlabel("Marca")
plt.ylabel("Quantidade")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(f"{output_dir}/grafico_2_marcas.png")
plt.close()

# GRÁFICO 3 - top categorias
df["category_code"].value_counts().head(10).plot(kind="bar")
plt.title("Top 10 categorias")
plt.xlabel("Categoria")
plt.ylabel("Quantidade")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(f"{output_dir}/grafico_3_categorias.png")
plt.close()


# GRÁFICO 4 - distribuição de preço
df["price"].plot(kind="hist", bins=50)
plt.title("Distribuição de preços")
plt.xlabel("Preço")
plt.ylabel("Frequência")
plt.tight_layout()
plt.savefig(f"{output_dir}/grafico_4_preco.png")
plt.close()


# GRÁFICO 5 - eventos por hora
df["event_hour"].value_counts().sort_index().plot(kind="bar")
plt.title("Eventos por hora")
plt.xlabel("Hora")
plt.ylabel("Quantidade")
plt.tight_layout()
plt.savefig(f"{output_dir}/grafico_5_hora.png")
plt.close()

print("Gráficos gerados com sucesso!")