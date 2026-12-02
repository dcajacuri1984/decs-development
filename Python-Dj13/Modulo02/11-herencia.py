""" class Persona:
    def __init__(self, nom, ape, ed, sex):
        self.nombre = nom
        self.apellido = ape
        self.edad = ed
        self.sexo = sex

    def mostrardatos(self):
        print("El nombre de la persona es", self. nombre, "y sus apellido" , self.apellido)
        print("La edad ingresada de a persona es", self.edad, "cuyo sexo es ", self.sexo)

miPersona_1 = Persona("Jose Carlos", "Espinoza", 28, "Masculino")
miPersona_1.mostrardatos()

print("-----------------------------")

class Empleado(Persona):

    def datosEmpleaado(self, sueldo, vacaciones):
        self.sueldo = sueldo
        print("El sueldo recibiddo es: ", self.sueldo)
        print("Sus cacaiones son de: ", vacaciones, "dias")

miEmpleado_1 = Empleado("Dan", "Cajacuri", 15, "Machazo")
miEmpleado_1.mostrardatos()
miEmpleado_1.datosEmpleaado(2999, 15) """

""" class Persona:
    def __init__(self):
        self.apellidos = input("Ingrese los apellidos: ")
        self.nombres = input("Ingrese los nombres: ")
        self.dni = input("Ingrese el DNI: ")
        self.edad = int(input("Ingrese la edad: "))

    def mostrar_datos(self):
        print("Los apellidos de la persona son:", self.apellidos)
        print("Los nombres de la persona son:", self.nombres)
        print("El DNI de la persona es:", self.dni)
        print("La edad de la persona es:", self.edad)


class Trabajador(Persona):
    def __init__(self):
        super().__init__()
        self.sueldo = float(input("Ingrese su sueldo: "))
        self.clase = input("Ingrese su clase de trabajador: ")

    def mostrar_datos_trabajador(self):
        print("El sueldo recibido es:", self.sueldo)
        print("Su clase es:", self.clase)

    def descuento(self):
        self.afp = self.sueldo * 0.1
        print("El descuento AFP es:", self.afp)


mi_trabajador_1 = Trabajador()
print("-----------------------------")
mi_trabajador_1.mostrar_datos()
mi_trabajador_1.mostrar_datos_trabajador()
mi_trabajador_1.descuento() """

class Clase1:
    def suma(self, valor1, valor2):
        self.numero1 = valor1
        self.numero2 = valor2
        self.suma = self.numero1 + self.numero2
        print("La suma es:", self.suma)

    def resta(self, valor1, valor2):
            self.numero1 = valor1
            self.numero2 = valor2
            self.resta = self.numero1 - self.numero2
            print("La RESTA es:", self.resta)

class Clase2:
    def multiplicacion(self, valor1, valor2, valor3):
        self.numero1 = valor1
        self.numero2 = valor2
        self.numero3 = valor3
        self.multiplicacion = self.numero1 * self.numero2 * self.numero3
        print("La MULTIPLICACIÓN es: ", self.multiplicacion)
    def division(self, valor1, valor2):
            self.numero1 = valor1
            self.numero2 = valor2
            self.division = self.numero1 / self.numero2
            print("La DIVISIÓN es: ", self.division)

class Clase3(Clase1, Clase2):
    def metodoSaludo(self):
        print("Hola soy el metodo de la clase 3")

# Prueba del código
instancia_clase3 = Clase3()
instancia_clase3.metodoSaludo()
instancia_clase3.suma(3,3)
instancia_clase3.multiplicacion(5,4,2)
instancia_clase3.resta(5,2)
instancia_clase3.division(4,9)
