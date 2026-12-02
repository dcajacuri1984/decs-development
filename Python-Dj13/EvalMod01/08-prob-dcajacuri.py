#PROBLEMA 08

cantidad_bloques = int(input("Ingrese la cantidad de bloques de tela: "))

aptos = 0
contador = 0

while contador < cantidad_bloques:
    longitud = int(input(f"Ingrese la longitud en cm del bloque {contador+1}: "))

    if longitud >= 150 and longitud <= 300:
        aptos += 1

    contador += 1

print(f"Cantidad de bloques aptos para procesar: {aptos}")
