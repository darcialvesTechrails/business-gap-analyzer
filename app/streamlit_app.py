import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
import pandas as pd
import plotly.express as px
from streamlit_folium import st_folium
from src.maps import create_map

# =========================
# CONFIGURAÇÃO
# =========================
st.set_page_config(
    page_title="Business Gap Analyzer",
    layout="wide"
)

st.title("📊 Business Gap Analyzer")

# =========================
# CARREGAR CSV
# =========================
try:
    df = pd.read_csv("data/processed/businesses.csv")
except Exception as e:
    st.error(f"Erro ao carregar CSV: {e}")
    st.stop()

# 🔥 garantir dados válidos
df = df.dropna(subset=["latitude", "longitude"])
df["latitude"] = pd.to_numeric(df["latitude"], errors="coerce")
df["longitude"] = pd.to_numeric(df["longitude"], errors="coerce")
df = df.dropna(subset=["latitude", "longitude"])

# =========================
# PREVIEW
# =========================
st.subheader("Preview dos Dados")
st.dataframe(df.head())

st.subheader("Colunas Detectadas")
st.write(df.columns.tolist())

# =========================
# FILTRO DINÂMICO
# =========================
st.sidebar.header("Filtros")

selected_column = st.sidebar.selectbox(
    "Escolha uma coluna para filtrar",
    df.columns
)

unique_values = df[selected_column].dropna().unique()

selected_values = st.sidebar.multiselect(
    "Valores",
    unique_values,
    default=unique_values
)

filtered_df = df[df[selected_column].isin(selected_values)]

# =========================
# MAPA CONFIG
# =========================
st.sidebar.header("Mapa")

radius_m = st.sidebar.slider(
    "Raio de pesquisa (metros)",
    min_value=100,
    max_value=10000,
    value=100,   # 👈 aqui começa em 100m
    step=100
)

view_type = st.sidebar.selectbox(
    "Visualização do mapa",
    ["points", "Heatmap"]
)

# 🔥 CENTRO FIXO CORRETO
latitude = float(-23.171275)
longitude = float(-45.839929)

# =========================
# MÉTRICAS
# =========================
st.subheader("Resumo")

st.metric(
    "Total de registros",
    len(filtered_df)
)

# =========================
# GRÁFICO DINÂMICO
# =========================
st.subheader("📈 Gráfico")

chart_column = st.selectbox(
    "Escolha coluna para gráfico",
    df.columns
)

chart_data = (
    filtered_df[chart_column]
    .value_counts()
    .reset_index()
)

chart_data.columns = ["Valor", "Quantidade"]

fig = px.bar(
    chart_data,
    x="Valor",
    y="Quantidade",
    title=f"Distribuição de {chart_column}"
)

st.plotly_chart(fig, use_container_width=True)

# =========================
# DADOS FILTRADOS
# =========================
st.subheader("Dados Filtrados")
st.dataframe(filtered_df)

# =========================
# MAPA FINAL
# =========================
st.subheader("🗺️ Mapa de Oportunidades")

mapa = create_map(
    filtered_df,
    latitude,
    longitude,
    radius_m,
    view_type
)

st_folium(mapa, width=1200, height=600)