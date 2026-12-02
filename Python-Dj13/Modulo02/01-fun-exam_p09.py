#DC
def validar_contraseña(clave_correcta): # Función con parámetro: 
    #Recibe la clave correcta y devuelve el resultado final
    #Proceso: se permiten máximo 3 intentos
    for intento in range(1, 4): # Inicio en 1 y fin en 3 (incluido)
        clave_ingresada = input(f"Intento {intento} de 3 - Ingrese la contraseña: ")

        #Si la clave coincide, se devuelve el mensaje de bienvenida y la función termina
        if clave_ingresada == clave_correcta:
            return "Acceso al concedido"

    #Si el bucle termina sin acertar, se agotaron los 3 intentos
    return "Cuenta bloqueada"

#PP
#Ingreso por teclado de la contraseña correcta
clave_correcta = input("Cree la contraseña correcta: ")

#Invocamos la función enviando la clave correcta como argumento y guardamos lo que devuelve
resultado = validar_contraseña(clave_correcta)

#Salida: el programa principal muestra el resultado en pantalla
print(resultado)