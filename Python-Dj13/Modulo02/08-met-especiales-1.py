""" class Persona:
    def __init__(self):
        self.nombre = "Dan"
        self.edad = 20


personita = Persona()
print(personita.nombre, personita.edad)

print("%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%")
persona_1 = Persona()
print(persona_1)
persona_1.nombre = "XD"
print(persona_1.nombre)    

print("###############################")
del persona_1
print(persona_1)
persona_1.nombre = "XD"
print(persona_1.nombre)  """   


class Persona:

    def __init__(self, pnombre):
        self.nombre = pnombre
        print("Obseto creado")
        print("EL objeto es --->>>", pnombre)

    def __del__(self):
        print("Objeto eliminado") 

persona_1 = Persona("Dan")

del persona_1