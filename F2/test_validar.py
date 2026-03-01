import pytest

from validador_calculadora_imc import validador_calculadora_imc

def test_vinte_dois():
    assert validador_calculadora_imc(70.0, 1.75) == pytest.approx(22.86, abs=0.05)

def test_dezenove():
    assert validador_calculadora_imc(50.0, 1.60) == pytest.approx(19.53, abs=0.05)

def test_peso_zero():
    with pytest.raises(ValueError, match="Os valores devem ser positivos"):
        validador_calculadora_imc(0.0, 1.60)

def test_altura_zero():
    with pytest.raises(ValueError, match="Os valores devem ser positivos"):
        validador_calculadora_imc(70.0, 0)

def test_peso_negativo():
    with pytest.raises(ValueError, match="Os valores devem ser positivos"):
        validador_calculadora_imc(70.0, -1)