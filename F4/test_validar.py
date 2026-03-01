from validador_contador_vogais import validador_contador_vogais

def test_palavra_python():
    assert validador_contador_vogais("python") == 1

def test_palavra_AEIOU():
    assert validador_contador_vogais("AEIOU") == 5

def test_palavra_bcdfg():
    assert validador_contador_vogais("bcdfg") == 0

def test_palavra_Ola_Mundo():
    assert validador_contador_vogais("Olá Mundo") == 4

def test_string_vazia():
    assert validador_contador_vogais("") == 0

def test_string_inteiros():
    assert validador_contador_vogais("123") == 0