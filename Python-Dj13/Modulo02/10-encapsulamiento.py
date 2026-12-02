class Moto:
    def __init__(self):
        self.marca = "Honda"
        self.color = "Blanco" 
        self.__ruedas = 2
        self.estado = False

    def __enmarcha(self, estado):
        self.estado = estado
        if self.estado == True:
            return "La moto esta en movimiento"
        else:
            return "La moto esta estacionada"

    def __str__(self):
        return "La moto es un {}, de color {}, de {} ruedas".format(self.marca, self.color, self.__ruedas)

#PP
miMoto_1 = Moto()
print(miMoto_1.enmarcha(False))

print("------------------------")

miMoto_2 = Moto()
inputperson = int(input("Cuantas ruedas elije para su moto: "))
miMoto_2.ruedas = inputperson
print (miMoto_2)