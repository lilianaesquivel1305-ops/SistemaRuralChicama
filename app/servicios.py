from functools import partial
from operator import attrgetter
from .modelos import FabricaAtenciones
from .validaciones import Validador, normalizar

class ServicioSalud:
    """Coordina reglas de negocio sin depender de la interfaz gráfica."""
    def __init__(self, repositorio, validador=None):
        self.repositorio = repositorio
        self.validador = validador or Validador()

    def registrar_paciente(self, codigo, nombre, nacimiento, celular):
        pacientes, atenciones = self.repositorio.cargar()
        paciente = self.validador.paciente(codigo,nombre,nacimiento,celular)
        if paciente.codigo in pacientes:
            raise ValueError("Ya existe un paciente con ese código.")
        pacientes[paciente.codigo] = paciente
        self.repositorio.guardar(pacientes, atenciones)
        return paciente

    def listar_pacientes(self):
        pacientes, _ = self.repositorio.cargar()
        # HOF: sorted recibe una función clave (key).
        return sorted(pacientes.values(), key=attrgetter("codigo"))

    def buscar(self, termino):
        pacientes = self.listar_pacientes()
        consulta = normalizar(self.validador.texto(termino, "búsqueda"))
        # HOF: filter aplica un predicado a la colección.
        return list(filter(lambda p: consulta in normalizar(p.codigo + " " + p.nombre + " " + p.celular), pacientes))

    def registrar_atencion(self, codigo, fecha, diagnostico, tratamiento, observaciones=""):
        pacientes, atenciones = self.repositorio.cargar()
        paciente = pacientes.get(codigo.strip().upper())
        if paciente is None:
            raise ValueError("No existe un paciente con ese código.")
        fecha, detalle = self.validador.atencion(paciente,fecha,diagnostico,tratamiento,observaciones)
        atencion = FabricaAtenciones.crear(fecha,paciente,detalle)
        atenciones.append(atencion)
        self.repositorio.guardar(pacientes,atenciones)
        return atencion

    def historial(self, codigo):
        pacientes, atenciones = self.repositorio.cargar()
        if codigo not in pacientes:
            raise ValueError("Paciente no encontrado.")
        # HOF: filter selecciona las atenciones relacionadas.
        return sorted(filter(lambda a: a.paciente_codigo == codigo, atenciones), key=attrgetter("fecha"))

    def resumen(self):
        pacientes, atenciones = self.repositorio.cargar()
        # HOF: map transforma objetos a datos útiles para el resumen.
        nombres = list(map(attrgetter("nombre"), pacientes.values()))
        return {"pacientes": len(nombres), "atenciones": len(atenciones)}
