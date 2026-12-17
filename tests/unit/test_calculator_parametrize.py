# Importamos la función que queremos probar desde el módulo calculator.
import pytest

from fundamentals.calculator import add_numbers


# @pytest.mark.parametrize: indica que ejecutaremos una misma prueba con diferentes datos
@pytest.mark.parametrize(
    "a, b, expected",  # Parametros que se pasarán a la función de prueba

    # Lista de tuplas con los valores de prueba y el resultado esperado
    [
        (2, 3, 5),
        (5, -2, 3),
        (7, 0, 7),
        (-4, -6, -10),
        (0, 0, 0),
        (2.5, 3.5, 6.0),
    ],
)
def test_add_numbers(a, b, expected):
    # Llamamos a la función con los parámetros de prueba.
    result = add_numbers(a, b)

    # Verificamos que el resultado obtenido sea igual al esperado.
    assert result == expected

# ¡Fíjate! Ahora tienes seis escenarios de prueba utilizando una sola función.
# tests/test_calculatorParametrize.py::test_add_numbers[2-3-5] PASSED                                                                                                                                               [ 44%]
# tests/test_calculatorParametrize.py::test_add_numbers[5--2-3] PASSED                                                                                                                                              [ 55%]
# tests/test_calculatorParametrize.py::test_add_numbers[7-0-7] PASSED                                                                                                                                               [ 66%]
# tests/test_calculatorParametrize.py::test_add_numbers[-4--6--10] PASSED                                                                                                                                           [ 77%]
# tests/test_calculatorParametrize.py::test_add_numbers[0-0-0] PASSED                                                                                                                                               [ 88%]
# tests/test_calculatorParametrize.py::test_add_numbers[2.5-3.5-6.0] PASSED                      
# 
# Con parametrización: Una función de test, Datos centralizados, Mantenimiento sencillo, Más reutilización, mas escalable
#                                                                                                                      [100%]
