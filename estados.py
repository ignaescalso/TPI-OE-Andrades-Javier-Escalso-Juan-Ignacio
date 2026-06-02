from enum import Enum


class Estado(Enum):

    INICIO = 1

    VALIDAR_EMPLEADO = 2

    CONSULTAR_SALDO = 3

    REGISTRAR_SOLICITUD = 4

    APROBACION_SUPERVISOR = 5

    ACTUALIZAR_REGISTROS = 6

    FIN = 7