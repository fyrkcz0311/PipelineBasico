def area_cuadrado(lado):
    return lado * lado


if __name__ == "__main__":
    lado = float(input("Ingresa el lado del cuadrado: "))
    print(f"El area del cuadrado es: {area_cuadrado(lado)}")
