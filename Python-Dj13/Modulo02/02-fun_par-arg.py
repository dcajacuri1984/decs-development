#Parametro: Es aquello que se determia al inicio, que fija que va a recibir una funcion
#Argumento: Es el dato(s) o informacion que se envía o presenta a la función. (debe corresponder acorde a los parámetros)


#Problema 1
"""
def saludoDeInicio (nombre_de_usuario):
    print(f"Bienvenido al curso de Python mi estimado {nombre_de_usuario}")

nombre = input("Ingrese su primer nombre: ")
saludoDeInicio(nombre)

"""
""" def divisionEntera(x, y):
    if y != 0:
        cociente = x // y
        print(f"La división entera es {cociente}")
    else:
        print(f"No se puede realizar la división porque el divisor es {y}")

def potenciaNum(x, y):
    potencia = x ** y
    print(f"La potencia es {potencia}")


numero_1 = int(input("Ingresa 1er número: "))
numero_2 = int(input("Ingresa 2do número: "))
divisionEntera(numero_1, numero_2)

base = int(input("Ingresa la base: "))
expo = int(input("Ingresa el exponente: "))
potenciaNum (base, expo) """

def calculoTriangulo (x, y):
    area = (x * y)/2
    hipotenusa = (x ** 2 + y ** 2) ** 0.5
    perimetro = x + y + hipotenusa
    print(f"La area es {area} cm cuadrados")
    print(f"La hipotenusa es {hipotenusa} cm")
    print(f"El perímetro es {perimetro} cm ")

def calculoRectangulo (x, y):
    area = (x * y)
    perimetro = (x + y) * 2
    print(f"La area es {area} cm cuadrados")
    print(f"El perímetro es {perimetro} cm ")



opcion = input("Hallar el área geométrica.\n(1)   Triángulo\n(2)   Rectángulo\nElija una de las dos opciones 1 ó 2: ")
base = int(input("Ingresa la base: "))
altura = int(input("Ingresa la altura: "))

if opcion == "1":
    calculoTriangulo(base, altura)
elif opcion == "2":
    calculoRectangulo(base, altura)

