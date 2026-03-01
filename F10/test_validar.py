import pytest
from validador_troco import validador_troco

def test_troco_cinquenta():
    assert validador_troco(50, 100) == {50: 1}

def test_troco_vinte():
    assert validador_troco(30, 50) == {20: 1}

def test_troco_sete():
    assert validador_troco(43, 50) == {5: 1, 2: 1}

def test_troco_quebrado():
    assert validador_troco(47.50, 50) == {2: 1, 0.50: 1}

def test_valor_insuficiente():
    with pytest.raises(ValueError, match="Valor pago menor que o valor da compra"):
        validador_troco(60, 50)

def test_valores_zero():
    with pytest.raises(ValueError, match="Valores devem ser maiores que zero"):
        validador_troco(0, 0)