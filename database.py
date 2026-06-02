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

        with open(
                Database.ARCHIVO_EMPLEADOS,
                newline="",
                encoding="utf-8") as archivo:

            lector = csv.DictReader(
                archivo
            )

            for fila in lector:

                if fila["legajo"] == legajo:

                    return Empleado(
                        fila["legajo"],
                        fila["nombre"],
                        fila[
                            "dias_disponibles"
                        ]
                    )

        return None

    @staticmethod
    def guardar_solicitud(
            solicitud):

        with open(
                Database.ARCHIVO_SOLICITUDES,
                "a",
                newline="",
                encoding="utf-8") as archivo:

            escritor = csv.writer(
                archivo
            )

            escritor.writerow([
                solicitud.id,
                solicitud.legajo,
                solicitud.dias_solicitados,
                solicitud.estado
            ])