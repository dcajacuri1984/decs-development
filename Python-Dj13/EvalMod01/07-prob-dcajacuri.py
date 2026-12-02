#PROBLEMA 07

lista_positivos = []
lista_negativos = []
lista_m15 = []
lista_pares = []

cantidad = 0
suma = 0

while cantidad < 10:
    numero = int(input("Ingrese un número: "))
    if numero > 0:
        lista_positivos.append(numero)       
    elif numero < 0: 
        lista_negativos.append(numero)
    if numero % 15 == 0:
        lista_m15.append(numero)   
    if numero % 2 == 0:
        lista_pares.append(numero)        
    cantidad += 1
    
print(f"Lista de positivos: {lista_positivos}")
print("Cantidad de positivos:", len(lista_positivos))

print(f"Lista de negativos: {lista_negativos}")
print("Cantidad de negativos:", len(lista_negativos))

print(f"Lista de multiplos de 15: {lista_m15}")
print("Cantidad de multiplos 15:", len(lista_m15))

suma = sum(lista_pares)

print(f"Numeros pares: {lista_pares}")
print("Cantidad de pares:", len(lista_pares))
print("La suma de todos los pares es:", sum(lista_pares))
