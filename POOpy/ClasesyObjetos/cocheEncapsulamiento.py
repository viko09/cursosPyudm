class Automovil():

    def __init__(self, marca, modelo, color):
        self.marca = marca  # Atributo público
        self._modelo = modelo  # Atributo protegido
        self.__color = color  # Atributo privado


    def Manejo(self):
        print(f'''Se maneja el automovil ...
        Marca: {self.marca}
        Modelo: {self._modelo}
        Color: {self.__color}
        ''')


# Fuera de la clase

if __name__ == '__main__':
    # Creación de automovil
    auto1 = Automovil('Nissan', 'Tida', 'Red')
    auto1.Manejo()

    # En la creación del auto1 se accede a los "atributos que no son publicos",
    # es una mala practica, no se deberia hacer. Se puede acceder y modificar
    auto1.marca = 'Honda'
    auto1._modelo = 'Civic'
    auto1.__color = 'Orange'
    auto1.Manejo()

    # Para modificar valor
    auto1._Automovil__color = 'Orange'
    auto1.Manejo()

