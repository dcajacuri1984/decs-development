

nro_notas = int(input("Cuantos valores desea ingresar: "))

cont = 1
suma_notas = 0

while cont <= nro_notas:
    nota = int(input(f"Ingrese la nota {cont}: "))
    suma_notas += nota
    cont = cont + 1

promedio = suma_notas / nro_notas
print(f"La suma de notas es: {suma_notas} , y el promedio es: {promedio}")