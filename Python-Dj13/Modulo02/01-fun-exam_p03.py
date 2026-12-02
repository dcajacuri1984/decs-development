#DC
def determinar_paridad(numero): # Función con parámetro: recibe un número y determina si es par o impar
    # Proceso: si el residuo de dividir entre 2 es 0, el número es par
    if numero % 2 == 0:
        resultado = "PAR"
    else:
        resultado = "IMPAR"

    # Salida: se muestra el resultado en pantalla
    print(f"El número {numero} es {resultado}")

#PP
# Ingreso del número (int porque par/impar se evalúa con enteros)
numero = int(input("Ingrese el número a evaluar: "))

# Invocamos la función enviando el número como argumento
determinar_paridad(numero)