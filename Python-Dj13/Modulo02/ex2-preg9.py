""" class Producto:
    def __init__(self, codigo, nombre, precio, stock):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.stock = stock
        print("El producto", self.nombre, " tiene codigo ;", self.codigo)

    def calcular_total_invetario (self):
        self.total = self.precio * self.stock

    def __str__(self):
        return "El producto {}, con codugo: {}, con precio {} y stock: {}. HACE UN TOTAL {} ".format(self.nombre, self.codigo, self.precio, self.stock, self.total)
        

# PP
micalculo = Producto("C2026-1", "Iphone 15", 7500, 11)
print(micalculo) """

class Producto:
    def __init__(self, codigo, nombre, precio, stock):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.stock = stock
        print("El producto", self.nombre, " tiene codigo ;", self.codigo)

    def calcular_total_invetario (self):
        self.total = self.precio * self.stock

    def __str__(self):
        return "El producto {}, con codugo: {}, con precio {} y stock: {}. HACE UN TOTAL {} ".format(self.nombre, self.codigo, self.precio, self.stock, self.total)
        

# PP
micalculo = Producto("C2026-1", "Iphone 15", 7500, 11)
micalculo.calcular_total_invetario()
print(micalculo)