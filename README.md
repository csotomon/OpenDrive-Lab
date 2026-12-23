# OpenDrive Lab

Investigación de trayectorias y navegación en simulación.

¿Mejora la llegada al destino si un predictor visual de trayectorias recibe la próxima maniobra? Compararemos dos variantes en los mismos cruces virtuales, incluso con una misma imagen y destinos distintos.

**Solo simulación.** Se excluyen el BYD, interfaces de vehículos, vías públicas y afirmaciones de seguridad real. Estado inicial de diseño. Sin pesos, datos descargados, servicios contratados ni entrenamiento.

## Inicio en Codex

Abrir esta carpeta como proyecto. Desde su raíz, con Python 3.9 o posterior, ejecutar

```sh
python3 verificar.py
```

Debe indicar 20 escenarios de prueba y 120 episodios previstos. Comprueba el protocolo local sin red. No ejecuta el simulador.

1. Leer [arquitectura y navegación](arquitectura.md).
2. Revisar [fuentes y limitaciones](fuentes.md).
3. Seguir el [backlog y los criterios de aceptación](plan.md) desde F0. Los parámetros de [experimento.json](experimento.json) son propuestas iniciales, sujetas al piloto antes de abrir la prueba.
