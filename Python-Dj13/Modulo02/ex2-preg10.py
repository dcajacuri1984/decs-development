class Vehiculo:
    def __init__(self, marca, modelo, velocidad_maxima):
        self.marca = marca
        self.modelo = modelo
        self.__velocidad_maxima__ = velocidad_maxima

    def mostrar_informacion(self):
        print("Marca:", self.marca)
        print("Modelo:", self.modelo)
        print("Velocidad máxima:", self.__velocidad_maxima__, "km/h")


class AutoDeportivo(Vehiculo):
    def __init__(self, marca, modelo, velocidad_maxima, caballos_fuerza):
        super().__init__(marca, modelo, velocidad_maxima)
        self.caballos_fuerza = caballos_fuerza

    def activar_turbo(self):
        print("El", self.marca, self.modelo, "ha activado el modo turbo con", self.caballos_fuerza, "caballos de fuerza.")


# PP
auto = AutoDeportivo("Ferrari", "F8 Tributo", 340, 710)
auto.mostrar_informacion()
auto.activar_turbo()