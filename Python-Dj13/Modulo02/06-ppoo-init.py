""" # DC
class Trabajador:
    def __init__(self):
        self.nombres = input("Ingrese sus nombres: ")
        self.apellidos = input("Ingrese sus apellidos: ")
        self.cargo = input("Ingrese su cargo actual: ")
        self.sueldo = int(input("Ingrese su sueldo: "))

    def mostrar_datos(self):
        print("Su nombre es: ", self.nombres, "\nSu apellido es", self.apellidos)
        print("Respecto a su cargo de: ", self.cargo, "\n su sueldo actual es", self.sueldo)

    def descuento_pension(self):
        self.descuento = self.sueldo * 0.10
        print ("El descuento por AFP es: ", self.descuento )

# PP
Instancia_1 = Trabajador()
Instancia_1.mostrar_datos()
Instancia_1.descuento_pension()

Instancia_2 = Trabajador()
Instancia_2.mostrar_datos()
Instancia_2.descuento_pension() """

# DC
class Calculadora:
    def __init__(self):
        self.numero1 = int(input("Ingresa el primer numero: "))
        self.numero2 = int(input("Ingresa el segundo numero: "))

    def suma_resta(self):
        self.suma = self.numero1 + self.numero2 
        self.resta = self.numero1 - self.numero2 
        print("La suma de números es", self.suma, "y la resta de los mismos ", self.resta)

    def division_multiplicacion(self):
            self.division = self.numero1 / self.numero2 
            self.multiplicacion = self.numero1 * self.numero2 
            print("La división de números es", self.suma, "y la multiplicación ", self.resta)

    def division_resto(self):
                self.division_entera = self.numero1 // self.numero2 
                self.resto_division = self.numero1 % self.numero2 
                print("La división entera es", self.suma, "y el resto es ", self.resta)

# PP
operacion_1 = Calculadora()
operacion_1.suma_resta ()
operacion_1.division_multiplicacion()
operacion_1.division_resto()
print("%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%")
operacion_2 = Calculadora()
operacion_2.suma_resta ()
operacion_2.division_multiplicacion()
operacion_2.division_resto()


        