class Libro:
    def __init__(self, titulo, autor, stock):
        self.titulo = titulo
        self.autor = autor
        self.stock = stock

    def mostrar_info(self):
        print("Se tiene en stock ", self.stock," del libro", self.titulo, "del autor: ", self.autor)

    def verificar_disponibilidad(self):
        if self.stock < 1:
            print("No se tiene en stock el libro ", self.titulo)
        else:
            print("Stock ", self.stock," del libro", self.titulo)
   
# PP
print("_________ INGRESA DATOS _________")
titulo = input("Ingrese el título de un libro: ")
autor = input("Ingrese el nombre del autor: ")
stock = int(input("Ingrese el stock: "))
print("--------- IMPRIME DATOS ----------")
calculo_1 = Libro(titulo, autor, stock)
print("--------- MUESTRA INFORMACIÓN ---------")
calculo_1.mostrar_info()
print("--------- VERIFICA DISPONIBILIDAD ----------")
calculo_1.verificar_disponibilidad()