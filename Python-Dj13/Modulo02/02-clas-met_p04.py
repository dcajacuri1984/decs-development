#DC -- Definición de clase
class Curso:
    def __init__(self, nombre, nota_1, nota_2, nota_3): #Constructor: inicializa el nombre del curso y las tres notas
        self.nombre = nombre
        self.nota_1 = nota_1
        self.nota_2 = nota_2
        self.nota_3 = nota_3

    def calcular_promedio(self): #Método que retorna el promedio de las tres notas
        promedio = (self.nota_1 + self.nota_2 + self.nota_3) / 3
        return promedio

    def estado_final(self): #Método que invoca a calcular_promedio y determina el estado
        promedio = self.calcular_promedio()
        print("Promedio final del curso ", self.nombre, ": ", round(promedio, 2))
        if promedio >= 13:
            print("Estado final: Aprobado")
        else:
            print("Estado final: Reprobado")

# PP -- Ejecución del programa principal
print("_________ INGRESA DATOS _________")
nombre = input("Ingrese el nombre del curso: ") #Pide el nombre del curso
nota_1 = float(input("Ingrese la nota 1: ")) #Pide la primera nota
nota_2 = float(input("Ingrese la nota 2: ")) #Pide la segunda nota
nota_3 = float(input("Ingrese la nota 3: ")) #Pide la tercera nota
print("--------- CREA CURSO ----------")
curso_1 = Curso(nombre, nota_1, nota_2, nota_3) #Crea el objeto de la clase Curso
print("--------- CALCULA PROMEDIO ---------")
promedio = curso_1.calcular_promedio() #Guarda el promedio retornado por el método
print("El promedio es: ", round(promedio, 2)) #Muestra el promedio redondeado a 2 decimales
print("--------- ESTADO FINAL ----------")
curso_1.estado_final() #Muestra si el curso está Aprobado o Reprobado