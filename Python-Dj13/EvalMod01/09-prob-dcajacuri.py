#PROBLEMA 09

lista_recauda_1 = []
lista_recauda_2 = []

cantidad_r1 = 0
cantidad_r2 = 0
print("Ingrese 15 valores para RECAUDACION 1")
while cantidad_r1 < 15:
    numero = float(input(f"Ingrese valor {cantidad_r1+1} de R1: "))
    lista_recauda_1.append(numero)
   
    cantidad_r1 += 1

print("Ingrese 15 valores para RECAUDACION 2")
while cantidad_r2 < 15:
    numero = float(input(f"Ingrese valor {cantidad_r2+1} de R2: "))
    lista_recauda_2.append(numero)
    cantidad_r2 += 1
    
print("Suma recaudación 1:", sum(lista_recauda_1))
print("Suma recaudación 2:", sum(lista_recauda_2))

if sum(lista_recauda_1) > sum(lista_recauda_2 ):
    print("La mayor es la recaudación 1")
    print(f"La diferencia es {sum(lista_recauda_2) - sum(lista_recauda_1):.2f}")
else:
    print("La mayor es la recaudación 2")
    print(f"La diferencia es {sum(lista_recauda_2) - sum(lista_recauda_1):.2f}")
