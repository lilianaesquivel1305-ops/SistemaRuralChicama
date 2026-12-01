# SistemaRural-PE

Sistema demostrativo de escritorio para administrar pacientes y atenciones de un establecimiento de salud rural. Está desarrollado en Python 3.10 o superior y usa únicamente la biblioteca estándar.

> **Aviso:** todos los registros incluidos son ficticios y se usan exclusivamente para pruebas académicas. No utilizar este programa para almacenar historias clínicas reales.

## Funcionalidades
- Listado de pacientes y búsqueda por código, nombre o celular ficticio.
- Registro validado de pacientes.
- Registro de atenciones vinculadas a un paciente.
- Persistencia local en `datos/registros.txt`.
- Interfaz gráfica de escritorio con Tkinter.
- Pruebas automatizadas con `unittest`.

## Requisitos
- Python 3.10 o superior.
- Tkinter, normalmente incluido en las instalaciones oficiales de Python para Windows.

No se requieren paquetes externos ni conexión a internet.

## Instalación y ejecución en Windows
1. Descarga y descomprime `SistemaRural_PE.zip`.
2. Abre la carpeta `SistemaRural_PE` desde Visual Studio Code (`File > Open Folder`).
3. Abre una terminal (`Terminal > New Terminal`).
4. Ejecuta:

```powershell
python main.py
```

Si Windows no reconoce `python`, prueba `py main.py`.

## Ejecutar las pruebas
Desde la carpeta raíz del proyecto:

```powershell
python -m unittest discover -s pruebas -v
```

Se incluyen ocho pruebas automatizadas. Los resultados reales se obtienen al ejecutar el comando en el equipo.

## Estructura
```text
SistemaRural_PE/
├── app/
│   ├── configuracion.py
│   ├── interfaz.py
│   ├── modelos.py
│   ├── repositorio.py
│   ├── servicios.py
│   └── validaciones.py
├── datos/
│   └── registros.txt
├── documentacion/
│   └── diagrama_uml.md
├── pruebas/
│   └── test_sistema.py
├── main.py
└── README.md
```

## Decisiones de diseño
- **POO:** entidades `Paciente`, `Atencion` y `DetalleAtencion`, junto con servicios y repositorio encapsulados.
- **Enfoque funcional:** `filter`, `map`, `sorted` y funciones lambda para consultar y transformar colecciones.
- **Singleton:** `Configuracion` mantiene una única instancia de configuración.
- **Factory:** `FabricaAtenciones` centraliza la creación de atenciones.
- **SOLID:** responsabilidad única en repositorio/interfaz/servicio y dependencia del servicio respecto a un repositorio recibido por constructor.
- **Persistencia:** archivo delimitado por `|`, con escritura temporal y reemplazo para reducir el riesgo de archivos incompletos.

## Datos y privacidad
Los nombres y números incluidos son ficticios. El archivo local no está cifrado y no debe contener datos reales de salud, identificadores oficiales ni información sensible. Para un uso real se necesitarían controles de acceso, cifrado, auditoría, copias de seguridad y revisión normativa.

## Alcance y limitaciones
Este es un prototipo académico local: no ofrece sincronización entre establecimientos, autenticación, cifrado, respaldo automático ni validación clínica. No sustituye un sistema oficial de historia clínica.

## Control de versiones
El repositorio se entrega sin historial Git preconstruido. Para cumplir el requisito de versionado, el equipo debe crear un repositorio público y registrar commits reales, descriptivos y en español. No se deben inventar commits ni evidencias.

## Declaración de apoyo de IA
El equipo debe declarar el uso de herramientas de IA conforme al formato institucional del aula virtual y revisar, comprender, ejecutar y adaptar el código antes de sustentarlo.
