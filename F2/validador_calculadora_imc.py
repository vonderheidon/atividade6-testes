def validador_calculadora_imc(peso: float, altura: float) -> float:
    if altura <= 0 or peso <= 0:
        raise ValueError("Os valores devem ser positivos")
    resultado = peso / (altura ** 2)
    return resultado