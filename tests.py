import pytest
import sympy as sp
from EDOH_Orden4 import ecuacion_diferencial, polinomio_caracteristico, raices_polinomio, orden


def test_ecuacion_diferencial_orden_1(monkeypatch):
    # y' + y = 0
    inputs = iter(["1", "1"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    ec = ecuacion_diferencial(None, None, 1)

    x = sp.symbols('x')
    y = sp.Function('y')(x)

    expected = sp.Eq(y.diff(x) + y, 0)
    assert ec == expected


def test_ecuacion_diferencial_orden_2(monkeypatch):
    # y'' + 2y' + y = 0
    inputs = iter(["1", "2", "1"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    ec = ecuacion_diferencial(None, None, 2)

    x = sp.symbols('x')
    y = sp.Function('y')(x)

    expected = sp.Eq(y.diff(x,2) + 2*y.diff(x) + y, 0)
    assert ec == expected


def test_ecuacion_diferencial_coeficientes_cero(monkeypatch):
    # 0y'' + 0y' + y = 0
    inputs = iter(["0", "0", "1"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    ec = ecuacion_diferencial(None, None, 2)

    x = sp.symbols('x')
    y = sp.Function('y')(x)

    expected = sp.Eq(y, 0)
    assert ec == expected



def test_polinomio_caracteristico_orden_1():
    x = sp.symbols('x')
    y = sp.Function('y')(x)

    ec = sp.Eq(y.diff(x) + y, 0)
    pol = polinomio_caracteristico(ec, 1)

    m = sp.symbols('m')
    assert pol == m + 1


def test_polinomio_caracteristico_orden_2():
    x = sp.symbols('x')
    y = sp.Function('y')(x)

    ec = sp.Eq(y.diff(x,2) + 2*y.diff(x) + y, 0)
    pol = polinomio_caracteristico(ec, 2)

    m = sp.symbols('m')
    assert pol.expand() == m**2 + 2*m + 1


def test_polinomio_caracteristico_raiz_doble():
    x = sp.symbols('x')
    y = sp.Function('y')(x)

    ec = sp.Eq(y.diff(x,2) - 2*y.diff(x) + y, 0)
    pol = polinomio_caracteristico(ec, 2)

    m = sp.symbols('m')
    assert pol.expand() == m**2 - 2*m + 1


def test_main_orden_1(monkeypatch):
    # Orden 1: y' + y = 0
    inputs = iter(["1", "1", "1"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    orden_ec = 1
    ec = ecuacion_diferencial(None, None, orden(orden_ec))
    pol = polinomio_caracteristico(ec, orden_ec)
    raices = raices_polinomio(pol)

    assert raices == { -1: 1 }


def test_main_raiz_doble(monkeypatch):
    # y'' - 2y' + y = 0  → (m-1)^2
    inputs = iter(["1", "-2", "1"])   # SOLO coeficientes
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    orden_ec = 2
    ec = ecuacion_diferencial(None, None, orden(orden_ec))
    pol = polinomio_caracteristico(ec, orden_ec)
    raices = raices_polinomio(pol)

    assert raices == {1: 2}



def test_main_raices_complejas(monkeypatch):
    # y'' + y = 0  → m^2 + 1
    inputs = iter(["1", "0", "1"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    orden_ec = 2
    ec = ecuacion_diferencial(None, None, orden(orden_ec))
    pol = polinomio_caracteristico(ec, orden_ec)
    raices = raices_polinomio(pol)

    assert raices == {sp.I:1, -sp.I:1}

