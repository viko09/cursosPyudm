class Automovil():
    def __init__(self, marca, modelo, color):
        # Atributos protegidos.
        self._marca = marca
        self._modelo = modelo
        self._color = color


    def manejo(self):
        print(f'''Se maneja el automovil ...
        Marca: {self._marca}
        Modelo: {self._modelo}
        Color: {self._color}
        ''')

    # Leemos el valor
    def get_marca(self):
        return self._marca

    # Modificamos el valor
    def set_marca(self, marca):
        self._marca = marca

    # Leemos el valor
    def get_modelo(self):
        return self._modelo

    # Modificamos el valor
    def set_modelo(self, modelo):
        self._modelo = modelo

    # Leemos el valor
    def get_color(self):
        return self._color

    # Modificamos el valor
    def set_color(self, color):
        self._color = color


# Main
if __name__ == '__main__':
    # Creamos automovil
    auto1 = Automovil('Tesla', 'X', 'Blue')
    auto1.manejo()

    auto1.set_marca('Toyota')
    auto1.set_modelo("Yaris")
    auto1.set_color('Orange')

    auto1.manejo()
