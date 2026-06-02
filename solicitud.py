class Solicitud:

    def __init__(
            self,
            id_solicitud,
            legajo,
            dias_solicitados):

        self.id = id_solicitud
        self.legajo = legajo
        self.dias_solicitados = dias_solicitados
        self.estado = "Pendiente"

    def aprobar(self):

        self.estado = "Aprobada"

    def rechazar(self):

        self.estado = "Rechazada"

    def mostrar(self):

        print(
            f"\nSolicitud #{self.id}"
        )

        print(
            f"Legajo: {self.legajo}"
        )

        print(
            f"Días: {self.dias_solicitados}"
        )

        print(
            f"Estado: {self.estado}"
        )