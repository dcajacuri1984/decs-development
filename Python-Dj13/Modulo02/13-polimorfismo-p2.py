""" class JefedeEquipo:
    def __init__(self, sueldo, porcentaje_bono):
        self.dni = 45121215
        self.sueldo = sueldo
        self.bono = sueldo = sueldo * porcentaje_bono
    def mensaje (self):
        print("El jefe de equipo recibirá un bono de: ", self.bono, "sobre su sueldo de ", self.sueldo)

class Colaborador:
    def __init__(self, sueldo, porcentaje_comisiones):
        self.especialidad = "Asesor de ventas"
        self.sueldo = sueldo
        self.bono = sueldo * porcentaje_comisiones
    def mensaje(self):
        print("El bono del colaborador dera: ", self.bono)

def llamarMetodo(objeto):
    objeto.mensaje()

Trabajador1 = JefedeEquipo(3500, 0.30)
llamarMetodo(Trabajador1)

Trabajador2= Colaborador(2500, 0.10)
llamarMetodo(Trabajador2) """

class JefedeEquipo:
    def __init__(self, sueldo, porcentaje_bono):
        self.dni = 45121215
        self.sueldo = sueldo
        self.bono = sueldo = sueldo * porcentaje_bono
    def mensaje (self):
        print("El jefe de equipo recibirá un bono de: ", self.bono, "sobre su sueldo de ", self.sueldo)

class Colaborador(JefedeEquipo):
    def __init__(self, sueldo, porcentaje_comisiones):
        self.especialidad = "Asesor de ventas"
        self.sueldo = sueldo
        self.bono = sueldo * porcentaje_comisiones
    def mensaje(self):
        print("El bono del colaborador dera: ", self.bono)

Trabajador1 = JefedeEquipo(3500, 0.30)
Trabajador1.mensaje()


print("------------")
Trabajador2= Colaborador(2500, 0.10)
Trabajador2.mensaje()
