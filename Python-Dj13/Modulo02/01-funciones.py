# FUNCIONES

#Problema 1
"""
def saludoBienvenidas():
    print(f"Hola mundo !")

saludoBienvenidas()


def sumaValores(x, y, z):    
    suma = x + y + z
    print(f"La suma es {suma}")

x = int(input("Ingresa un número: "))
y = int(input("Ingresa otro número: "))
z = int(input("Ingresa otro número: "))

sumaValores(x, y, z)

def sumaValores():    
    numero_1 = int(input("Ingresa un número: "))
    numero_2 = int(input("Ingresa otro número: "))
    numero_3 = int(input("Ingresa otro número: "))

    suma = numero_1 + numero_2 + numero_3
    print(f"La suma es {suma}")

sumaValores()

"""

# Opreaciones con 2 numeros

def sumaValores(x, y ):    
    suma = x + y
    print(f"La suma es {suma}")

def restaValores(x, y ):    
    resta = x - y
    print(f"La resta es {resta}")

def multiplicaValores(x, y ):    
    multiplicacion = x * y
    print(f"La multiplicacion es {multiplicacion}")

def divideValores(x, y ):    
    division = x / y
    print(f"La división es {division}")

def divisionEntera(x, y):
    cociente = x // y
    print(f"La división entera es {cociente}")

def restoDivision(x, y):
    resto = x % y
    print(f"El resto es {resto}")


numero_1 = int(input("Ingresa 1er número: "))
numero_2 = int(input("Ingresa 2do número: "))
#sumaValores(numero_1, numero_2)
#restaValores(numero_1, numero_2)
multiplicaValores(numero_1, numero_2)
divideValores(numero_1, numero_2)
divisionEntera(numero_1, numero_2)
restoDivision(numero_1, numero_2)


