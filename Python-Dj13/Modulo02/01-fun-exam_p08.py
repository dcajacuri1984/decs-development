#DC
def convertir_dolares_a_soles(monto_dolares, tipo_cambio): # Función con parámetros: recibe el monto en dólares y el tipo de cambio
    # Proceso: los soles se obtienen multiplicando los dólares por el tipo de cambio
    monto_soles = monto_dolares * tipo_cambio

    # Se devuelve el monto convertido al programa principal
    return monto_soles

#PP
# Ingreso de datos (float permite montos con decimales)
monto_dolares = float(input("Ingrese el monto en dólares: "))
tipo_cambio = float(input("Ingrese el tipo de cambio: "))

# Invocamos la función enviando los dos datos como argumentos y guardamos lo que devuelve
monto_soles = convertir_dolares_a_soles(monto_dolares, tipo_cambio)

# Salida: el programa principal muestra el resultado con 2 decimales
print(f"{monto_dolares:.2f} dólares equivalen a S/ {monto_soles:.2f}")