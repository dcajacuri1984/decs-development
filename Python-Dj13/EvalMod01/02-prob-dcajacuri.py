#PROBLEMA 02

base = 35
altura = 20
area_rectangulo = (base * altura) / 2  

print("-----Problema 02------")
print("PRIMERA FORMA")
print(f"El tríangulo de base  {base} y altura {altura} tiene un área de {area_rectangulo}")

def calculaArea (x, y):
    area_rectangulo = (x * y) / 2
    print(f"La area es {area_rectangulo} cm cuadrados")

print("SEGUNDA FORMA")  
base = int(input("Ingresa la base: "))
altura = int(input("Ingresa la altura: "))
calculaArea(base, altura)