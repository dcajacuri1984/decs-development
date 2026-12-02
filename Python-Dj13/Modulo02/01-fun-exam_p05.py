#DC
def calcular_precio_final(total): # Función con parámetro: recibe el total de la compra
    # Proceso: el IGV es el 18% del total y el precio final es el total más el IGV
    igv = total * 0.18
    total_final = total + igv

    # Salida: la función muestra los resultados en pantalla
    print(f"El IGV (18%) de {total:.2f} es: {igv:.2f}")
    print(f"El precio final con IGV es: {total_final:.2f}")

#PP
# Ingreso de datos (float permite precios con decimales)
total_compra = float(input("Ingrese total de la compra: "))

# Invocamos la función enviando el total como argumento
calcular_precio_final(total_compra)