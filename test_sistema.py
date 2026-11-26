import pytest
from sistema import calcular_frete


def test_frete_gratis():
    assert calcular_frete(200, 20) == 0


def test_frete_curta_distancia():
    assert calcular_frete(100, 30) == 15


def test_frete_longa_distancia():
    assert calcular_frete(100, 80) == 30


def test_valor_negativo():
    with pytest.raises(ValueError):
        calcular_frete(-10, 20)


def test_distancia_negativa():
    with pytest.raises(ValueError):
        calcular_frete(100, -5)
