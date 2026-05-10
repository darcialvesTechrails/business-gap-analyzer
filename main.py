import os

from src.collector import collect_places
from src.cleaning import clean_data
from src.analysis import categorize_business

print("INICIO DO PROGRAMA")

# Coordenadas fixas da Vila Tesouro
latitude = -23.17106
longitude = -45.83911

print("COORDENADAS DEFINIDAS")

# Coletando dados
_df = collect_places(latitude, longitude)

print("DADOS COLETADOS")

# Verifica se veio vazio
if _df.empty:

    print("Nenhum dado retornado pela API.")

    exit()

# Limpeza

_df = clean_data(_df)

print("DADOS LIMPOS")

# Categorias
_df["category"] = _df.apply(
    categorize_business,
    axis=1
)

print("CATEGORIAS CRIADAS")

# Cria pasta automaticamente
os.makedirs(
    "data/processed",
    exist_ok=True
)

print("PASTA CRIADA")

# Salva CSV
_df.to_csv(
    "data/processed/businesses.csv",
    index=False
)

print("CSV SALVO COM SUCESSO")