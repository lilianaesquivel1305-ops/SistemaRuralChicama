import csv
from pathlib import Path
from .modelos import Paciente, Atencion, DetalleAtencion

class ErrorRepositorio(Exception):
    """Error controlado de lectura o escritura del archivo local."""

class Repositorio:
    """Responsabilidad única: persistir y recuperar datos separados por |."""
    def __init__(self, ruta):
        self.ruta = Path(ruta)

    def cargar(self):
        pacientes, atenciones = {}, []
        if not self.ruta.exists():
            return pacientes, atenciones
        actual = None
        try:
            with self.ruta.open(encoding="utf-8", newline="") as archivo:
                for fila in csv.reader(archivo, delimiter="|"):
                    if not fila:
                        continue
                    if fila[0] == "PACIENTES":
                        continue
                    if fila[0] == "ATENCION":
                        if actual is None or len(fila) != 5:
                            raise ValueError("Atención sin paciente asociado o con columnas incorrectas.")
                        _, fecha, diagnostico, tratamiento, observaciones = fila
                        atenciones.append(Atencion(
                            f"INI-{len(atenciones)+1:04d}", fecha, actual.codigo,
                            DetalleAtencion(diagnostico, tratamiento, observaciones)
                        ))
                    elif len(fila) == 5:
                        p = Paciente(*fila)
                        pacientes[p.codigo] = p
                        actual = p
                    else:
                        raise ValueError("Fila de paciente con formato incorrecto.")
        except (OSError, UnicodeError, csv.Error, ValueError) as exc:
            raise ErrorRepositorio(f"No se pudo leer el archivo de datos: {exc}") from exc
        return pacientes, atenciones

    def guardar(self, pacientes, atenciones):
        self.ruta.parent.mkdir(parents=True, exist_ok=True)
        temporal = self.ruta.with_suffix(".tmp")
        por_paciente = {}
        for a in atenciones:
            por_paciente.setdefault(a.paciente_codigo, []).append(a)
        try:
            with temporal.open("w", encoding="utf-8", newline="") as archivo:
                escritor = csv.writer(archivo, delimiter="|", lineterminator="\n")
                escritor.writerow(["PACIENTES"])
                for p in sorted(pacientes.values(), key=lambda x: x.codigo):
                    escritor.writerow([p.codigo,p.nombre,p.nacimiento,p.celular,p.fecha_registro])
                    for a in sorted(por_paciente.get(p.codigo, []), key=lambda x: x.fecha):
                        d = a.detalle
                        escritor.writerow(["ATENCION",a.fecha,d.diagnostico,d.tratamiento,d.observaciones])
            temporal.replace(self.ruta)
        except OSError as exc:
            temporal.unlink(missing_ok=True)
            raise ErrorRepositorio(f"No se pudieron guardar los datos: {exc}") from exc
