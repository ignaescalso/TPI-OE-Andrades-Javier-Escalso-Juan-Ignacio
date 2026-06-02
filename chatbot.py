from estados import Estado
from database import Database
from solicitud import Solicitud


class ChatBotVacaciones:

    def __init__(self):

        self.estado = Estado.INICIO

        self.id_solicitud = 1

    def iniciar(self):

        print(
            "\n=== SISTEMA DE "
            "VACACIONES ==="
        )

        self.estado = (
            Estado.VALIDAR_EMPLEADO
        )

        legajo = input(
            "\nIngrese legajo: "
        ).strip()

        if not legajo.isdigit():

            print(
                "ERROR: El legajo "
                "debe ser numérico."
            )

            return

        empleado = (
            Database.buscar_empleado(
                legajo
            )
        )

        if empleado is None:

            print(
                "Empleado inexistente."
            )

            return

        empleado.mostrar_datos()

        self.estado = (
            Estado.CONSULTAR_SALDO
        )

        try:

            dias = int(
                input(
                    "\nCantidad de "
                    "días solicitados: "
                )
            )

        except ValueError:

            print(
                "Debe ingresar "
                "un número."
            )

            return

        if dias <= 0:

            print(
                "Los días deben ser "
                "mayores que cero."
            )

            return

        if not empleado.\
                tiene_dias_suficientes(
                    dias):

            print(
                "\nSaldo insuficiente."
            )

            return

        self.estado = (
            Estado.REGISTRAR_SOLICITUD
        )

        solicitud = Solicitud(
            self.id_solicitud,
            empleado.legajo,
            dias
        )

        Database.guardar_solicitud(
            solicitud
        )

        print(
            "\nSolicitud registrada."
        )

        self.estado = (
            Estado.APROBACION_SUPERVISOR
        )

        aprobacion = input(
            "\nSupervisor aprueba "
            "(s/n): "
        ).lower()

        while aprobacion not in [
            "s",
            "n"
        ]:

            aprobacion = input(
                "Ingrese s o n: "
            ).lower()

        if aprobacion == "n":

            solicitud.rechazar()

            print(
                "\nSolicitud "
                "rechazada."
            )

            return

        solicitud.aprobar()

        self.estado = (
            Estado.ACTUALIZAR_REGISTROS
        )

        empleado.descontar_dias(
            dias
        )

        print(
            "\nSolicitud aprobada."
        )

        print(
            f"Días restantes: "
            f"{empleado.dias_disponibles}"
        )

        self.estado = Estado.FIN