import pandas as pd

def limpiar_datos(df):

    print("\nValores nulos")
    print(df.isnull().sum())

    df = df.dropna()

    # Convertir fecha
    df["Fecha"] = pd.to_datetime(df["Fecha"])

    # Filtrar datos válidos
    df = df[df["Cantidad"] > 0]

    df = df[df["Precio_Unitario"] > 0]

    print("\nDatos limpios")

    return df