def validador_troco(valor_compra: float, valor_pago: float) -> dict:
    if valor_compra <= 0 or valor_pago <= 0:
        raise ValueError("Valores devem ser maiores que zero")

    if valor_pago < valor_compra:
        raise ValueError("Valor pago menor que o valor da compra")

    troco_centavos = int(round((valor_pago - valor_compra) * 100))

    if troco_centavos == 0:
        return {}

    cedulas_moedas = [10000, 5000, 2000, 1000, 500, 200, 100, 50, 25, 10, 5, 1]

    mapeamento = {
        10000: 100, 5000: 50, 2000: 20, 1000: 10, 500: 5, 200: 2,
        100: 1, 50: 0.50, 25: 0.25, 10: 0.10, 5: 0.05, 1: 0.01
    }

    resultado = {}

    for valor in cedulas_moedas:
        if troco_centavos >= valor:
            quantidade = troco_centavos // valor
            troco_centavos %= valor
            resultado[mapeamento[valor]] = quantidade

    return resultado