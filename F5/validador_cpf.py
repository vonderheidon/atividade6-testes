def validador_cpf(cpf:str) -> bool:
    if len(cpf) == 11 and cpf.isdigit():
        return True
    return False
