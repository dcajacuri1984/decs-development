#DC
def mayor_de_tres(num1, num2, num3): # Función con parámetros: recibe tres números y devuelve el mayor
    # Proceso: se comparan los tres números
    if num1 >= num2 and num1 >= num3:
        numero_mayor = num1
    elif num2 >= num1 and num2 >= num3:
        numero_mayor = num2
    else:
        numero_mayor = num3
    # Se devuelve el número mayor al programa principal
    return numero_mayor

#PP
# Ingreso de los 3 números
numero_1 = int(input("Ingrese el 1er número: "))
numero_2 = int(input("Ingrese el 2do número: "))
numero_3 = int(input("Ingrese el 3er número: "))

# Invocamos la función enviando los tres números como argumentos y guardamos lo que devuelve
mayor = mayor_de_tres(numero_1, numero_2, numero_3)

# Salida, muestra los numeros y el mayor
print(f"El mayor de {numero_1}, {numero_2} y {numero_3} es: {mayor}")