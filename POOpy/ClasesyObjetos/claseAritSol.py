class Aritmethic():
    def __init__(self, number1, number2):
        self.number1 = number1
        self.number2 = number2


    def sumar(self):
        result = self.number1 + self.number2
        print(f'Resultado de la suma: {result}')

    def restar(self):
        result = self.number1 - self.number2
        print(f'Resultado de la resta: {result}')

    def multiplicar(self):
        result = self.number1 * self.number2
        print(f'Resultado de la multiplicacion: {result}')

    def division(self):
        result = self.number1 / self.number2
        print(f'Resultado de la division: {result}')

# Main Program
if __name__ == '__main__':
    print('** Ejemplo: **')

    aritmetic1 = Aritmethic(5, 7)
    aritmetic1.sumar()
    aritmetic1.restar()
    aritmetic1.multiplicar()
    aritmetic1.division()