# Revisión en vivo

1. **Scraper.** Ejecuta la demo 3 → 5 → 5 del [README](../README.md#demo-y-ejecución-completa). La URL permite saltar detalles guardados. El UPC identifica el registro en SQLite. Usa `python -m pytest -q tests/part1` para mostrar el backoff y la recuperación tras una interrupción simulada.
2. **Agente.** Ejecuta `python -m pytest -v tests/part2`. El contador se reinicia antes de elegir un emisor. Tanto la selección como el envío directo comprueban el bloqueo y el cupo. La campaña deduplica por destino normalizado.
3. **Enriquecimiento.** Abre el [diagrama](part3/enrichment.md). El LLM clasifica evidencia. El código comprueba la fuente, la cita y la relación con el RUC. Explica qué evidencia permitiría confirmar la línea exacta y cómo se compara con el 5% original.
4. **Nemo.** Abre el [plan semanal](part4/product.md). Justifica las 13 h de contención y qué resultados se pueden verificar el viernes.

Para ensayar un cambio en vivo, modifica `--delay` en la CLI o cambia `LIMITE_DIARIO` a 10 y adapta el test de frontera para intentar 11 envíos.

Se utilizó asistencia de IA para el scaffolding, la implementación, las pruebas y los borradores de diseño y producto.
