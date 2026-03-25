import pandas as pd

# caminho do arquivo gigante
arquivo = "data/raw/2019-Nov.csv"

print("Lendo apenas 1 milhão de linhas...")

df = pd.read_csv(
    arquivo,
    nrows=1_000_000  #limite de linhas
)

print("Salvando versão menor...")

df.to_csv("data/raw/sample_1M.csv", index=False)

print("Finalizado com sucesso!")