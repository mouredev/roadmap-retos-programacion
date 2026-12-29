# EJERCICIO:
# Empleando tu lenguaje, explora la definición del tipo de dato
# que sirva para definir enumeraciones (Enum).
# Crea un Enum que represente los días de la semana del lunes
# al domingo, en ese orde. Con ese enumerado, crea una operación
# que muestre el nombre del día de la semana dependiendo del número entero
# utilizado (del 1 al 7).

from enum import Enum

def titulo(texto):
    print("=" * 70)
    print(texto)
    print("=" * 70)

def subtitulo(texto):
    print("-" * 10, texto, "-" * 10)

class DiaSemana(Enum):
    """Enumeración que representa los 7 días de la semana."""
    LUNES = 1
    MARTES = 2
    MIERCOLES = 3
    JUEVES = 4
    VIERNES = 5
    SABADO = 6
    DOMINGO = 7

titulo("DÍAS DE LA SEMANA")
for i in range(1, 7 + 1):
    print(DiaSemana(i).name)
print()

# DIFICULTAD EXTRA (opcional):
# Crea un pequeño sistema de gestión del estado de pedidos.
# Implementa una clase que defina un pedido con las siguientes características:
# - El pedido tiene un identificador y un estado.
# - El estado es un Enum con estos valores: PENDIENTE, ENVIADO, ENTREGADO y CANCELADO.
# - Implementa las funciones que sirvan para modificar el estado:
#   - Pedido enviado
#   - Pedido cancelado
#   - Pedido entregado
#   (Establece una lógica, por ejemplo, no se puede entregar si no se ha enviado, etc...)
# - Implementa una función para mostrar un texto descriptivo según el estado actual.
# - Crea diferentes pedidos y muestra cómo se interactúa con ellos.

class CambioEstadoPedidoError(ValueError):
    """Error que representa violación de reglas de negocio al cambiar 
    estados de pedidos."""
    def __init__(self, id, message):
        super().__init__(f"Pedido {id}: {message}")


class EstadoPedido(Enum):
    """Enumeración que representa los estados de un pedido de Compras (Pedido)."""
    PENDIENTE = 1
    ENVIADO = 2
    ENTREGADO = 3
    CANCELADO = 4


class Pedido():
    """Clase que representa un pedido de Compras"""
    def __init__(self, id: str, clave_estado: str = "PENDIENTE"):
        self.__id = id
        self.__estado = EstadoPedido[clave_estado]

    def get_id(self):
        return self.__id

    def get_estado(self):
        return self.__estado

    def enviar(self):
        if self.get_estado() != EstadoPedido.PENDIENTE:
            raise CambioEstadoPedidoError(self.get_id(),
                                          "Solo se pueden enviar pedidos en estado "
                                          "'PENDIENTE'")
        self.__estado = EstadoPedido.ENVIADO

    def entregar(self):
        if self.get_estado() != EstadoPedido.ENVIADO:
            raise CambioEstadoPedidoError(self.get_id(),
                                          "Solo se pueden enviar pedidos en estado "
                                          "'ENVIADO'")
        self.__estado = EstadoPedido.ENTREGADO

    def cancelar(self):
        if self.get_estado() != EstadoPedido.PENDIENTE:
            raise CambioEstadoPedidoError(self.get_id(),
                                          "Solo se pueden cancelar pedidos en estado "
                                          "'PENDIENTE'")
        self.__estado = EstadoPedido.CANCELADO

    def get_descripcion_estado(self):
        descripcion = f"Pedido {self.get_id()}: "

        match self.get_estado():
            case EstadoPedido.PENDIENTE:
                descripcion += "El pedido aún está en almacén."
            case EstadoPedido.ENVIADO:
                descripcion += "El pedido está en camino."
            case EstadoPedido.ENTREGADO:
                descripcion += "El pedido ha sido entregado."
            case EstadoPedido.CANCELADO:
                descripcion += "El pedido ha sido cancelado."

        return descripcion


titulo("SISTEMA DE GESTIÓN DE PEDIDOS")
pedidos = [Pedido("10001"), Pedido("10002", "ENVIADO"),
           Pedido("10003", "ENTREGADO"), Pedido("10004", "CANCELADO")]

for pedido in pedidos:
    print(pedido.get_descripcion_estado())
print()

subtitulo("Enviando pedidos")
for pedido in pedidos:
    try:
        pedido.enviar()
        print(pedido.get_descripcion_estado())
    except ValueError as error:
        print(error)
print()

subtitulo("Entregando pedidos")
for pedido in pedidos:
    try:
        pedido.entregar()
        print(pedido.get_descripcion_estado())
    except ValueError as error:
        print(error)
print()

subtitulo("Cancelar pedidos")
for pedido in pedidos:
    try:
        pedido.cancelar()
        print(pedido.get_descripcion_estado())
    except ValueError as error:
        print(error)
print()

subtitulo("Cancelando un pedido en PENDIENTE")
pedido5 = Pedido("10005", "PENDIENTE")
pedido5.cancelar()
print(pedido5.get_descripcion_estado())