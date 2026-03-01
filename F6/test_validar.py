import pytest

from validador_tabuada import validador_tabuada

def test_dois():
    assert validador_tabuada(2) == [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]

def test_cinco():
    assert validador_tabuada(5) == [5, 10, 15, 20, 25, 30, 35, 40, 45, 50]

def test_zero():
    with pytest.raises(ValueError, match="O numero deve ser entre 1 e 10"):
        validador_tabuada(0)

def test_onze():
    with pytest.raises(ValueError, match="O numero deve ser entre 1 e 10"):
        validador_tabuada(11)

def test_negativo():
    with pytest.raises(ValueError, match="O numero deve ser entre 1 e 10"):
        validador_tabuada(-1)