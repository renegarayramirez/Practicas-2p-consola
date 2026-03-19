
class Rectangulo:
    def __init__(self, base, altura):   
        self.base = base
        self.altura = altura
    def area(self):
        return self.base * self.altura
    def perimetro(self):
        return 2 * (self.base + self.altura)
if __name__ == "__main__":
    print("Calculadora de Rectángulo")
    base = float(input("Ingresa la base del rectángulo: "))
    altura = float(input("Ingresa la altura del rectángulo: "))
    rectangulo = Rectangulo(base, altura)
    print("El área del rectángulo es:", rectangulo.area())
    print("El perímetro del rectángulo es:", rectangulo.perimetro())