from validador_cpf import validador_cpf

def test_cpf_valido():
    assert validador_cpf("12345678909") == True

def test_cpf_invalido():
    assert validador_cpf("1234567890") == False

def test_cpf_caracteres_especiais():
    assert validador_cpf("123.456.789-09") == False

def test_cpf_nao_numeros():
    assert validador_cpf("abcdefghijk") == False

def test_cpf_valido2():
    assert validador_cpf("11111111111") == True

def test_cpf_vazio():
    assert validador_cpf("") == False