""" class Perro:
    def sonido(self):
        print("Guau guau")

class Gato:
    def sonido(self):
        print("Miau miau")

def hacer_sonido(animal):
    animal.sonido()

ins_perro = Perro()
hacer_sonido(ins_perro)    
print("--------------------------")
ins_gato = Gato()
hacer_sonido(ins_gato)     """


class Persona:
    def __init__(self):
        self.dni = 666214856
    def mensaje(self)    :
        print("Hola este mensaje viene de la clase persona")


class Trabajador(Persona):
    def __init__(self):
        self.especialidad = "Docto"
    def mensaje(self)    :
        print("Hola este mensaje viene de la clase Trabajador")

trabajador1 = Persona()
trabajador1.mensaje()

print("-------------------")

trabajador2 = Trabajador()
trabajador2.mensaje()

