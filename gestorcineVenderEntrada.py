from datetime import datetime

# =====================================================================
# GESTOR CINE - MÓDULO DE VENTA Y ACTUALIZACIÓN 
# =====================================================================
class GestorCine:
    def __init__(self, sesiones=None, clientes=None, entradas=None):
        # Pueden pasarse colecciones compartidas con los grupos 5 y 6
        self.sesiones = sesiones if sesiones is not None else {}      # dict[sesion_id, Sesion]
        self.clientes = clientes if clientes is not None else {}      # dict[dni, Cliente]
        self.entradas = entradas if entradas is not None else []      # list[Entrada]

    def _calcular_precio_final(self, sesion: Sesion, cliente: Cliente) -> float:
        """
        Calcula el precio final de la entrada.
        Ajustable según las reglas que defina el equipo (descuentos, recargos, etc.).
        """
        return round(float(sesion.precio_base), 2)

    def vender_entrada(self, sesion_id: str, butaca: Butaca, cliente_data, persistir: bool = True) -> Entrada:
        if sesion_id not in self.sesiones:
            raise ValueError(f"No existe una sesión con ID '{sesion_id}'.")

        sesion = self.sesiones[sesion_id]

        if not isinstance(butaca, Butaca):
            raise TypeError("La butaca debe ser una instancia de Butaca.")

        if butaca.sala != sesion.sala:
            raise ValueError(f"La butaca {butaca} no pertenece a la sala '{sesion.sala.nombre}'.")

        self._borrar_butaca_disponible(sesion_id, butaca)

        cliente = self._obtener_o_crear_cliente(cliente_data)
        precio_final = self._calcular_precio_final(sesion, cliente)

        entrada = Entrada(
            sesion=sesion,
            butaca=butaca,
            cliente=cliente,
            precio_final=precio_final,
        )

        cliente.acumular_compra(precio_final, entrada=entrada)
        self.entradas.append(entrada)

        if persistir:
            self.guardar_en_txt()

        return entrada

"""

if __name__ == "__main__":
    peli = Pelicula("Interstellar", 169, "Ciencia Ficción", "PG-13")
    sala1 = Sala("Sala 1", 100)
    sesion1 = Sesion("S1", peli, sala1, "2026-11-25 19:30", 8.50)

    # Si ya existe el .txt de una ejecución anterior, carga clientes, ventas y butacas vendidas
    gestor = GestorCine(sesiones={"S1": sesion1}, ruta_txt="datos_venta_cine.txt")

    b1 = Butaca(sala1, "A", 1)
    b2 = Butaca(sala1, "A", 2)

    print("Butacas disponibles antes de vender:", len(gestor.butacas_disponibles["S1"]))

    # Primera compra (si b1 ya se vendió en una ejecución anterior, mostrará el error y seguirá)
    try:
        e1 = gestor.vender_entrada("S1", b1, {"nombre": "Laura Gómez", "dni": "12345678A"})
        print("Venta 1:", e1)
    except ValueError as err:
        print("Aviso venta 1:", err)

    # Segunda compra: mismo cliente (se reutiliza y suma al acumulado)
    try:
        e2 = gestor.vender_entrada("S1", b2, {"nombre": "Laura Gómez", "dni": "12345678a"})
        print("Venta 2:", e2)
    except ValueError as err:
        print("Aviso venta 2:", err)

    if "12345678A" in gestor.clientes:
        print("Acumulado Laura:", gestor.clientes["12345678A"].importe_total_acumulado)

    print("Butacas disponibles tras ventas:", len(gestor.butacas_disponibles["S1"]))
    print("B1 sigue disponible?:", b1 in gestor.butacas_disponibles["S1"])

    # Intento de vender butaca ya ocupada
    try:
        gestor.vender_entrada("S1", b1, {"nombre": "Carlos Ruiz", "dni": "87654321B"})
    except ValueError as err:
        print("Error esperado al repetir butaca:", err)

    # Comprobación de persistencia creando otro gestor que lee el mismo .txt
    gestor_recargado = GestorCine(sesiones={"S1": sesion1}, ruta_txt="datos_venta_cine.txt")
    print("Total entradas cargadas desde .txt:", len(gestor_recargado.entradas))
    if "12345678A" in gestor_recargado.clientes:
        print("Acumulado Laura tras recargar .txt:", gestor_recargado.clientes["12345678A"].importe_total_acumulado)
        
"""