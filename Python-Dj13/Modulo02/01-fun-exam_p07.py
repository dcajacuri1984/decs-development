#DC
def suma_pares(limite): # Función con parámetro: recibe un límite y devuelve la suma de los pares desde 1 hasta ese número
    # Proceso: se recorren los números de 1 hasta el límite
    suma = 0
    for numero in range(1, limite + 1): # Inicio en 1 y fin en el límite (incluido)
        # Si el residuo de dividir entre 2 es 0, el número es par y se suma
        if numero % 2 == 0:
            suma = suma + numero

    # Se devuelve la suma total al programa principal
    return suma

#PP
# Ingreso del número (int porque par/impar se evalúa con enteros)
limite = int(input("Ingrese el número límite: "))

# Invocamos la función enviando el límite como argumento y guardamos lo que devuelve
total = suma_pares(limite)

# Salida: el programa principal muestra el resultado en pantalla
print(f"La suma de los números pares desde 1 hasta {limite} es: {total}")