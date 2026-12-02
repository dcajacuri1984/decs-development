#DC -- Definición de clases
class Persona: #Superclase
    def __init__(self, nombre, dni): #Constructor: inicializa los atributos básicos
        self.nombre = nombre
        self.dni = dni

    def mostrar_datos(self): #Método simple para mostrar los datos de la persona
        print("Nombre: ", self.nombre)
        print("DNI: ", self.dni)

class Empleado(Persona): #Subclase que hereda de Persona
    def __init__(self, nombre, dni, sueldo_base): #Constructor: recibe los datos del padre y el sueldo
        super().__init__(nombre, dni) #Hereda nombre y dni de la clase padre
        self.sueldo_base = sueldo_base

    def mostrar_datos(self): #Método que muestra todos los datos incluyendo el sueldo
        super().mostrar_datos() #Reutiliza el método de la clase padre
        print("Sueldo base: S/", self.sueldo_base)

# PP -- Ejecución del programa principal
print("_________ INGRESA DATOS _________")
nombre = input("Ingrese el nombre: ") #Pide el nombre
dni = input("Ingrese el DNI: ") #Pide el DNI (como texto para no perder ceros iniciales)
sueldo_base = float(input("Ingrese el sueldo base: ")) #Pide el sueldo base
print("--------- CREA EMPLEADO ----------")
empleado_1 = Empleado(nombre, dni, sueldo_base) #Crea el objeto de la subclase Empleado
print("--------- MUESTRA DATOS DEL EMPLEADO ---------")
empleado_1.mostrar_datos() #Muestra nombre, DNI y sueldo