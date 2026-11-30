import sqlite3


class ConexionSQLite:
    """Patrón Singleton para garantizar una única conexión activa a la base SQLite."""

    _instancia = None

    def __new__(cls, ruta_db: str = "nueva_vida.db"):
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
            cls._instancia.ruta_db = ruta_db
            cls._instancia.conn = sqlite3.connect(ruta_db)
            cls._instancia._inicializar_tablas()
        return cls._instancia

    def _inicializar_tablas(self):
        cursor = self.conn.cursor()
        cursor.executescript("""
            CREATE TABLE IF NOT EXISTS pacientes (
                dni TEXT PRIMARY KEY,
                nombres TEXT NOT NULL,
                apellidos TEXT NOT NULL,
                fecha_nacimiento TEXT,
                sexo TEXT,
                comunidad TEXT,
                telefono TEXT
            );
            CREATE TABLE IF NOT EXISTS citas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                dni_paciente TEXT NOT NULL,
                profesional TEXT NOT NULL,
                fecha TEXT NOT NULL,
                hora TEXT NOT NULL,
                estado TEXT NOT NULL,
                UNIQUE(profesional, fecha, hora)
            );
            CREATE TABLE IF NOT EXISTS atenciones (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                dni_paciente TEXT NOT NULL,
                fecha TEXT NOT NULL,
                motivo TEXT,
                diagnostico TEXT NOT NULL,
                tratamiento TEXT,
                profesional TEXT NOT NULL
            );
        """)
        self.conn.commit()

    def cerrar(self):
        if self.conn:
            self.conn.close()
            ConexionSQLite._instancia = None
