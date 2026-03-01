import pytest
from validador_media_notas import validador_media_notas

def test_media_simples():
    assert validador_media_notas([7, 8, 9]) == 8.0

def test_media_inteiros():
    assert validador_media_notas([10, 5, 6]) == 7.0

def test_ignora_invalida_negativa():
    assert validador_media_notas([7, 8, -1, 9]) == 8.0

def test_todas_invalidas():
    assert validador_media_notas([11, 12]) is None

def test_lista_vazia():
    assert validador_media_notas([]) is None

def test_notas_decimais():
    assert validador_media_notas([7.5, 8.5, 9.5]) == pytest.approx(8.5)