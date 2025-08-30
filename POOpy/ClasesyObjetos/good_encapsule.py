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
        Color: {self._color}''')

    @property # Ayuda a definir el metodo "get"
    def marca(self):
        return self._marca
    @marca.setter # Ayuda a definir el metodo "set"
    def marca(self, marca):
        self._marca = marca

    @property
    def modelo(self):
        return self._modelo
    @modelo.setter
    def modelo(self, modelo):
        self._modelo = modelo

    @property
    def color(self):
        return self._color

    @color.setter
    def color(self, color):
        self._color = color


if __name__ == '__main__':
    auto1 = Automovil('Tesla', 'X', 'Blue')
    auto1.manejo()

    # Atributo de marca
    print(f'Atributo marca auto1: {auto1.marca}\n')

    auto1.marca = 'Toyota 3'
    auto1.modelo = 'As'
    auto1.color = 'Green'
    auto1.manejo()
    print(f'Atributo marca auto1: {auto1.marca}\n')

    auto2 = Automovil('Nissan', 'Tida 2', 'Blue')
    setattr(auto2, 'nuevoAtributo', 'valorAsignado')

    auto2.manejo()

# El metodo .manejo() esta usando modelo, color y marca, sin embargo no toma en cuenta
# 'nuevoAtributo' unu
    print(f'El valor del atributo nuevo es: {auto2.nuevoAtributo}')

    print(f'Atributos del auto2: {auto2.__dict__}')

    # ----------------------------------------------------------------
    coche = Automovil('Tesla', 'X', 'Blanco')
    coche.manejo()

    print(f'Atributos del coche: {coche.__dict__}')
