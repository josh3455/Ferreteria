def recomendar(cliente, modelo, matriz, le, top_n=3):

    # Verificar si el cliente existe
    if cliente not in matriz.index:
        return "Cliente no existe"

    # Obtener vector del cliente
    vector = matriz.loc[cliente].values.reshape(1, -1)

    # Buscar clientes similares
    distancias, indices = modelo.kneighbors(
        vector,
        n_neighbors=top_n + 1
    )

    # Clientes parecidos
    vecinos = matriz.index[indices.flatten()[1:]]

    # Promedio de productos comprados
    recomendaciones = matriz.loc[vecinos].mean().sort_values(
        ascending=False
    )

    # Convertir IDs a nombres de productos
    productos = le.inverse_transform(
        recomendaciones.index.astype(int)
    )

    return productos[:top_n]