import requests
import pandas as pd


def collect_places(latitude, longitude, radius=1000):

    # Endpoint da API
    url = "https://lz4.overpass-api.de/api/interpreter"

    # Query Overpass
    query = f"""
    [out:json][timeout:25];
    (
     node["shop"](around:{radius},{latitude},{longitude});
     node["amenity"](around:{radius},{latitude},{longitude});
    );
    out body;
    """

    try:

        print("FAZENDO REQUISIÇÃO PARA API...")

        # Headers importantes
        headers = {
            "User-Agent": "business-gap-analyzer"
        }

        # Faz requisição
        response = requests.post(
            url,
            data=query,
            headers=headers,
            timeout=60
        )

        print(f"STATUS CODE: {response.status_code}")

        # Mostra resposta bruta
        print(response.text[:300])

        # Verifica erro HTTP
        response.raise_for_status()

        # Converte JSON
        data = response.json()

        rows = []

        # Percorre resultados
        for item in data.get("elements", []):

            tags = item.get("tags", {})

            rows.append({
                "name": tags.get("name", "Sem nome"),
                "corporate_name": tags.get("official_name", "Not informed"),
                "shop": tags.get("shop"),
                "amenity": tags.get("amenity"),
                "leisure": tags.get("leisure"),
                "address": tags.get("addr:street", "No address"),
                "latitude": item.get("lat"),
                "longitude": item.get("lon")
            })

        print(f"TOTAL DE LOCAIS: {len(rows)}")

        return pd.DataFrame(rows)

    except Exception as error:

        print(f"ERRO AO CONSULTAR API: {error}")

        return pd.DataFrame()