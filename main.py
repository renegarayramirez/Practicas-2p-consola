if __name__ == "__main__":
    from holaMundo import Mensaje
    from operacionesMatematicas import OperacionesMatematicas
    from triangulo import Triangulo
    from rectangulo import Rectangulo
    from cuadrado import Cuadrado
    from persona import Persona

    print("este es el programa principal")
    print("elige la opción que deseas ejecutar")
    print("1. Mostrar mensaje")
    print("2. Realizar operaciones matemáticas")
    print("3. Calcular área y perímetro")
    print("4. calcular edad")
    opcion =  int(input("Ingresa el número de la opción: "))
if opcion == 1:
        
        saludo = Mensaje("Hola Mundo Programación Con Clases")
        saludo.mostrar()
elif opcion == 2:
        
        print("Ingresa el primer número:")
        num1 = float(input())
        print("Ingresa el segundo número:")
        num2 = float(input())
        operacion = OperacionesMatematicas(num1, num2)
        print("Suma:", operacion.sumar())
        print("Resta:", operacion.restar())
        print("Multiplicación:", operacion.multiplicar())
        print("División:", operacion.dividir())
elif opcion == 3:
        print("Calculadora de Figuras Geométricas")
        print("1. Rectángulo")
        print("2. Cuadrado")
        print("3. Triángulo")
        opcion_figura = input("Ingresa el número de la figura: ")
        if opcion_figura == "1":
            base = float(input("Ingresa la base del rectángulo: "))
            altura = float(input("Ingresa la altura del rectángulo: "))
            rectangulo = Rectangulo(base, altura)
            print("El área del rectángulo es:", rectangulo.area())
            print("El perímetro del rectángulo es:", rectangulo.perimetro())
        elif opcion_figura == "2":
            lado = float(input("Ingresa el lado del cuadrado: "))
            cuadrado = Cuadrado(lado)
            print("El área del cuadrado es:", cuadrado.area())
            print("El perímetro del cuadrado es:", cuadrado.perimetro())
        elif opcion_figura == "3":
            base = float(input("Ingresa la base del triángulo: "))
            altura = float(input("Ingresa la altura del triángulo: "))
            triangulo = Triangulo(base, altura)
            print("El área del triángulo es:", triangulo.area())
            print("El perímetro del triángulo es:", triangulo.perimetro(base, altura))
elif opcion == 4:

    persona1 = Persona("", 0, 0)
    persona1.nombre = input("Ingresa el nombre de la persona: ")
    persona1.anio_nacimiento = int(input("Ingresa el año de nacimiento de la persona: "))
    persona1.edad = persona1.calcular(2026, persona1.anio_nacimiento)
    print(f"la edad de {persona1.nombre} es {persona1.edad} años.")
        
else:
        print("Opción no válida. Por favor, elige una opción del 1 al 5.")


