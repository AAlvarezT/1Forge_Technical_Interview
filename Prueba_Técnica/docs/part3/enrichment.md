# Parte 3 · Diseño del agente de enriquecimiento

El agente devuelve un canal corporativo respaldado por evidencia, por RUC. Cuando existe una referencia completa y autorizada de OSIPTEL o del titular, también puede confirmar si el contacto corresponde a esa línea.

## 1. Arquitectura

```mermaid
flowchart TD
    A["RUC y razón social"] --> B["Identificar dominio y buscar en fuentes autorizadas"]
    B --> C["Extraer teléfonos corporativos con URL, cita y fecha"]
    C --> D["LLM clasifica la relación entre el candidato y la empresa"]
    D --> E{"Validar evidencia"}
    E -->|Alta| F["Canal corporativo confirmado"]
    E -->|Ambigua| G{"Revisión humana"}
    E -->|Insuficiente| H["Descartado con motivo"]
    G -->|Confirmado| F
    G -->|Sin confirmación| H
    F --> I["Verificar línea si hay referencia completa autorizada"]
```

## 2. Harness del agente

| Componente | Decisión |
| --- | --- |
| Herramientas | El orquestador resuelve el dominio con un directorio empresarial autorizado o con Brave Search API. Lee hasta tres páginas permitidas del dominio corporativo y directorios autorizados. |
| Contexto | El LLM recibe la razón social, el dominio verificado y fragmentos con IDs y URLs. El orquestador extrae teléfonos literales y les asigna IDs. Los fragmentos web se tratan como datos. |
| Salida | JSON con `candidate_id`, `evidence_ids` y `relation` (`corporativo`, `ambiguo` o `insuficiente`). Pydantic verifica el esquema. El código valida que la cita y el número existan en la fuente y que el dominio corresponda al RUC. |
| Límites y fallos | Hasta dos consultas de búsqueda, tres páginas, una llamada al LLM y 30 s por RUC. Una salida inválida o falta de evidencia se registra con el motivo. Los errores técnicos quedan en una cola de reintento diferido. |

## 3. Validación y confianza

- **Alta.** El número figura como contacto comercial en el dominio oficial vinculado al RUC, o la empresa lo confirma por una vía autorizada. Se guarda con la URL, la fecha y la regla aplicada.
- **Media.** Un directorio autorizado identifica a la empresa, pero la atribución del número tiene dudas o discrepancias. Pasa a revisión humana.
- **Baja.** Contacto personal, homónimo, fuente caducada o número sin cita comprobable. Se descarta.

Para **confirmar la línea exacta**, el validador exige una referencia completa autorizada. Si solo se conocen cinco dígitos, registra la línea como no verificable y conserva el canal corporativo respaldado como resultado separado.

## 4. Diagnóstico del 5%

El caso registra 25 hallazgos en 500 empresas. Antes del piloto, se confirma con qué referencia se validaron esos 25 hallazgos.

| Hipótesis | Cómo comprobarla |
| --- | --- |
| Parte de las empresas carece de contacto corporativo publicado. | Auditar una muestra estratificada de descartes y medir cuántos tienen un canal verificable en las fuentes autorizadas. |
| La búsqueda pierde el dominio correcto por homónimos. | Etiquetar dominios de referencia y medir su recuperación entre los primeros cinco resultados con y sin resolución previa de identidad. |
| El LLM pierde candidatos con respaldo o sobrevalora evidencia débil. | Entregar los mismos extractos a ambas versiones y contrastar los resultados con una revisión humana a ciegas. |

## 5. Costos

De los **US$1,000** aprobados, se estiman US$700 de desarrollo (20 h × US$35), US$50 de evaluación, US$50 de contingencia y **US$200 de procesamiento**.

| Rubro | Supuesto por RUC | Costo |
| --- | --- | ---: |
| Búsqueda | Dos consultas a US$0.005 | US$0.010 |
| LLM | 2,000 tokens de entrada a US$1/M y 400 de salida a US$5/M | US$0.004 |
| Revisión operativa | 2% de los casos a US$1 por revisión | US$0.020 |
| Infraestructura y margen variable | US$0.006 + US$0.010 | US$0.016 |
| **Total** | **US$200 / US$0.05 = 4,000 RUC** | **US$0.050** |

El alcance incluye los 500 RUC del piloto. Si la revisión sube al 5%, el costo llega a US$0.08 por RUC y el alcance baja a 2,500. Se asume infraestructura existente y se recalibra al cerrar el piloto. [Brave Search API](https://brave.com/es/search/api/) · [OpenAI GPT-6.1 Terra](https://developers.openai.com/api/docs/models/gpt-6.1-terra)

## 6. Métricas

Comparar ambos enfoques sobre los mismos 500 RUC y con la misma regla de adjudicación. Medir **líneas exactas verificadas / 500** frente al 5% original, **canales corporativos confirmados / 500** y **precisión de aceptación automática** (confirmados / aceptados). Usar candidatos encontrados, revisiones, latencia p95 y costo por contacto confirmado para diagnosticar el embudo.

**Cumplimiento en Perú.** Verificar finalidad, base legal, minimización, retención y derechos al tratar datos personales bajo la Ley 29733 y su reglamento.<br>
Para llamadas comerciales a consumidores, verificar el consentimiento previo aplicable. Guardar la evidencia del contacto y del permiso de uso como registros separados. [ANPD](https://www.gob.pe/institucion/anpd/campa%C3%B1as/128319-nuevo-reglamento-de-proteccion-de-datos-personales) · [Indecopi](https://www.gob.pe/institucion/indecopi/noticias/1173297-comunicado)
