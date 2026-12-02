#DC -- Definición de clase
class Clima:
    def __init__(self, celsius): #Constructor: recibe la temperatura en grados Celsius
        self.celsius = celsius
        self.mostrar_escalas() #Muestra las tres escalas al instanciar el objeto

    def convertir_fahrenheit(self): #Método que retorna la temperatura en Fahrenheit
        fahrenheit = (self.celsius * 9 / 5) + 32
        return fahrenheit

    def convertir_kelvin(self): #Método que retorna la temperatura en Kelvin
        kelvin = self.celsius + 273.15
        return kelvin

    def mostrar_escalas(self): #Método simple para mostrar las tres escalas
        print("Celsius: ", self.celsius, "°C")
        print("Fahrenheit: ", round(self.convertir_fahrenheit()), "°F")
        print("Kelvin: ", round(self.convertir_kelvin()), "°K")

# PP -- Ejecución del programa principal
print("_________ INGRESA DATOS _________")
celsius = float(input("Ingrese la temperatura en grados Celsius: ")) #Pide la temperatura en Celsius
print("--------- CREA CLIMA Y MUESTRA ESCALAS ----------")
clima_1 = Clima(celsius) #Crea el objeto y el constructor muestra las tres escalas