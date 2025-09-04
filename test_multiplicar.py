from multiplicar import multiplicar

import pytest

def test_multiplicar_enteros():
    assert multiplicar(4, 5) == 20
    assert multiplicar(-2, -3) == 6

def test_multiplicar_decimales():
    assert multiplicar(2.5, 4) == 10.0
    assert multiplicar(-1.5, 2) == -3.0

def test_multiplicar_cero():
    assert multiplicar(0, 100) == 0
    assert multiplicar(100, 0) == 0