class Estudiante:
    def guardar_datos(self):
        self.codigo = str(input("Ingrese su CODIGO: "))
        self.nombres = str(input("Ingrese su nombre: "))
        while True:
            try:
                self.nota = int(input("Ingrese tu nota final (0 a 20): "))
                if 0 <= self.nota <= 20:
                    break
                print("Nota inválida. Debe estar entre 0 y 20.")
            except ValueError:
                print("Debe ingresar un número entero.")

    def imprimi_pantalla(self):
        print("El codigo del estudiante es: ", self.codigo)
        print("El nombre del estudiante es: ", self.nombres)        
        print("La nota final del estudiante es: ", self.nota)

    def mostrar_estado(self):
        if 11 < self.nota <=20:
            print("Estado: Se encuentra APROBADO")
        else:
            print("Estado: Se encuentra REPROBADO")
#PP
estudiante_1 = Estudiante()
estudiante_1.guardar_datos()
estudiante_1.imprimi_pantalla()
print("#########################")
estudiante_1.mostrar_estado()


