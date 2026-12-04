import tempfile
import unittest
from pathlib import Path
from app.repositorio import Repositorio
from app.servicios import ServicioSalud

class PruebasSistema(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.servicio=ServicioSalud(Repositorio(Path(self.tmp.name)/"datos.txt"))

    def tearDown(self):
        self.tmp.cleanup()

    def test_registro_valido(self):
        p=self.servicio.registrar_paciente("PAC-90","Paciente Demo","1990-01-01","900123456")
        self.assertEqual(p.codigo,"PAC-90")
        self.assertEqual(len(self.servicio.listar_pacientes()),1)

    def test_rechaza_codigo_invalido(self):
        with self.assertRaises(ValueError):
            self.servicio.registrar_paciente("90","Paciente Demo","1990-01-01","900123456")

    def test_rechaza_duplicado(self):
        datos=("PAC-90","Paciente Demo","1990-01-01","900123456")
        self.servicio.registrar_paciente(*datos)
        with self.assertRaises(ValueError): self.servicio.registrar_paciente(*datos)

    def test_busqueda_encontrada(self):
        self.servicio.registrar_paciente("PAC-90","María Demo","1990-01-01","900123456")
        self.assertEqual(len(self.servicio.buscar("maria")),1)

    def test_busqueda_sin_coincidencias(self):
        self.servicio.registrar_paciente("PAC-90","María Demo","1990-01-01","900123456")
        self.assertEqual(self.servicio.buscar("inexistente"),[])

    def test_registra_y_consulta_atencion(self):
        self.servicio.registrar_paciente("PAC-90","Paciente Demo","1990-01-01","900123456")
        a=self.servicio.registrar_atencion("PAC-90","2026-01-10","Control ficticio","Orientación general","")
        self.assertEqual(a.paciente_codigo,"PAC-90")
        self.assertEqual(len(self.servicio.historial("PAC-90")),1)

    def test_rechaza_atencion_de_paciente_inexistente(self):
        with self.assertRaises(ValueError):
            self.servicio.registrar_atencion("PAC-77","2026-01-10","Control","Orientación")
            
    def test_resumen(self):
        self.servicio.registrar_paciente("PAC-90","Paciente Demo","1990-01-01","900123456")
        self.servicio.registrar_atencion("PAC-90","2026-01-10","Control","Orientación")
        self.assertEqual(self.servicio.resumen(),{"pacientes":1,"atenciones":1})

if __name__=="__main__":
    unittest.main(verbosity=2)
