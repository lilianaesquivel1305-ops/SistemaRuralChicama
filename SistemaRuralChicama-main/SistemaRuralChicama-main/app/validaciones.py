import re
from datetime import date
from unicodedata import combining, normalize
from .modelos import Paciente, DetalleAtencion

class Validador:
    @staticmethod
    def texto(valor, campo):
        if not isinstance(valor, str) or not valor.strip() or not valor.strip().isprintable():
            raise ValueError(f"El campo {campo} es obligatorio.")
        return valor.strip()

    @staticmethod
    def fecha(valor, campo):
        try:
            fecha = date.fromisoformat(Validador.texto(valor, campo))
        except ValueError as exc:
            raise ValueError(f"{campo} debe tener formato AAAA-MM-DD y ser válida.") from exc
        return fecha

    def paciente(self, codigo, nombre, nacimiento, celular):
        codigo = self.texto(codigo, "código").upper()
        if not re.fullmatch(r"PAC-[0-9]{2,4}", codigo):
            raise ValueError("El código debe tener formato PAC-01.")
        nombre = self.texto(nombre, "nombre")
        if not any(c.isalpha() for c in nombre):
            raise ValueError("El nombre debe contener letras.")
        nac = self.fecha(nacimiento, "fecha de nacimiento")
        if nac > date.today():
            raise ValueError("La fecha de nacimiento no puede ser futura.")
        celular = self.texto(celular, "celular")
        if not re.fullmatch(r"9[0-9]{8}", celular):
            raise ValueError("El celular ficticio debe tener 9 dígitos y empezar con 9.")
        return Paciente(codigo, nombre, nac.isoformat(), celular, date.today().isoformat())

    def atencion(self, paciente, fecha, diagnostico, tratamiento, observaciones=""):
        f = self.fecha(fecha, "fecha de atención")
        nacimiento = date.fromisoformat(paciente.nacimiento)
        if not nacimiento <= f <= date.today():
            raise ValueError("La fecha de atención debe estar entre nacimiento y hoy.")
        detalle = DetalleAtencion(
            self.texto(diagnostico, "diagnóstico"),
            self.texto(tratamiento, "tratamiento"),
            observaciones.strip()
        )
        return f.isoformat(), detalle

def normalizar(texto):
    return "".join(c for c in normalize("NFD", texto.casefold()) if not combining(c))
