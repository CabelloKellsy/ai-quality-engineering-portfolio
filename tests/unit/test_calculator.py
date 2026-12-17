# Importamos la función que queremos probar desde el módulo calculator.
from fundamentals.calculator import add_numbers


def test_add_numbers():
    # Llamamos a la función con dos números de prueba: 2 y 3.
    result = add_numbers(2, 3)

    # Verificamos que el resultado obtenido sea igual a 5.
    assert result == 5


def test_add_numbers_with_negative():
    # Llamamos a la función con un número positivo y uno negativo: 5 y -2.
    result = add_numbers(5, -2)

    # Verificamos que el resultado obtenido sea igual a 3.
    assert result == 3


def test_add_numbers_with_zero():
    # Llamamos a la función con un número y cero: 7 y 0.
    result = add_numbers(7, 0)

        # Verificamos que el resultado obtenido sea igual a 7.
    assert result == 7

