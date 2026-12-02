#DC -- Definición de clase
class Estudiante:
    def __init__(self, nombre, asistencias=0): #Constructor: inicializa los atributos
        self.nombre = nombre
        self.asistencias = asistencias

    def registrar_asistencia(self): #Método para sumar 1 al contador de asistencias
        self.asistencias += 1
        print("Se registró una asistencia")

    def mostrar_reporte(self): #Método simple para mostrar el total acumulado
        print("Reporte total de asistencias de", self.nombre, ":", self.asistencias)

# PP -- Ejecución del programa principal
print("_________ INGRESA DATOS _________")
nombre = input("Ingrese el nombre: ") #Pide el nombre del estudiante
asistencias = int(input("Nro de asistencias: ")) #Pide las asistencias iniciales (entero)
print("--------- CREA ESTUDIANTE ----------")
estudiante_1 = Estudiante(nombre, asistencias) #Crea el objeto de la clase Estudiante
print("--------- REGISTRA ASISTENCIAS ---------")
estudiante_1.registrar_asistencia() #Suma 1 asistencia
estudiante_1.registrar_asistencia() #Suma 1 asistencia
estudiante_1.registrar_asistencia() #Suma 1 asistencia
print("--------- MUESTRA REPORTE ----------")
estudiante_1.mostrar_reporte() #Muestra el total de asistencias acumuladas