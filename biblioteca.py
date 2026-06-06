class Biblioteca:
    def __init__(self):
        self.libros = []
        self.usuarios = []

    def agregar_libro(self,libro):
        self.libros.append(libro)
        print("Libro agregado exitosamente")

    def eliminar_libro(self,libro):
        self.libros.remove(libro)
        print("Libro eliminado exitosamente")

    def mostrar_libros(self):
        for libro in self.libros:
            print(libro.get_titulo())

    def buscar_libro(self,titulo):
        for libro in self.libros:
            if libro.get_titulo() == titulo:
                return libro
        return None

    def mostar_libros_disponibles(self):
        for libro in self.libros:
            if libro.get_disponible():
                print(libro.get_titulo())

    def agregar_usuario(self,usuario):
        self.usuarios.append(usuario)
        print("Usuario agregado exitosamente")            

    def funcionPrueba():
        print("Funcion de prueba de modificacion")
        