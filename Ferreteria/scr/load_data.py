import pandas as pd
import os

def cargar_datos():

    ruta = os.path.join(os.path.dirname(__file__), 'data', 'ventas.xlsx')

    df = pd.read_excel(ruta)

    # Limpiar nombres de columnas
    df.columns = df.columns.str.strip().str.replace(" ", "_")

    print("\nDatos cargados correctamente")
    print(df.head())

    print("\nColumnas:")
    print(df.columns)

    print("\nInformación de datos")
    print(df.info())

    return df