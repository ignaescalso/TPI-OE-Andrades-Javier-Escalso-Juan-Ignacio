import csv

from empleado import Empleado


class Database:

    ARCHIVO_EMPLEADOS = (
        "data/empleado.csv"
    )

    ARCHIVO_SOLICITUDES = (
        "data/solicitudes.csv"
    )

    @staticmethod
    def buscar_empleado(legajo):

        try:

            with open(
                Database.ARCHIVO_EMPLEADOS,
                newline="",
                encoding="utf-8"
            ) as archivo:

                lector = csv.DictReader(
                    archivo
                )

                for fila in lector:

                    if fila["legajo"] == legajo:

                        return Empleado(
                            fila["legajo"],
                            fila["nombre"],
                            fila["dias_disponibles"]
                        )

        except FileNotFoundError:

            print(
                "No se encontró "
                "empleado.csv"
            )

        return None

    @staticmethod
    def actualizar_empleado(
            empleado_actualizado):

        empleados = []

        with open(
            Database.ARCHIVO_EMPLEADOS,
            newline="",
            encoding="utf-8"
        ) as archivo:

            lector = csv.DictReader(
                archivo
            )

            for fila in lector:

                if (
                    fila["legajo"]
                    ==
                    empleado_actualizado.legajo
                ):

                    fila[
                        "dias_disponibles"
                    ] = str(
                        empleado_actualizado.
                        dias_disponibles
                    )

                empleados.append(
                    fila
                )

        with open(
            Database.ARCHIVO_EMPLEADOS,
            "w",
            newline="",
            encoding="utf-8"
        ) as archivo:

            campos = [
                "legajo",
                "nombre",
                "dias_disponibles"
            ]

            escritor = csv.DictWriter(
                archivo,
                fieldnames=campos
            )

            escritor.writeheader()

            escritor.writerows(
                empleados
            )

    @staticmethod
    def obtener_siguiente_id():

        try:

            with open(
                Database.ARCHIVO_SOLICITUDES,
                newline="",
                encoding="utf-8"
            ) as archivo:

                lector = csv.DictReader(
                    archivo
                )

                ids = []

                for fila in lector:

                    try:

                        ids.append(
                            int(
                                fila["id"]
                            )
                        )

                    except ValueError:

                        pass

                if not ids:

                    return 1

                return max(ids) + 1

        except FileNotFoundError:

            return 1

    @staticmethod
    def guardar_solicitud(
            solicitud):

        with open(
            Database.ARCHIVO_SOLICITUDES,
            "a",
            newline="",
            encoding="utf-8"
        ) as archivo:

            escritor = csv.writer(
                archivo
            )

            escritor.writerow([
                solicitud.id,
                solicitud.legajo,
                solicitud.dias_solicitados,
                solicitud.estado
            ])
