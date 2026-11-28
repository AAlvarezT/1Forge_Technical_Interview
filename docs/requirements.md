# Requisitos y evidencias

| Parte | Cobertura | Evidencia |
| --- | --- | --- |
| 1 · Scraper | Extracción de campos, SQLite con UPC como clave, deduplicación por URL, reanudación, throttling, backoff y logs. | [README](../README.md) · [Pruebas](../tests/part1) |
| 1 · Bonus | Consulta de las cinco categorías con mayor stock. | [SQL](../README.md#bonus-sql--categorías-con-más-stock) |
| 2 · Debugging | Lista de bugs, cupo diario, cambio de día, exclusión de bloqueados y deduplicación. | [Registro de bugs](part2/bugs.md) · [Pruebas](../tests/part2) |
| 3 · Diseño | Diagrama, harness, validación, diagnóstico, costos, métricas y cumplimiento. | [Diseño](part3/enrichment.md) |
| 4 · Producto | Priorización dentro de 15 h, mensaje al cliente e idea comercial. | [Caso Nemo](part4/product.md) |

El sitio real se comprobó con la demo 3 → 5 → 5 y una extracción completa de 1,000 UPC únicos. El agente se verifica con MockAPI. La ventana horaria y Selenium son bonus fuera del alcance. Consulta el [guion](review.md) para la revisión en vivo.
