from validador_maior_tres import validador_maior_tres

def test_oito():
    assert validador_maior_tres(5, 2, 8) == 8

def test_dez():
    assert validador_maior_tres(10, 10, 5) == 10

def test_um_negativo():
    assert validador_maior_tres(-1, -5, -3) == -1

def test_sete():
    assert validador_maior_tres(7, 7, 7) == 7

def test_tres_ponto_um():
    assert validador_maior_tres(2.5, 3.1, 1.9) == 3.1