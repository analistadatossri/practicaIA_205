class Persona:
    def __init__(self,nombre,edad):
        self.nombre = nombre
        self.edad = edad
        

    def mostarInfo(self):
        print("Nombre: ", self.nombre)
        print("Edad: ", self.edad)