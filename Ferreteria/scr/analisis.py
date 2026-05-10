import matplotlib.pyplot as plt

from procesamiento import limpiar_datos
from load_data import cargar_datos
from modelo import entrenar_modelo
from recomendacion import recomendar


# =========================
# VENTAS POR PRODUCTO
# =========================
def ventas_por_producto(df):

    resumen = df.groupby("Producto")["Total"].sum().sort_values(
        ascending=False
    )

    print("\nVentas por producto")
    print(resumen)

    plt.figure(figsize=(10, 6))

    resumen.plot(kind="bar")

    plt.title("Ventas por Producto")

    plt.xlabel("Productos")

    plt.ylabel("Total de Ventas")

    plt.xticks(rotation=45)

    plt.show()


# =========================
# PRODUCTOS MAS VENDIDOS
# =========================
def productos_mas_vendidos(df):

    productos = df.groupby("Producto")["Cantidad"].sum().sort_values(
        ascending=False
    )

    print("\nProductos más vendidos")
    print(productos.head(10))

    plt.figure(figsize=(10, 6))

    productos.head(10).plot(kind="bar")

    plt.title("Productos Más Vendidos")

    plt.xlabel("Productos")

    plt.ylabel("Cantidad Vendida")

    plt.xticks(rotation=45)

    plt.show()


# =========================
# CLIENTES TOP
# =========================
def clientes_top(df):

    clientes = df.groupby("Cliente")["Total"].sum().sort_values(
        ascending=False
    )

    print("\nClientes más top")
    print(clientes.head(10))

    plt.figure(figsize=(10, 6))

    clientes.head(10).plot(kind="bar")

    plt.title("Clientes Más Top")

    plt.xlabel("Clientes")

    plt.ylabel("Total Comprado")

    plt.xticks(rotation=45)

    plt.show()


# =========================
# CATEGORIAS MAS IMPORTANTES
# =========================
def categorias_importantes(df):

    categorias = df.groupby("Categoria")["Total"].sum().sort_values(
        ascending=False
    )

    print("\nCategorías más importantes")
    print(categorias)

    plt.figure(figsize=(10, 6))

    categorias.plot(kind="bar")

    plt.title("Categorías Más Importantes")

    plt.xlabel("Categorías")

    plt.ylabel("Total de Ventas")

    plt.xticks(rotation=45)

    plt.show()


# =========================
# CLIENTES POTENCIALES
# =========================
def clientes_potenciales(df, modelo, matriz, le):

    # Obtener top 3 clientes
    top_clientes = df.groupby("Cliente")["Total"].sum().sort_values(
        ascending=False
    ).head(3)

    print("\nTres clientes potenciales")

    clientes_lista = []

    productos_lista = []

    # Obtener recomendación personalizada
    for cliente in top_clientes.index:

        recomendaciones = recomendar(
            cliente,
            modelo,
            matriz,
            le,
            top_n=1
        )

        producto = recomendaciones[0]

        clientes_lista.append(cliente)

        productos_lista.append(producto)

        print(f"\nCliente: {cliente}")

        print(f"Producto recomendado: {producto}")

    # =========================
    # GRAFICA UNICA
    # =========================
    plt.figure(figsize=(10, 6))

    plt.bar(clientes_lista, [1, 1, 1])

    # Mostrar productos recomendados
    for i in range(len(clientes_lista)):

        plt.text(
            i,
            1.02,
            productos_lista[i],
            ha='center'
        )

    plt.title(
        "Top 3 Clientes y Recomendaciones Personalizadas"
    )

    plt.xlabel("Clientes")

    plt.ylabel("Clientes Potenciales")

    plt.xticks(rotation=15)

    plt.ylim(0, 1.2)

    plt.show()


# =========================
# CARGAR DATOS
# =========================
df = cargar_datos()


# =========================
# LIMPIAR DATOS
# =========================
df = limpiar_datos(df)


# =========================
# ANALISIS
# =========================
ventas_por_producto(df)

productos_mas_vendidos(df)

clientes_top(df)

categorias_importantes(df)


# =========================
# ENTRENAR MODELO
# =========================
modelo, matriz, le = entrenar_modelo(df)

print("\nModelo listo para recomendaciones")


# =========================
# CLIENTES POTENCIALES
# =========================
clientes_potenciales(
    df,
    modelo,
    matriz,
    le
)