def validador_media_notas(notas: list) -> float:
    notas_validas = []
    for nota in notas:
        if 0 <= nota <= 10:
            notas_validas.append(nota)

    if not notas_validas:
        return None

    soma = sum(notas_validas)
    quantidade = len(notas_validas)

    return soma / quantidade