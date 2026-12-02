""" """
base = int(input("Ingrese la medida de la base del triángulo: "))
altura = int(input("Ingrese la medida de la altura del triángulo: "))

area_rectangulo = (base * altura) / 2   


print("El área del triangulo es: ", area_rectangulo, "metros cuadrados")
"""














#PROBLEMA 09
"""
lista_recauda_1 = []
lista_recauda_2 = []

cantidad_r1 = 0
cantidad_r2 = 0
print("Ingrese 15 calores para RECAUDACION 1")
while cantidad_r1 < 15:
    numero = float(input("Ingrese un número decimal para recaudación 1: "))
    lista_recauda_1.append(numero)
   
    cantidad_r1 += 1

print("Ingrese 15 calores para RECAUDACION 2")
while cantidad_r2 < 15:
    numero = float(input("Ingrese un número decimal para recaudación 2: "))
    lista_recauda_2.append(numero)
   
    cantidad_r2 += 1
    
print("Suma recaudación 1:", sum(lista_recauda_1))
print("Suma recaudación 2:", sum(lista_recauda_2))

if sum(lista_recauda_1) > sum(lista_recauda_2 ):
    print("La mayor es la recaudación 1")
    print("La difenrencia es", sum(lista_recauda_1) - sum(lista_recauda_2) )
else:
    print("La mayor es la recaudación 2")
    print("La difenrencia es", sum(lista_recauda_2) - sum(lista_recauda_1) )

"""

# PROBLEMA 10

""" ciudad = "Huancayo"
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
