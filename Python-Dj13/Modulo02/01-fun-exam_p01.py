#ENTRADA
def evaluar_promedio(): #Función si parámetro para clacular el promedio
    #Ingreso de notas
    nota1 = float(input("Ingrese 1ra nota: "))
    nota2 = float(input("Ingrese 2da nota: "))
    nota3 = float(input("Ingrese 3ra nota: "))
    nota4 = float(input("Ingrese 4ta nota: "))
    # PROCESOS Calculo del promedio
    promedio = (nota1 + nota2 + nota3 + nota4) / 4
    #Evaluación del Estado
    if promedio >= 10:
        estado = "APROBADO"
    else:
        estado = "DESAPROBADO"
    #SALIDA    
    #Impresión de los resultados
    print(f"El promedio es: {promedio:.2f}")
    print(f"Estado: {estado}")
#PP
#Invocamos a la función
evaluar_promedio()