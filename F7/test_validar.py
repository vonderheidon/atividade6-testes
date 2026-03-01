import pytest

from validador_conversor_temperatura import validador_conversor_temperatura

def test_zero():
    assert validador_conversor_temperatura(0,"c","f") == "32F"

def test_cem():
    assert validador_conversor_temperatura(100,"c","f") == "212F"

def test_trinta_dois():
    assert validador_conversor_temperatura(32,"f","c") == "0C"

def test_duzentos_dois():
    assert validador_conversor_temperatura(212,"f","c") == "100C"

def test_quarenta_negativo():
    assert validador_conversor_temperatura(-40, "c","f") == "-40F"

def test_unidade_invalida():
    with pytest.raises(ValueError, match="Unidade inválida."):
        validador_conversor_temperatura(0,"x","z")