"""
ciudad = "Huancayo"
pais = "Perú"
año = "2026"

#
print(ciudad)
print(pais)

#
print(ciudad,pais)
print("Tuciudad natal es ",ciudad)
print("Tu pais de origen es ",pais)
print("Me encata",ciudad, "asi como mi" ,pais)


#IMPRESION POR FORMATO TIPO CADENA
print("Me encata la ciudad de {} asi como mi hermo {}".format(ciudad, pais))
print("Ciudad {} pais {} año {}".format(ciudad,pais,año))

#IMPRESION POR ARGUMENTO DE UNA TUPLA
print("Anora en el %s ,me encanta %s asi como mi %s hermoso" %(año,ciudad,pais))

#IMPRESION MEDIANTE EL FORMATO DE TIPO F-STRING (3.6 3.7--->)
print(f"ME ENCANTA{ciudad} ASI COMO MI {pais}")
"""

hermana = "Maria"
edad = 32
estatura = 1.63
signo = "Libra"

print("Mi hermana  {} tiene {} años mide {} y es de signo {}".format(hermana, edad, estatura, signo))
print("{} tiene {} añitos, mide {} y su signo es {}".format(hermana, edad, estatura, signo))

print("%s ,tiene % es del signo  %s mide %s y mide " %(hermana,edad,signo,estatura))
print("La estarura de %s es %s su signo es  %s y tiene %s años " %(hermana,estatura,signo,edad))