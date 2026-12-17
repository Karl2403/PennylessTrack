import pytest
from es_aprobado import es_aprobado

# (id, entrada, resultado esperado)  -- AVL con paso 0.01
VALIDOS = [
    ("CP01 limite inf. valido", 0, False),
    ("CP02 sobre limite inf.", 0.01, False),
    ("CP03 interior suspenso", 2.5, False),
    ("CP04 bajo limite 5", 4.99, False),
    ("CP05 limite 5", 5, True),
    ("CP06 sobre limite 5", 5.01, True),
    ("CP07 interior aprobado", 7.5, True),
    ("CP08 bajo limite sup.", 9.99, True),
    ("CP09 limite sup. valido", 10, True),
]
ERROR_VALOR = [
    ("CP10 bajo limite inf.", -0.01),
    ("CP11 negativo grande", -5),
    ("CP12 sobre limite sup.", 10.01),
    ("CP13 muy grande", 100),
    ("CP14 NaN", float("nan")),
]
ERROR_TIPO = [("CP15 cadena", "7"), ("CP16 None", None)]


@pytest.mark.parametrize("id_,nota,esperado", VALIDOS, ids=[v[0] for v in VALIDOS])
def test_validos(id_, nota, esperado):
    assert es_aprobado(nota) is esperado


@pytest.mark.parametrize("id_,nota", ERROR_VALOR, ids=[v[0] for v in ERROR_VALOR])
def test_fuera_de_rango(id_, nota):
    with pytest.raises(ValueError):
        es_aprobado(nota)


@pytest.mark.parametrize("id_,nota", ERROR_TIPO, ids=[v[0] for v in ERROR_TIPO])
def test_tipo_invalido(id_, nota):
    with pytest.raises(TypeError):
        es_aprobado(nota)
