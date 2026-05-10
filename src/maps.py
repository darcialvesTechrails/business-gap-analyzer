import folium
from folium.plugins import HeatMap
import pandas as pd


def create_map(
    df,
    latitude=-23.17106,
    longitude=-45.83911,
    radius=100,
    view_type="points"
):

    # 🔥 Garante cópia segura
    df = df.copy()

    # 🔥 Converte para número e limpa dados inválidos
    df["latitude"] = pd.to_numeric(df["latitude"], errors="coerce")
    df["longitude"] = pd.to_numeric(df["longitude"], errors="coerce")

    df = df.dropna(subset=["latitude", "longitude"])

    # 🔥 MAPA CENTRAL (SEU PONTO FIXO)
    m = folium.Map(
        location=[float(latitude), float(longitude)],
        zoom_start=14
    )

    # 🔵 CÍRCULO CENTRAL CORRETO
    folium.Circle(
        location=[float(latitude), float(longitude)],
        radius=radius,
        color="blue",
        fill=True,
        fill_opacity=0.2
    ).add_to(m)

    # 🔥 HEATMAP
    if view_type == "Heatmap":

        heat_data = df[["latitude", "longitude"]].values.tolist()
        HeatMap(heat_data).add_to(m)

    # 🔥 PONTOS INDIVIDUAIS
    else:
        for _, row in df.iterrows():

            folium.Marker(
                location=[float(row["latitude"]), float(row["longitude"])],
                popup=row.get("trade_name", "Sem nome")
            ).add_to(m)

    return m