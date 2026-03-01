from validador_senha import validador_senha

def test_senha_valida():
    assert validador_senha("Abc12345") == True

def test_sem_maiuscula():
    assert validador_senha("abc12345") == False

def test_sem_minuscula():
    assert validador_senha("ABC12345") == False

def test_sem_numero():
    assert validador_senha("Abcdefgh") == False

def test_curta_demais():
    assert validador_senha("Ab1") == False

def test_senha_longa_valida():
    assert validador_senha("Abc123456") == True

def test_string_vazia():
    assert validador_senha("") == False