def validador_tabuada(num:int) -> list[int]:
    if num <= 0 or num > 10:
        raise ValueError("O numero deve ser entre 1 e 10")
    resultado = []
    for i in range (1, 11):
        resultado.append(num * i)
    return resultado