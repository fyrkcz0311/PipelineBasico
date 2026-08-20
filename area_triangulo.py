def area_triangulo(base, altura):
    return (base * altura) / 2


if __name__ == "__main__":
    base = float(input("Ingresa la base del triangulo: "))
    altura = float(input("Ingresa la altura del triangulo: "))
    print(f"El area del triangulo es: {area_triangulo(base, altura)}")
    
