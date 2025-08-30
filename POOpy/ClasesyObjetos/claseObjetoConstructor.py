# Introducimos el constructor a nuestra clase
class Persona:

    # Constructor: Crear objeto e inicializar los valores del objeto
    def __init__(self, nombre, apellido, edad):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad

    ''' 
    Ya no utilizaremos esta función para inicializar
            def inicializar_persona(self, nombre, apellido):
            # Creamos atributos de la clase: Es comun nombrar al atributo como al parametro
            self.nombre = nombre
            self.apellido = apellido
    '''

    def mostrar_persona(self):
        print(f'''Chambiador \n
        Nombre: {self.nombre}
        Apellido: {self.apellido}
        Edad: {self.edad}''')



# Creación de objetos
if __name__ == '__main__':
    # Objeto 1
    persona1 = Persona('Viko', 'Luna', 24)
    # persona1.inicializar_persona("Viko", "Luna")  Ya no se usa esta linea cuando se usa __init__
    persona1.mostrar_persona()
    print(f'Dirección de memoria de la persona 1: {id(persona1)}')
    print(f'Dirección de memoria en Hexdadecimal de la persona 1: {hex(id(persona1))}')

    # Objeto 2
    persona2 = Persona('Liz', 'Aniceto', 25)
    # persona2.inicializar_persona("Liz", "Aniceto")
    persona2.mostrar_persona()
    print(f'Dirección de memoria de la persona 2: {id(persona2)}')
    print(f'Dirección de memoria en Hexdadecimal de la persona 2: {hex(id(persona2))}')

    