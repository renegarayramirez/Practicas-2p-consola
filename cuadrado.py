class Cuadrado:
    def __init__(self, lado):
        self.lado = lado

    def area(self):
        return self.lado * self.lado
    def perimetro(self):
        return self.lado * 4
if __name__ == "__main__":
    print("Calculadora de Cuadrado")
    lado = float(input("Ingresa el lado del cuadrado: "))
    cuadrado = Cuadrado(lado)
    print("El área del cuadrado es:", cuadrado.area())
    print("El perímetro del cuadrado es:", cuadrado.perimetro())
        