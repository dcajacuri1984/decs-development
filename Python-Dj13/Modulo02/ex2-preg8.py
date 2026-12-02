def evaluar_promedio (nota1, nota2, nota3):
    suma = nota1 + nota2 + nota3
    promedio = suma / 3

    if promedio > 11:
        estado = "APROBADO" 
    else:
        estado  = "DESAPROBADO"
    return promedio, estado

nota1 = int (input("Ingrese 1ra nota: "))
nota2 = int (input("Ingrese 2da nota: "))
nota3 = int (input("Ingrese 3ra nota: "))

print(f"El promedio de las notas es: ", evaluar_promedio(nota1,nota2,nota2))