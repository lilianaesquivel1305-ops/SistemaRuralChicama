from pathlib import Path

class Configuracion:
    """Singleton: mantiene una única configuración de rutas por proceso."""
    _instancia = None

    def __new__(cls):
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
            cls._instancia._ruta_base = Path(__file__).resolve().parent.parent
        return cls._instancia

    @property
    def archivo_datos(self) -> Path:
        return self._ruta_base / "datos" / "registros.txt"
