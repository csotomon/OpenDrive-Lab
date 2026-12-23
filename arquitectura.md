# Diseño propuesto

## Dos circuitos

- Fuera del simulador, validar licencias y sincronía → agrupar por viaje y zona → generar ventanas y etiquetas futuras → entrenar en PyTorch → seleccionar por validación → congelar pesos y configuración. Los datos públicos sin intención de ruta verificable sirven para representación visual o trayectoria sin destino. Usar demostraciones virtuales para los pares con ruta.
- En MetaDrive, observar cámara frontal y velocidad → codificar imagen y condición → predecir diez posiciones a intervalos de 0,2 s en metros, origen en el agente, x hacia delante e y a la izquierda → seguidor fijo del simulador → nueva observación. Registrar estados y eventos por paso. La posición futura real solo sirve como etiqueta. No entregar al predictor el camino futuro del experto.

Openpilot aporta una referencia de inferencia para estudiar entradas, memoria temporal y salidas. Cualquier reproducción de inferencia se hará aparte, con revisión y pesos compatibles fijados. El predictor del laboratorio tendrá datos, pérdidas, pesos y evaluación propios. Ejecutar un modelo publicado no reconstruye su entrenamiento.

## Navegación independiente

Contrato conceptual determinista, sin llamadas externas.

```text
RouteProvider.plan(map_id, revision, origin_lane, destination_lane, seed)
  -> Route(provider_version, map_id, revision, lanes[], polyline_xy_m[],
           maneuvers[(distance_from_start_m, kind, exit_lane)])
  | InvalidEndpoint | NoRoute | MapMismatch
```

El adaptador nativo consulta el grafo dirigido de MetaDrive al iniciar el episodio. Valida extremos, continuidad y sentido. Un localizador proyecta la posición actual sobre el tramo activo y calcula distancia restante hasta la próxima maniobra (seguir, izquierda, derecha o llegada). Solo la variante condicionada recibe tipo y distancia. La base usa ceros con máscara. El evaluador conoce la misma ruta para ambas. El seguidor usa únicamente la predicción.

Caso de contrato propuesto sobre una bifurcación sintética A→B→C/D, con B a 30 m. Desde A hacia C debe indicar izquierda a 30 m y hacia D derecha a 30 m. A 10 m de avance deben quedar 20 m. Destino aislado devuelve NoRoute. Revisión diferente devuelve MapMismatch. Antes de iniciar, registrar fallos de configuración y corregir el banco completo. Durante la prueba, un desvío queda registrado sin recalcular el destino ni descartar el episodio.

## Adaptadores futuros

Si el mundo reproduce el mismo extracto de [OSM](https://www.openstreetmap.org/copyright), comparar [Valhalla](https://valhalla.github.io/valhalla/api/turn-by-turn/overview/) y [OSRM](https://project-osrm.org/docs/v5.24.0/api/) locales por cobertura de maniobras y continuidad. Fijar extracto, perfil, proyección y versión. Convertir geometría a metros locales y verificar cada enlace contra el grafo virtual. Rechazar discrepancias. Revisar ODbL y atribución. Los mapas procedurales permanecen en el proveedor nativo.

Para experimentos, priorizar MetaDrive y después [Valhalla local con OSM](https://valhalla.github.io/valhalla/api/route/api-reference/) en mundos equivalentes.

### Integraciones conceptuales aisladas

[Routes API](https://developers.google.com/maps/documentation/routes/understand-route-response) puede devolver polilínea y maniobras. [Navigation Connect](https://developers.google.com/maps/documentation/navigation/connect/overview) permite reportar la ruta restante desde Waze y Google Maps para Android. Google Maps para iOS carece de ese reporte. Cualquier integración separada dependería de disponibilidad, permiso, consentimiento, coste y licencia.

Los [términos de Google Maps Platform](https://cloud.google.com/maps-platform/terms) prohíben usar su contenido para entrenar, probar, validar o ajustar modelos de IA. El proyecto excluye contenido de Google y Waze de todas esas etapas, incluidos etiquetas, escenarios y métricas. Sin conexión a esos servicios, credenciales ni envío de datos privados.
