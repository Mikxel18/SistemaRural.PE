import sqlite3
from datos.conexion import ConexionSQLite
from modelo.entidades import Paciente, Cita, Atencion
from modelo.excepciones import ErrorNegocio


class PacienteDAO:
    """Patrón DAO para persistencia de pacientes en SQLite."""

    def __init__(self, ruta_db: str = "nueva_vida.db"):
        self.db = ConexionSQLite(ruta_db)

    def guardar(self, paciente: Paciente):
        try:
            cursor = self.db.conn.cursor()
            cursor.execute(
                "INSERT INTO pacientes VALUES (?, ?, ?, ?, ?, ?, ?)",
                (paciente.dni, paciente.nombres, paciente.apellidos,
                 paciente.fecha_nacimiento, paciente.sexo,
                 paciente.comunidad, paciente.telefono)
            )
            self.db.conn.commit()
        except sqlite3.IntegrityError:
            raise ErrorNegocio(f"Ya existe un paciente registrado con el DNI {paciente.dni}.")

    def buscar(self, criterio: str) -> list:
        cursor = self.db.conn.cursor()
        patron = f"%{criterio.strip().upper()}%"
        cursor.execute(
            "SELECT * FROM pacientes WHERE dni LIKE ? OR apellidos LIKE ?",
            (patron, patron)
        )
        return [Paciente(*fila) for fila in cursor.fetchall()]


class CitaDAO:
    """Patrón DAO para programación y control de citas médicas."""

    def __init__(self, ruta_db: str = "nueva_vida.db"):
        self.db = ConexionSQLite(ruta_db)

    def programar(self, cita: Cita):
        try:
            cursor = self.db.conn.cursor()
            cursor.execute(
                "INSERT INTO citas (dni_paciente, profesional, fecha, hora, estado) VALUES (?, ?, ?, ?, ?)",
                (cita.dni_paciente, cita.profesional, cita.fecha, cita.hora, cita.estado)
            )
            self.db.conn.commit()
        except sqlite3.IntegrityError:
            raise ErrorNegocio("El profesional ya tiene una cita programada en esa fecha y hora.")

    def listar_todas(self) -> list:
        cursor = self.db.conn.cursor()
        cursor.execute("SELECT dni_paciente, profesional, fecha, hora, estado, id FROM citas")
        return [Cita(*fila) for fila in cursor.fetchall()]


class AtencionDAO:
    """Patrón DAO para registro y consulta de atenciones clínicas."""

    def __init__(self, ruta_db: str = "nueva_vida.db"):
        self.db = ConexionSQLite(ruta_db)

    def guardar(self, atencion: Atencion):
        cursor = self.db.conn.cursor()
        cursor.execute(
            "INSERT INTO atenciones (dni_paciente, fecha, motivo, diagnostico, tratamiento, profesional) VALUES (?, ?, ?, ?, ?, ?)",
            (atencion.dni_paciente, atencion.fecha, atencion.motivo,
             atencion.diagnostico, atencion.tratamiento, atencion.profesional)
        )
        self.db.conn.commit()

    def listar_todas(self) -> list:
        cursor = self.db.conn.cursor()
        cursor.execute("SELECT dni_paciente, fecha, motivo, diagnostico, tratamiento, profesional FROM atenciones")
        return [Atencion(*fila) for fila in cursor.fetchall()]
