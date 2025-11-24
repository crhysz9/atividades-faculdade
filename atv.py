class Transporte:
    def mover(self):
        return 'O transporte está se movendo.'
    
class Moto(Transporte):

    def mover(self):
        return 'A moto está acelerando.'

class Carro(Transporte):

    def mover(self):
        return 'O carro está rodando pela estrada.'
    
class Bike(Transporte):

    def mover(self):
        return 'A bicicleta está pedalando'
    
lista = [Moto(), Carro(), Bike()]

for c in lista:
    print(c.mover())
