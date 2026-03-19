if __name__ == "__main__":
    from rectangulo import Rectangulo
    from cuadrado import Cuadrado
    from triangulo import Triangulo
    print("Calculadora de Figuras Geométricas")
    print("1. Rectángulo")
    print("2. Cuadrado")
    print("3. Triángulo")
    opcion = input("Ingresa el número de la opción: ")
    if opcion == "1":
        base = float(input("Ingresa la base del rectángulo: "))
        altura = float(input("Ingresa la altura del rectángulo: "))
        rectangulo = Rectangulo(base, altura)
        print("El área del rectángulo es:", rectangulo.area())
        print("El perímetro del rectángulo es:", rectangulo.perimetro())
    elif opcion == "2":
        lado = float(input("Ingresa el lado del cuadrado: "))
        cuadrado = Cuadrado(lado)
        print("El área del cuadrado es:", cuadrado.area())
        print("El perímetro del cuadrado es:", cuadrado.perimetro())
    elif opcion == "3":
        base = float(input("Ingresa la base del triángulo: "))
        altura = float(input("Ingresa la altura del triángulo: "))
        triangulo = Triangulo(base, altura)
        print("El área del triángulo es:", triangulo.area())
        print("El perímetro del triángulo es:", triangulo.perimetro(base, altura))
        