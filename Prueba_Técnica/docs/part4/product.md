# Parte 4 · Caso de producto con Nemo Contact Center

Disponemos de **15 horas de ingeniería** esta semana. Los dos incidentes de mayor prioridad pueden atenderse en paralelo con Operaciones.

## 1. Priorización

| Pos. | ID | Pendiente | Horas est. | Esta semana | Justificación |
| --- | --- | --- | ---: | --- | --- |
| 1 | **A** | 4 de 20 números bloqueados | 2 h | Sí | Retirar los cuatro emisores, revisar la causa con Operaciones y escalar al proveedor. El plazo de dos días para reemplazos es logístico. Cualquier reactivación sigue lo que autorice el proveedor. |
| 2 | **B** | Claro advirtió por volumen | 4 h | Sí | Pausar la cola, coordinar con Claro un acceso y cupo autorizados, y probar un límite compartido antes de reanudar. Una suspensión de acceso afectaría toda la extracción. |
| 3 | **D** | 30% de rebote en mailing | 3 h | Sí | Pausar el siguiente lote, revisar los códigos de rebote, suprimir fallos permanentes y verificar la autenticación del dominio. |
| 4 | **E** | hCaptcha de OSIPTEL interrumpe la extracción | 4 h | Sí | Pausar la cola y alertar cuando aparezca el desafío. Probar que la cola quede guardada y consultar la vía de acceso autorizada. |
| 5 | **F** | Agente de respuesta a quienes contestan | 8–12 h | Después | Verificar primero la recepción y deduplicación de respuestas, la ventana de atención y la derivación a una persona. |
| 6 | **C** | Dashboard de respuestas | Por estimar | Después | Validar que los eventos de respuesta se registren y acordar si se medirá por mensaje o por conversación. |

**Total comprometido:** 13 h, con 2 h de reserva. El viernes se reportan los emisores habilitados, el volumen frente al cupo confirmado de Claro, el desglose de rebotes y una prueba de pausa y alerta para OSIPTEL. El dashboard y el agente de respuesta quedan para la siguiente planificación.

## 2. Mensaje al gerente de Nemo

> Hola, esta semana vamos a estabilizar Claro y WhatsApp.<br>
> Hoy pausamos las consultas a Claro y confirmamos el cupo antes de reanudar.<br>
> Retiramos los cuatro números bloqueados y revisamos la causa con Operaciones y el proveedor.<br>
> Pausamos el siguiente mailing para depurar rebotes y dejamos alerta y pausa para OSIPTEL.<br>
> El dashboard y las respuestas automáticas quedan para la siguiente planificación. Primero necesitamos estabilizar el canal y verificar que se capturen bien las respuestas.<br>
> El viernes te comparto qué quedó operativo y qué sigue pendiente.

## 3. Idea de nuevo producto

Para **IDAT**, propondría un piloto de admisiones en una sede. Validaría si la demora en responder consultas reduce las citas con asesores. En conversaciones iniciadas por el prospecto o con permiso de contacto registrado, el agente recoge carrera y horario de interés, consulta el catálogo oficial y agenda una cita con un asesor. Reutiliza recepción de mensajes, deduplicación, control de cupo, extracción de catálogo y respuestas estructuradas. Precio tentativo de **S/6,000 de setup y S/2,800 al mes**, hasta 1,500 conversaciones, sujeto a validar integración y consumo. Mediría tiempo hasta la primera respuesta y porcentaje de consultas que llegan a cita.
