from estados import Estado
from database import Database
from solicitud import Solicitud


class ChatBotVacaciones:

    def __init__(self):

        self.estado = Estado.INICIO
        self.id_solicitud = 1

    def pedir_legajo(self):

        while True:

            legajo = input(
                "\nIngrese legajo: "
            ).strip()

            if not legajo.isdigit():

                print(
                    "ERROR: El legajo "
                    "debe contener solo números."
                )

                continue

            empleado = (
                Database.buscar_empleado(
                    legajo
                )
            )

            if empleado is None:

                print(
                    "ERROR: Empleado "
                    "inexistente."
                )

                continue

            return empleado

    def pedir_dias(self, empleado):

        while True:

            try:

                dias = int(
                    input(
                        "\nCantidad de días "
                        "solicitados: "
                    )
                )

            except ValueError:

                print(
                    "ERROR: Debe ingresar "
                    "un número entero."
                )

                continue

            if dias <= 0:

                print(
                    "ERROR: La cantidad "
                    "debe ser mayor que cero."
                )

                continue

            if not empleado.\
                    tiene_dias_suficientes(
                        dias):

                print(
                    f"ERROR: Saldo insuficiente. "
                    f"Dispone de "
                    f"{empleado.dias_disponibles} "
                    f"días."
                )

                continue

            return dias

    def pedir_aprobacion(self):

        while True:

            respuesta = input(
                "\nSupervisor aprueba "
                "(s/n): "
            ).lower().strip()

            if respuesta in ["s", "n"]:

                return respuesta

            print(
                "ERROR: Ingrese "
                "solamente 's' o 'n'."
            )

    def iniciar(self):

        print(
            "\n=== SISTEMA DE "
            "VACACIONES ==="
        )

        try:

            self.estado = (
                Estado.VALIDAR_EMPLEADO
            )

            empleado = (
                self.pedir_legajo()
            )

            empleado.mostrar_datos()

            self.estado = (
                Estado.CONSULTAR_SALDO
            )

            dias = self.pedir_dias(
                empleado
            )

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

            aprobacion = (
                self.pedir_aprobacion()
            )

            if aprobacion == "n":

                solicitud.rechazar()

                print(
                    "\nSolicitud rechazada "
                    "por el supervisor."
                )

                self.estado = Estado.FIN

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

            print(
                "\nProceso finalizado."
            )

        except FileNotFoundError:

            print(
                "\nERROR: No se encontró "
                "el archivo de datos."
            )

        except PermissionError:

            print(
                "\nERROR: No tiene permisos "
                "para acceder a los archivos."
            )

        except Exception as e:

            print(
                f"\nERROR INESPERADO: {e}"
            )
