#ENTRADA
def calcular_sueldo(): #Función si parámetro para clacular el promedio
    #Ingreso de notas
    horas_trabajadas = int(input("Número de horas trabajadas: "))
    pago_hora = float(input("Ingrese el pago por hora: "))
    #Evaluación del Estado   # PROCESOS Calculo del promedio
    if horas_trabajadas > 40:
        sueldo_fin = horas_trabajadas * pago_hora * 1.25
    else:
        sueldo_fin = horas_trabajadas * pago_hora
    #SALIDA    
    #Impresión de los resultados
    print(f"El sueldo del mes es: {sueldo_fin:.2f}")
#PP
#Invocamos a la función
calcular_sueldo()