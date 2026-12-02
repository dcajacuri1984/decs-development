# PROBLEMA 10
#De los ejemplos propuestos en clase.

#Definición de variables con sus respectivos valores
ciudad = "Huancayo"   # variable de tipo texto (str)
pais = "Perú"         # variable de tipo texto (str)
año = 2026            # variable de tipo entero (int)
#Dependiendo de como se escribieron mostrarán en pantalla
 
#1. IMPRESIÓN SIMPLE
# Cada print muestra e valor asignado a su respectiva variable
print(ciudad)         # muestra: Huancayo
print(pais)           # muestra: Perú

#2. IMPRESIÓN CON COMAS
#La coma separa los valores y print agrega un espacio entre ellos
print(ciudad, pais)                                  # muestra los valores asignados a las variables
print("Tu ciudad natal es", ciudad)                  # muestra el texto del print  + valor asignado a la variable
print("Tu país de origen es", pais)                  # muestra el texto del print  + valor asignado a la variable
print("Me encanta", ciudad, "así como mi", pais)     # muestra el texto del print  + valores de 2 variables

#3. IMPRESIÓN CON format()
# Cada usa {} dentro del texto del print, cada {} reemplaza los valores asignados en la impresión
# luego de los ""se coloca .format y se coloca los nombres de las variables en el respectivo orden.
print("Me encanta la ciudad de {} así como mi hermoso {}".format(ciudad, pais))
print("Ciudad {} país {} año {}".format(ciudad, pais, año))   # También acepta números

#4. IMPRESIÓN CON EL OPERADOR %
# %s = valor asignado a la variable; los valores se pasan desde una lista/tupla después del %
# Aquí %s recibe año, ciudad y pais en ese orden
print("Ahora en el %s me encanta %s así como mi %s hermoso" % (año, ciudad, pais))

#5. IMPRESIÓN CON f-string (Python 3.6 en adelante) 
# Se escribe f antes de las comillas y las variables van dentro de {variable} al imprimir en pantalla se reemplazan 
# por el valor asignado a la variable
print(f"ME ENCANTA {ciudad} ASÍ COMO MI {pais}")
