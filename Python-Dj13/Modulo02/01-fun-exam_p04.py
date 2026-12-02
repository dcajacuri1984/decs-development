#DC
def calcular_potencia(base, exponente): # Función con parámetros: recibe una base y un exponente
    # Proceso: se multiplica la base por sí misma tantas veces como indique el exponente
    resultado = 1
    for i in range(1, exponente + 1): # Inicio en 1 y fin en el exponente (incluido)
        resultado = resultado * base

    # Salida: se muestra el resultado en pantalla
    print(f"{base} elevado a la {exponente} es: {resultado}")

#PP
# Ingreso de datos (fuera de la función)
base = int(input("Ingrese la base: "))
exponente = int(input("Ingrese el exponente: "))

# Invocamos la función enviando la base y el exponente como argumentos
calcular_potencia(base, exponente)