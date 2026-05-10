def categorize_business(row):
    """
    Classifica os estabelecimentos.
    """

    # Usa .get() para evitar erros
    shop = row.get("shop")
    amenity = row.get("amenity")
    leisure = row.get("leisure")

    # Alimentação
    if shop == "bakery":
        return "Padaria"

    if amenity == "restaurant":
        return "Restaurante"

    if amenity == "cafe":
        return "Cafeteria"

    # Saúde
    if amenity == "pharmacy":
        return "Farmácia"

    # Mercado
    if shop == "supermarket":
        return "Supermercado"

    # Pet Shop
    if shop == "pet":
        return "Pet Shop"

    # Academia
    if leisure == "fitness_centre":
        return "Academia"

    return "Outros"


def identify_opportunities(df):
    """
    Identifica categorias com baixa presença.
    """

    counts = df["category"].value_counts()

    opportunities = []

    threshold = 3

    for category, quantity in counts.items():

        if quantity < threshold:

            opportunities.append(
                f"Poucos estabelecimentos do tipo {category}"
            )

    return opportunities