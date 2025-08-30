# Creación de clase aritmetica
class operacionesAritmeticas():
    def __init__(self, numero1, numero2):
        self._numero1 = numero1
        self._numero2 = numero2

    @property
    def sumar(self):
        return self._sumar

    @sumar.setter

    def restar(self):
        self.resta = self.numero1 - self.numero2
        print(f'Resta: {self.numero1} - {self.numero2} = {self.resta}')

    def multiplicar(self):
        self.multiplicar = self.numero1 * self.numero2
        print(f'Multiplicación: {self.numero1} * {self.numero2} = {self.multiplicar}')

    def dividir(self):
        self.dividir = self.numero1 / self.numero2
        print(f'Division: {self.numero1} / {self.numero2} = {self.dividir}')


if __name__ == '__main__':
    n1 = int(input('Ingrese el numero 1: '))
    n2 = int(input('Ingrese el numero 2: '))

    # Objeto 1
    operador1 = operacionesAritmeticas(n1, n2)
    operador1.sumar()
    operador1.restar()
    operador1.multiplicar()
    operador1.dividir()

    print('+-'*16)

    n3 = int(input('Ingrese el numero 3: '))
    n4 = int(input('Ingrese el numero 4: '))

    # Objeto 2
    operador2 = operacionesAritmeticas(n3, n4)
    operador2.sumar()
    operador2.restar()
    operador2.multiplicar()
    operador2.dividir()
