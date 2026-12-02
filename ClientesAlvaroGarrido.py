class Persona:
    def __init__(self, nombre, dni):
        self.nombre = nombre
        self.dni = dni


class Cliente(Persona):
    def __init__(self, nombre, dni, importe_total_acumulado=0.0):
        super().__init__(nombre, dni)
        self.importe_total_acumulado = round(float(importe_total_acumulado), 2)
    
    def actualizar_importe_acumulado(self, precio_final):
        precio = float(precio_final)
        if precio >= 0:
            self.importe_total_acumulado = round(float(self.importe_total_acumulado) + precio, 2)
        return self.importe_total_acumulado