# Guion breve para la sustentación

## Demostración sugerida
1. Ejecutar `python main.py`.
2. Mostrar la lista inicial de pacientes ficticios.
3. Buscar `Ana` y luego una palabra inexistente.
4. Registrar un paciente nuevo con código `PAC-90`, nombre `Paciente Demo`, nacimiento `1990-01-01` y celular `900123456`.
5. Intentar registrar un código inválido para mostrar la validación.
6. Seleccionar el paciente y registrar una atención ficticia con fecha válida.
7. Ejecutar `python -m unittest discover -s pruebas -v` y mostrar los resultados del equipo.

## Explicación de paradigmas
- La POO modela pacientes, atenciones, servicios y persistencia como objetos con responsabilidades delimitadas.
- El enfoque funcional transforma y filtra colecciones mediante `map`, `filter`, `sorted` y funciones lambda.
- Se eligieron por legibilidad, facilidad de mantenimiento, reutilización y adecuación al tamaño del módulo.

## Patrones
- Singleton: `Configuracion`, para centralizar la ruta de datos.
- Factory: `FabricaAtenciones`, para centralizar la creación de atenciones.

## SOLID y buenas prácticas
- Responsabilidad única: interfaz, reglas de negocio, validación y persistencia están separadas.
- Inversión de dependencias: `ServicioSalud` recibe el repositorio por constructor.
- Nombres claros, funciones pequeñas, validación centralizada y excepciones específicas.

## Ética y límites
Los datos son demostrativos. No se deben ingresar datos reales. Un sistema clínico real requiere seguridad, control de acceso, trazabilidad, respaldo y validación normativa.
