class Mensaje:
    def __init__(self, texto):
        self.texto = texto
    
    def mostrar(self):
        print(self.texto)

if __name__ == "__main__":
    saludo = Mensaje("Hola Mundo Programación Con Clases")
    saludo.mostrar()
