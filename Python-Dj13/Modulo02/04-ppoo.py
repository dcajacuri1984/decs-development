
#DC
""" class Galleta:
    #Atributos
    Sabor = "Vainilla"
    forma = "Circular"
    color = "Amarillo"
    olor = "Vainilla y canela"
    perso = "20 gramos"

    #Metodos
    def cantidad_de_galletas(self):
        print("La cantidad de galleta es 20.")

    def caducidad_de_galletas (self):
        print("Vencimiento el 25/12/2026")

# PP    
galleta_1 = Galleta()
galleta_1.cantidad_de_galletas()

galleta_2 = Galleta()
galleta_2.caducidad_de_galletas() """

""" 
#CALCULA SUMA RESTA MULTI DIVI de 2 números
class Calculadora:
    #Atributos
    num1 = 0
    num2 = 0

    #Metodos
    def ingresar_datos(self):
        self.num1 = float(input("Ingresa el primer numero: "))
        self.num2 = float(input("Ingresa el segundo numero: "))

    def suma(self):
        print("La suma es:", self.num1 + self.num2)

    def resta(self):
        print("La resta es:", self.num1 - self.num2)

    def multiplicacion(self):
        print("La multiplicacion es:", self.num1 * self.num2)

    def division(self):
        if self.num2 == 0:
            print("Error: no se puede dividir entre cero")
        else:
            print("La division es:", self.num1 / self.num2)

# PP
calculo_1 = Calculadora()
calculo_1.ingresar_datos()
calculo_1.suma()
calculo_1.resta()
calculo_1.multiplicacion()
calculo_1.division()
 """


#DC
""" class Persona:
    def recibir_nombre(self):
        self.nom = str(input("Ingrese nombre: "))

    def imprimir_nombre(self):
        print("El nombre ingresado es", self.nom)


#PP

persona_1 = Persona()
persona_1. recibir_nombre()
persona_1. imprimir_nombre()

persona_2 = Persona()
persona_2. recibir_nombre()
persona_2. imprimir_nombre() """

class Persona:
    def guardar_datos(self):
        self.nom = str(input("Ingrese su nombre: "))
        self.apel = str(input("Ingrese su apellido: "))
        self.dni = str(input("Ingrese su DNI: "))

    def mostar_datos(self):
        print("El nombre ingresado es", self.nom, self.apel, self.dni)

#PP
persona_1 = Persona()
persona_1. guardar_datos()
persona_1. mostar_datos()

persona_2 = Persona()
persona_2. guardar_datos()
persona_2. mostar_datos()

