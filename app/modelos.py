from dataclasses import dataclass
from uuid import uuid4

@dataclass(frozen=True)
class Paciente:
    codigo: str
    nombre: str
    nacimiento: str
    celular: str
    fecha_registro: str

@dataclass(frozen=True)
class DetalleAtencion:
    diagnostico: str
    tratamiento: str
    observaciones: str = ""

@dataclass(frozen=True)
class Atencion:
    id: str
    fecha: str
    paciente_codigo: str
    detalle: DetalleAtencion

class FabricaAtenciones:
    """Factory: centraliza la creación de objetos Atencion."""
    @staticmethod
    def crear(fecha: str, paciente: Paciente, detalle: DetalleAtencion) -> Atencion:
        return Atencion(uuid4().hex, fecha, paciente.codigo, detalle)
