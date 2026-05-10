from geopy.geocoders import Nominatim

# Cria conexão com OpenStreetMap
geolocator = Nominatim(user_agent="business_gap_analyzer")


def get_coordinates(address):

    try:

        # Busca endereço
        location = geolocator.geocode(address)

        # Debug
        print(location)

        # Verifica resultado
        if location:
            return location.latitude, location.longitude

    except Exception as error:
        print(f"Erro: {error}")

    return None, None