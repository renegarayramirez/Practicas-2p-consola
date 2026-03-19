class Persona:
    def __init__(self, nombre, edad, anio_nacimiento):
        self.nombre = nombre
        self.edad = edad
        self.anio_nacimiento = anio_nacimiento

    def calcular(self, anio_actual, anio_nacimiento):
        self.edad = anio_actual - anio_nacimiento
        return self.edad
        

    
