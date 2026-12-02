nro_valores = int(input("Ingrese el número de núymeros que desea ingresar: "))
contador = 0
suma = 0

while contador < nro_valores:
    numero = int(input("Ingrese un número: "))
    contador =+ 1
    suma = suma + numero 

promedio = suma / nro_valores

print("Promovido es: ", round(promedio, 2))
