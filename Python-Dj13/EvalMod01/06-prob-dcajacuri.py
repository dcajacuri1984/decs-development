#PROBELA 06

numero = int(input("Mostrar la tabla del: "))
contador = 0

while contador < 13:
    multiplicacion = numero * contador      
    print(f"{numero} * {contador} = {multiplicacion} ")
    contador = contador + 1
