#PROBLEMA 01


nro_valores = int(input("Ingrese la cantidad de números que desea calcular: "))
contador = 0
suma = 0

while contador < nro_valores:
    numero = int(input("Ingrese un número: "))
    contador = contador + 1
    suma = suma + numero 

promedio = suma / nro_valores

print("El promedio es: ", round(promedio, 2))