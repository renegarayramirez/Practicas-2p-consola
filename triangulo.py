class Triangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return (base * altura) / 2

    def perimetro(self, base, altura):
        return altura * altura + base
if __name__ == "__main__":
    print("Calculadora de Triángulo")
    base = float(input("Ingresa la base del triángulo: "))
    altura = float(input("Ingresa la altura del triángulo: "))
    triangulo = Triangulo(base, altura)
    print("El área del triángulo es:", triangulo.area())
    print("El perímetro del triángulo es:", triangulo.perimetro(base, altura))
