# Revisión documental inicial

| Fuente | Utilidad y decisión |
| --- | --- |
| [openpilot](https://github.com/commaai/openpilot) | Estudiar preprocesamiento e inferencia en modeld. Fijar revisión y formatos antes de intentar comparaciones. |
| [Model card 1.0](https://blog.comma.ai/1.0release-model-card/) | Distingue preentrenamiento, modelo del mundo y ajuste de política. Estudiar RL y destilación como extensiones. El alcance inicial es imitación supervisada. |
| [comma2k19](https://github.com/commaai/comma2k19) | Primera muestra candidata. 2019 segmentos de un minuto en un corredor de unos 20 km. Alinear vídeo y poses, transformar al marco local y comprobar huecos. Cobertura limitada para giros. Si no hay zonas independientes, limitar su uso al piloto. |
| [comma10k](https://github.com/commaai/comma10k) | Diez mil imágenes PNG con etiquetas semánticas. Posible tarea auxiliar de segmentación. Faltan secuencias objetivo para este protocolo. |
| [commaVQ](https://github.com/commaai/commavq) | Cien mil minutos comprimidos mediante VQ-VAE. Posponer hasta investigar representaciones temporales. Requiere tratar tokens y obtener supervisión aparte. |
| [openpilot-pipeline](https://github.com/mbalesni/openpilot-pipeline) | Proyecto comunitario en desarrollo. Examinar generación de etiquetas y pérdidas. Antes de reutilizar código comprobar última revisión, licencia, compatibilidad de formatos y reproducción de una muestra. |
| [MetaDrive](https://github.com/metadriverse/metadrive) · [instalación](https://metadrive-simulator.readthedocs.io/en/latest/install.html) | Entorno para generar bifurcaciones y evaluar lazo cerrado. Verificar renderizado, determinismo y navegación en la versión elegida. |

La revisión de páginas públicas no valida descargas. Antes de incorporar un recurso registrar URL, versión, SHA-256, licencia específica de código, datos y pesos por separado, atribuciones, permisos de transformación y redistribución. Dejar fuera todo recurso con permisos sin resolver.
