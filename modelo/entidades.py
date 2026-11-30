import hashlib
import os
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


class Usuario(Persona):
    """Usuario del sistema con credenciales protegidas mediante hash SHA-256 y sal."""

    def __init__(self, dni: str, nombres: str, apellidos: str,
                 username: str, rol: str, password_plano: str = None,
                 password_hash: str = None, salt: str = None):
        super().__init__(dni, nombres, apellidos)
        self.__username = username.strip().lower()
        self.__rol = rol.strip()
        if password_plano:
            self.__salt = os.urandom(16).hex()
            self.__password_hash = self.__generar_hash(password_plano, self.__salt)
        else:
            self.__salt = salt
            self.__password_hash = password_hash

    @staticmethod
    def __generar_hash(password: str, salt_hex: str) -> str:
        return hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            bytes.fromhex(salt_hex),
            100_000
        ).hex()

    def verificar_password(self, password_ingresado: str) -> bool:
        return self.__generar_hash(password_ingresado, self.__salt) == self.__password_hash

    @property
    def username(self) -> str:
        return self.__username

    @property
    def rol(self) -> str:
        return self.__rol

    @property
    def datos_seguridad(self) -> tuple:
        return (self.__password_hash, self.__salt)


class Cita:
    """Representa una cita médica programada en la agenda del establecimiento."""

    def __init__(self, dni_paciente: str, profesional: str, fecha: str,
                 hora: str, estado: str = "Pendiente", id_cita: int = None):
        self.__id_cita = id_cita
        self.__dni_paciente = dni_paciente
        self.__profesional = profesional.strip()
        self.__fecha = fecha.strip()
        self.__hora = hora.strip()
        self.__estado = estado

    @property
    def id_cita(self):
        return self.__id_cita

    @property
    def dni_paciente(self) -> str:
        return self.__dni_paciente

    @property
    def profesional(self) -> str:
        return self.__profesional

    @property
    def fecha(self) -> str:
        return self.__fecha

    @property
    def hora(self) -> str:
        return self.__hora

    @property
    def estado(self) -> str:
        return self.__estado


class Atencion:
    """Registro clínico de una atención médica brindada al paciente."""

    def __init__(self, dni_paciente: str, fecha: str, motivo: str,
                 diagnostico: str, tratamiento: str, profesional: str):
        if not diagnostico.strip():
            raise ErrorNegocio("El diagnóstico clínico es obligatorio.")
        self.__dni_paciente = dni_paciente
        self.__fecha = fecha.strip()
        self.__motivo = motivo.strip()
        self.__diagnostico = diagnostico.strip().upper()
        self.__tratamiento = tratamiento.strip()
        self.__profesional = profesional.strip()

    @property
    def dni_paciente(self) -> str:
        return self.__dni_paciente

    @property
    def fecha(self) -> str:
        return self.__fecha

    @property
    def motivo(self) -> str:
        return self.__motivo

    @property
    def diagnostico(self) -> str:
        return self.__diagnostico

    @property
    def tratamiento(self) -> str:
        return self.__tratamiento

    @property
    def profesional(self) -> str:
        return self.__profesional
