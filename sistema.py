def calcular_frete(valor_compra, distancia):
    if valor_compra < 0 or distancia < 0:
        raise ValueError("Valores negativos não permitidos")

    if valor_compra >= 200:
        return 0

    if distancia <= 50:
        return 15

    return 30
