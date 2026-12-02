#PROBLEMA 04

dato = input("Ingrese un número entero: ")

if dato.lstrip("-").isdigit():#Consultar docente
    dato = int(dato)

if type(dato) == int:
    if dato > 0:
        print("El número es POSITIVO")
    elif dato < 0:
        print("El número es NEGATIVO")
    else:
        print("El número es CERO")
else:
    print("El valor ingresado es NULO")
