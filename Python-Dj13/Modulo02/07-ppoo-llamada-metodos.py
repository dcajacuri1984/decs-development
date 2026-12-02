""" # DC
class Area:
    def __init__(self, pbase, paltura):
        self.base = pbase
        self.altura = paltura
        self.triangulo()
        self.rectangulo()
        self.cuadrado()

    def triangulo(self):
        self.area_triangulo = (self.base * self.altura) / 2
        print("El área del triángulo es: ", self.area_triangulo, "unidades cuadradas.")

    def rectangulo(self):
        self.area_rectangulo = (self.base * self.altura)
        print("El área del rectángulo es: ", self.area_rectangulo, "unidades cuadradas.")

    def cuadrado(self):
        if self.base == self.altura:
            self.area_cuadrado = (self.base ** 2)
            print("El área del cuadrado es: ", self.area_cuadrado)
        else:
            print("La figura no es un cuadrado, es un RECTÁNGULO")
# PP
print("%%%%%%%% Áreas geométricas del Triángulo , Rectángulo y cuadrado %%%%%%%%%%")
base = int(input("Ingrese la base de la figura: "))
altura = int(input("Ingrese la altura de la figura: "))
area_1 = Area(base, altura) """

""" class Fibonacci:
    def __init__(self, pcantidad):
        self.cantidad = pcantidad
        self.serie = []
        self.generar_serie()
        self.mostrar_serie()

    def generar_serie(self):
        a, b = 0, 1
        for _ in range(self.cantidad):
            self.serie.append(a)
            a, b = b, a + b

    def mostrar_serie(self):
        print("La serie de Fibonacci con", self.cantidad, "elementos es:")
        print(", ".join(str(n) for n in self.serie))


# PP
print("%%%%%%%% Serie de Fibonacci %%%%%%%%%%")
cantidad = int(input("Ingrese el número de elementos que desea conocer: "))

if cantidad <= 0:
    print("Debe ingresar un número mayor que cero.")
else:
    serie_1 = Fibonacci(cantidad) """
    
""" # DC
class Area:
    def __init__(self, pbase, paltura):
        self.base = pbase
        self.altura = paltura
        self.triangulo()
        self.rectangulo()
        self.cuadrado()

    def triangulo(self):
        self.area_triangulo = (self.base * self.altura) / 2
        print("El área del triángulo es: ", self.area_triangulo, "unidades cuadradas.")

    def rectangulo(self):
        self.area_rectangulo = (self.base * self.altura)
        print("El área del rectángulo es: ", self.area_rectangulo, "unidades cuadradas.")

    def cuadrado(self):
        if self.base == self.altura:
            self.area_cuadrado = (self.base ** 2)
            print("El área del cuadrado es: ", self.area_cuadrado)
        else:
            print("La figura no es un cuadrado, es un RECTÁNGULO")
# PP
print("%%%%%%%% Áreas geométricas del Triángulo , Rectángulo y cuadrado %%%%%%%%%%")
base = int(input("Ingrese la base de la figura: "))
altura = int(input("Ingrese la altura de la figura: "))
area_1 = Area(base, altura) """  


class Operaciones:
    def __init__(self, pvalor_1, pvalor_2):
        self.valor_1 = pvalor_1
        self.valor_2 = pvalor_2
        self.potenciacion()
        self.radicacion()
        self.factorial()

    def potenciacion(self):
        self.rpotencia = self.valor_1 ** self.valor_2
        print("La potencia es", self.rpotencia)

    def radicacion(self):
        self.rraiz = self.valor_1 ** (1 / self.valor_2)
        print("La raíz es", self.rraiz)

    def factorial(self):
        self.rfactorial = 1
        for i in range(1, self.valor_1 + 1):
            self.rfactorial = self.rfactorial * i
        print("El factorial es", self.rfactorial)

   
# PP
print("%%%%%%%% Potenciación, Radicación y Factorial %%%%%%%%%%")
valor_1 = int(input("Ingrese un valor_ 1: "))
valor_2 = int(input("Ingrese un valor_ 2: "))
calculo_1 = Operaciones(valor_1, valor_2)

    


