
# Problema 01
"""
for x in range(51):
    print(f"Impresión del nro:  {x}")


for x in range(100, 200):
    
    print(f"Impresión del nro:  {x}")


minimo = int(input("Ingrese inicio: "))
maximo = int(input("Ingrese fin: "))

for x  in range(minimo, maximo, 2):
    
    print(f"El nro es:  {x}")

suma = 0

for x in range(4):
    nota = int(input(f"Ingrese la nota {x+1} a promediar: "))
    suma += nota
    promedio = suma / 4

print(f"El promedio es: {promedio}")


# promedio de notas
nro_notas = int(input("Ingrese número de notas: "))
suma = 0


for x in range(nro_notas):
    nota = int(input(f"Ingrese la nota {x+1} a promediar: "))
    suma += nota
    promedio = suma / nro_notas

print(f"El promedio es: {promedio}")
"""

nro_n = int(input("Cuantos valores desea ingresar: "))
mult_3 = 0
mult_5 = 0
mult_7 = 0

for x in range(nro_n):
    nro = int(input(f"Ingrese el número {x+1} a evaluar: "))
    if nro % 3 == 0:
        mult_3 += 1
    elif nro % 5 == 0:
        mult_5 += 1
    elif nro % 7 == 0:
        mult_7 += 1
      
print(f"El numero de multiplo de 3 es: {mult_3}")
print(f"El numero de multiplo de 5 es: {mult_5}")
print(f"El numero de multiplo de 7 es: {mult_7}")
