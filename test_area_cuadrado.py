from area_cuadrado import area_cuadrado


def test_area_cuadrado_valores_normales():
    assert area_cuadrado(5) == 25


def test_area_cuadrado_con_decimales():
    assert area_cuadrado(2.5) == 6.25


def test_area_cuadrado_lado_cero():
    assert area_cuadrado(0) == 0
