def clean_data(df):
    """
    Limpa e organiza os dados.
    """

    # Verifica se DataFrame está vazio
    if df.empty:

        print("DataFrame vazio.")

        return df

    # Verifica se coluna existe
    if "name" not in df.columns:

        print("Coluna 'name' não encontrada.")

        return df

    # Remove duplicados
    df = df.drop_duplicates()

    # Remove linhas sem nome
    df = df.dropna(subset=["name"])

    # Preenche valores vazios
    df = df.fillna("unknown")

    return df