class Libro:
    def __init__(self,titulo,autor):
        self.__titulo = titulo
        self.__autor = autor
        self.__disponible = True



    def get_titulo(self):
        return self.__titulo
    
    def get_autor(self):
        return self.__autor
    
    def get_disponible(self):
        return self.__disponible
    
    def set_disponible(self,disponible):
        self.__disponible = disponible
        

    def prestar_libro(self):
        if self.__disponible:
            self.__disponible = False
            return True
        return False

    def devolver_libro(self):
        self.__disponible = True