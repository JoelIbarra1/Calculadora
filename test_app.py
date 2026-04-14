from app import suma

def test_suma():
    assert suma(2, 3) == 5
    assert suma(-1, 1) == 0

def test_suma_error():
    # Esta prueba fallará si cambias el resultado esperado
    assert suma(10, 10) == 20