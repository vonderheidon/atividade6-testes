def validador_contador_vogais(texto:str) -> int:
    vogais = "aeiouAEIOUáéíóúÁÉÍÓÚâêîôûÂÊÎÔÛàèìòùÀÈÌÒÙãõÃÕ"
    contador_vogais = 0
    for letra in texto:
        if letra in vogais:
            contador_vogais += 1
    return contador_vogais