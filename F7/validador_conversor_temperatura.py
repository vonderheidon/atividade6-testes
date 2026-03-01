def validador_conversor_temperatura(temp:int, de:str, para:str) -> str:
    de = de.upper()
    para = para.upper()

    if de == "C" and para == "F":
        resultado = (temp * 9 / 5) + 32
    elif de == "F" and para == "C":
        resultado = (temp - 32) * 5 / 9
    elif de == para:
        resultado = temp
    else:
        raise ValueError("Unidade inválida.")

    return f"{resultado:.0f}{para}"