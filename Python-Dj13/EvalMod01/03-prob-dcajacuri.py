#PROBLEMA 03

nro_horas = int(input("Ingrese la cantidad de horas trabajas al mes: "))
pago_hora = int(input("Ingrese el pago po hora: "))
nro_horas_extra = int(input("Ingrese la cantidad de horas extra trabajadas al mes: "))

print("Calculando ...: ")
print("El sueldo base es: ", int(nro_horas * pago_hora))
print("Bono por horas trabajadas: ", int(nro_horas_extra * pago_hora))
print("El sueldo TOTAL es : ", int((nro_horas * pago_hora) + (nro_horas_extra * pago_hora)))
