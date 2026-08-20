from area_triangulo import area_triangulo


def test_area_triangulo_valores_normales():
    assert area_triangulo(10, 5) == 25.0


def test_area_triangulo_con_decimales():
    assert area_triangulo(4.5, 2) == 4.5


def test_area_triangulo_base_o_altura_cero():
    assert area_triangulo(0, 10) == 0
    assert area_triangulo(10, 0) == 0
