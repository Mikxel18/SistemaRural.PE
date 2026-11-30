from modelo.excepciones import ErrorNegocio


class Persona:
    """Superclase que encapsula los atributos comunes de identificación."""

    def __init__(self, dni: str, nombres: str, apellidos: str):
        self.dni = dni
        self.__nombres = nombres.strip().upper()
        self.__apellidos = apellidos.strip().upper()

    @property
    def dni(self) -> str:
        return self.__dni

    @dni.setter
    def dni(self, valor: str):
        if not valor or not valor.isdigit() or len(valor) != 8:
            raise ErrorNegocio("El DNI debe contener exactamente 8 dígitos numéricos.")
        self.__dni = valor

    @property
    def nombres(self) -> str:
        return self.__nombres

    @property
    def apellidos(self) -> str:
        return self.__apellidos

    @property
    def nombre_completo(self) -> str:
        return f"{self.__apellidos}, {self.__nombres}"


class Paciente(Persona):
    """Entidad que representa a un paciente del C.S. Rural Nueva Vida."""

    def __init__(self, dni: str, nombres: str, apellidos: str,
                 fecha_nacimiento: str, sexo: str, comunidad: str, telefono: str):
        super().__init__(dni, nombres, apellidos)
        self.__fecha_nacimiento = fecha_nacimiento.strip()
        self.__sexo = sexo.strip().upper()
        self.__comunidad = comunidad.strip()
        self.__telefono = telefono.strip()

    @property
    def fecha_nacimiento(self) -> str:
        return self.__fecha_nacimiento

    @property
    def sexo(self) -> str:
        return self.__sexo

    @property
    def comunidad(self) -> str:
        return self.__comunidad

    @property
    def telefono(self) -> str:
        return self.__telefono
