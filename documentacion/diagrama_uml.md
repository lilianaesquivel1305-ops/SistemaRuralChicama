# Diagrama UML de clases

```mermaid
classDiagram
    class Paciente {
      +str codigo
      +str nombre
      +str nacimiento
      +str celular
      +str fecha_registro
    }
    class Atencion {
      +str id
      +str fecha
      +str paciente_codigo
      +DetalleAtencion detalle
    }
    class DetalleAtencion {
      +str diagnostico
      +str tratamiento
      +str observaciones
    }
    class ServicioSalud {
      +registrar_paciente()
      +listar_pacientes()
      +buscar()
      +registrar_atencion()
      +historial()
      +resumen()
    }
    class Repositorio {
      +cargar()
      +guardar()
    }
    class Validador {
      +paciente()
      +atencion()
      +fecha()
    }
    class FabricaAtenciones {
      +crear()
    }
    class Configuracion {
      -_instancia
      +archivo_datos
    }
    ServicioSalud --> Repositorio : dependencia
    ServicioSalud --> Validador : dependencia
    ServicioSalud ..> FabricaAtenciones : crea
    Paciente "1" --> "0..*" Atencion : asociación por código
    Atencion *-- "1" DetalleAtencion : composición
    Repositorio ..> Paciente : persiste
    Repositorio ..> Atencion : persiste
    Configuracion ..> Repositorio : proporciona ruta
```

## Relaciones representadas
1. **Asociación:** un paciente puede tener cero o muchas atenciones.
2. **Composición:** cada atención contiene un detalle que forma parte de ella.
3. **Dependencia:** el servicio utiliza el repositorio, el validador y la fábrica para completar el flujo.
