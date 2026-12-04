from app.configuracion import Configuracion
from app.repositorio import Repositorio
from app.servicios import ServicioSalud
from app.interfaz import VentanaPrincipal

def main():
    configuracion = Configuracion()
    servicio = ServicioSalud(Repositorio(configuracion.archivo_datos))
    VentanaPrincipal(servicio).ejecutar()

if __name__ == "__main__":
    main()
