from validador_par_impar import validador_par_impar

def test_par():
    assert validador_par_impar(2) == True

def test_impar():
    assert validador_par_impar(5) == False

def test_zero():
    assert validador_par_impar(0) == True

def test_negativo():
    assert validador_par_impar(-1) == False