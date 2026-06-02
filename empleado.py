class Empleado:

    def __init__(
            self,
            legajo,
            nombre,
            dias_disponibles):

        self.legajo = legajo
        self.nombre = nombre
        self.dias_disponibles = int(dias_disponibles)

    def tiene_dias_suficientes(
            self,
            dias_solicitados):

        return (
            dias_solicitados <=
            self.dias_disponibles
        )

    def descontar_dias(self, dias):

        self.dias_disponibles -= dias

    def mostrar_datos(self):

        print(
            f"\nLegajo: {self.legajo}"
        )

        print(
            f"Nombre: {self.nombre}"
        )

        print(
            f"Días disponibles: "
            f"{self.dias_disponibles}"
        )