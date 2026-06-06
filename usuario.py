from persona import Persona

class Usuario(Persona):  
    def __init__(self,nombre,edad,codigo):
        super().__init__(nombre,edad)
        self.codigo = codigo
        self.libros_prestados = []

    
    def prestar_libro(self,libro):
        self.libros_prestados.append(libro)
        print("Libro agregado exitosamente")
    
    def devolver_libro(self,libro):
        self.libros_prestados.remove(libro)
        print("Libro devuelto exitosamente")

    def mostrar_libros(self):
        for libro in self.libros_prestados:
            print(libro)