#DC -- Definición de clase
class Rectangulo:
    def __init__(self, base, altura): #Constructor: inicializa la base y la altura
        self.base = base
        self.altura = altura

    def calcular_area(self): #Método para calcular el área
        area = self.base * self.altura
        print("El área del rectángulo es: ", area)

    def calcular_perimetro(self): #Método para calcular el perímetro
        perimetro = 2 * (self.base + self.altura)
        print("El perímetro del rectángulo es: ", perimetro)

# PP -- Ejecución del programa principal
print("_________ INGRESA DATOS _________")
base = float(input("Ingrese la base: ")) #Pide la base desde el teclado
altura = float(input("Ingrese la altura: ")) #Pide la altura desde el teclado
print("--------- CREA RECTÁNGULO ----------")
rectangulo_1 = Rectangulo(base, altura) #Crea el objeto de la clase Rectangulo
print("--------- CALCULA ÁREA ---------")
rectangulo_1.calcular_area() #Muestra el área (base x altura)
print("--------- CALCULA PERÍMETRO ----------")
rectangulo_1.calcular_perimetro() #Muestra el perímetro (2 x (base + altura))