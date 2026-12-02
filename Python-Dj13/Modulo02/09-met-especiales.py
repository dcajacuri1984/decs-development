""" class   Persona:
    def __init__(self, nombre, apellido):
        self.nombre = nombre
        self.apellido = apellido

persona1 = Persona("Miguel", "Andrade")
print("Contenido de la vatiable (Objeto): ", persona1) """

class Auto:
    def __init__(self, marca, color, kilometraje, año):
        self.marca = marca
        self.color = color
        self.kilometraje = kilometraje
        self.año = año
        print("Se ha comparado el auto", self.marca, "del año", self.año)

    def __str__(self):
        return "Era mi taxi un {}, del año {}, era un dia de de esos malos ".format(self.marca, self.año)
        

# PP
miAuto1 = Auto("volkswagen", "Rojo", 10, 68)
print(miAuto1)


