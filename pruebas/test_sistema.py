import os
import unittest
from modelo.entidades import Paciente, Usuario, Cita, Atencion
from modelo.excepciones import ErrorNegocio
from modelo.reportes import filtrar_atenciones_periodo, consolidar_por_diagnostico
from datos.conexion import ConexionSQLite
from datos.dao import PacienteDAO, CitaDAO


class TestSistemaRural(unittest.TestCase):

    def setUp(self):
        self.db_test = "test_temporal.db"
        if os.path.exists(self.db_test):
            os.remove(self.db_test)
        ConexionSQLite._instancia = None
        self.paciente_dao = PacienteDAO(self.db_test)
        self.cita_dao = CitaDAO(self.db_test)

    def tearDown(self):
        ConexionSQLite(self.db_test).cerrar()
        if os.path.exists(self.db_test):
            os.remove(self.db_test)

    def test_01_rechazo_dni_duplicado(self):
        p1 = Paciente("70000001", "Milagros", "Cordova", "08/06/2006", "F", "Santa Clotilde", "998877663")
        self.paciente_dao.guardar(p1)
        with self.assertRaises(ErrorNegocio):
            self.paciente_dao.guardar(p1)

    def test_02_rechazo_cita_superpuesta(self):
        c1 = Cita("70000001", "Dra. Quispe", "2026-11-25", "08:00")
        c2 = Cita("70000002", "Dra. Quispe", "2026-11-25", "08:00")
        self.cita_dao.programar(c1)
        with self.assertRaises(ErrorNegocio):
            self.cita_dao.programar(c2)

    def test_03_seguridad_hash_contrasena(self):
        u = Usuario("71112222", "Marta", "Rios", "mrios", "Admision", password_plano="ClaveSegura2026")
        hash_guardado, _ = u.datos_seguridad
        self.assertNotEqual(hash_guardado, "ClaveSegura2026")
        self.assertTrue(u.verificar_password("ClaveSegura2026"))
        self.assertFalse(u.verificar_password("ClaveIncorrecta"))

    def test_04_reporte_funcional_diagnosticos(self):
        lista = [
            Atencion("70000001", "2026-11-10", "Fiebre", "Malaria", "Tratamiento A", "Dr. Lopez"),
            Atencion("70000002", "2026-11-12", "Tos", "IRA", "Tratamiento B", "Dr. Lopez"),
            Atencion("70000003", "2026-11-15", "Fiebre", "Malaria", "Tratamiento A", "Dra. Quispe"),
        ]
        filtradas = filtrar_atenciones_periodo(lista, "2026-11-01", "2026-11-30")
        resumen = consolidar_por_diagnostico(filtradas)
        self.assertEqual(resumen["Malaria"], 2)
        self.assertEqual(resumen["IRA"], 1)


if __name__ == "__main__":
    unittest.main()
