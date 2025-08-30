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

# Para no definir get y set de manera explícita-
# podemos usar el "decorador" de property de la siguiente manera

    # def get_marca(self):
    #     return self._marca

    @property # Ayuda a definir el metodo "get"
    def marca(self):
        return self._marca

    # Modificamos el valor
    # def set_marca(self, marca):
    #     self._marca = marca
    @marca.setter

    # Leemos el valor
    @property
    def modelo(self):
        return self._modelo

    # Modificamos el valor
    # def set_modelo(self, modelo):
    #     self._modelo = modelo

    @modelo.setter

    @property
    # Leemos el valor
    def color(self):
        return self._color

    # Modificamos el valor
    @color.setter
    # def set_color(self, color):
    #     self._color = color

# Main
if __name__ == '__main__':
    # Creamos automovil
    auto1 = Automovil('Tesla', 'X', 'Blue')
    auto1.manejo()

    auto1.marca = 'Toyota'
    auto1.modelo = 'Yaris'
    auto1.color = 'Orange'

    auto1.manejo()

    # Atributo de marca
    print(f'Atributo marca auto1: {auto1.marca}\n')
