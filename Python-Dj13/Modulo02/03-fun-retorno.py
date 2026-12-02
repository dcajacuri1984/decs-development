""" def sumaValores(x, y, z):    
    suma = x + y + z
    return suma

x = int(input("Ingresa un número: "))
y = int(input("Ingresa otro número: "))
z = int(input("Ingresa otro número: "))
print(f"La suma es {sumaValores(x, y, z)}") """

""" def halla_area_trapecio (base_mayor, base_menor, altura):
    area_t = ((base_mayor + base_menor) * altura) / 2
    return area_t

print(f" ***** HALLAR EL ÁREA DE UN TRAPECIO *****")
print(f" Ingrese los datos de un trapecio")
b_mayor = int(input("Ingresa la base mayor: "))
b_menor = int(input("Ingresa la base menor: "))
h_altura = int(input("Ingresa la altura: "))

print(f"El área del trapecio es: {halla_area_trapecio(b_mayor, b_mayor, h_altura)}") 

area_trapecio = halla_area_trapecio (b_mayor, b_menor, h_altura)
print(f" EL AREA es {area_trapecio}")
 """

def retornar_mayor (numero_1, numero_2):
    if numero_1 > numero_2:
        numero_mayor = numero_1
    else:
        numero_mayor = numero_2
    return numero_mayor

numero_1 = int (input("Ingrese un 1er número: "))
numero_2 = int (input("Ingrese un 2do número: "))

print(f"El mayor de {numero_1} y {numero_2} es:", retornar_mayor(numero_1, numero_2))



