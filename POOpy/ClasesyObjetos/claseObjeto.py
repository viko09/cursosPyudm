# Definimos una clase
class personaPrincipal:
    def inicializar_persona(self, nombre, apellido):
        # Creamos atributos de la clase: Es comun nombrar al atributo como al parametro
        self.nombre = nombre
        self.apellido = apellido

    def mostrar_persona(self):
        print(f'''Chambiador \n
        Nombre: {self.nombre}
        Apellido: {self.apellido}''')


# Creación de objetos
if __name__ == '__main__':
    # Objeto 1
    persona1 = personaPrincipal()  # Creamos un objeto vacio en memoria
    persona1.inicializar_persona("Viko", "Luna")
    persona1.mostrar_persona()

    # Objeto 2
    persona2 = personaPrincipal()  # Creamos un objeto vacio en memoria
    persona2.inicializar_persona("Liz", "Aniceto")
    persona2.mostrar_persona()
    