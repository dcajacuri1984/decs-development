"""
print ("Ingrese notas del Modulo I de Python")
nota_1 = int(input("Ingrese calificación modulo I: "))
nota_2 = int(input("Ingrese calificación modulo II: "))
nota_3 = int(input("Ingrese calificación modulo III: "))
nota_4 = int(input("Ingrese calificación modulo IV: "))


promedio = (nota_1 + nota_2 + nota_3 + nota_4) / 4
rpromedio = round(promedio, 1)


if promedio >=15:
    print("Estudiante destacado con nota", rpromedio)

else:
    if promedio >=11:
        print("Estudiante regular con nota", rpromedio)
    else:
        print("Estudiante desaprobado con nota", rpromedio)



if numero_1 > numero_2:
    if numero_1 > numero_3:
        print("El mayor es:", numero_1)
    else:
        print("El mayor es:", numero_3)
else:
    if numero_2 > numero_3:
        print("El mayor es:", numero_2)
    else:
        print("El mayor es:", numero_3)

if numero_1 == numero_2 and numero_2 == numero_3
    print("Todos los los valores son iguales")"

elif numero_1 > numero_2 and numero_1 > numero_3:
    print("El mayor es:", numero_1)
elif numero_2 > numero_1 and numero_2 > numero_3:
    print("El mayor es:", numero_2)
elif numero_3 > numero_1 and numero_3 > numero_2:
    print("El mayor es:", numero_3)



print ("Ingrese notas del estudiante de Python")

nota_1 = int(input("Ingrese calificación modulo I: "))
nota_2 = int(input("Ingrese calificación modulo II: "))
nota_3 = int(input("Ingrese calificación modulo III: "))

promedio = (nota_1 + nota_2 + nota_3 ) / 3
rpromedio = round(promedio, 2)



if nota_1 >= 10 and nota_2 >= 10 and nota_3 >= 10:
    print("Estudiante Aprobo con nota", rpromedio)

elif nota_1 <11 or nota_2 < 11 or nota_3 < 11:
    print("Estudiante Desaprobo con nota", rpromedio)

    """
while True:
    try:
        nota_1 = float(input("Ingrese una nota 1 de (0–20): "))
        if 0 <= nota_1 <= 20:
            break
        print("La nota debe estar entre 0 y 20. Intenta de nuevo.")
    except ValueError:
        print("Debes ingresar un número válido.")

while True:
    try:
        nota_2 = float(input("Ingrese una nota 2 de (0–20): "))
        if 0 <= nota_2 <= 20:
            break
        print("La nota debe estar entre 0 y 20. Intenta de nuevo.")
    except ValueError:
        print("Debes ingresar un número válido.")

while True:
    try:
        nota_3 = float(input("Ingrese una nota 3 de (0–20): "))
        if 0 <= nota_3 <= 20:
            break
        print("La nota debe estar entre 0 y 20. Intenta de nuevo.")
    except ValueError:
        print("Debes ingresar un número válido.")

promedio = (nota_1 + nota_2 + nota_3 ) / 3
rpromedio = round(promedio, 2)

if nota_1 <11 or nota_2 <11 or nota_3 <11:
    print ("Desaprobado con promedio: ", rpromedio)
else: 
    print ("Aprobado con promedio: ", rpromedio)



