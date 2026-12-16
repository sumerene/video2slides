<p align="center">
  <img src="docs/images/video2slides.svg" width="252" alt="Video2Slides">
</p>

<p align="center">
  <a href="README.md">简体中文</a> · <a href="README.en.md">English</a> · <a href="README.ja.md">日本語</a> · <strong>Español</strong>
</p>

<p align="center">
  <img src="docs/images/meeting.jpg" width="49%" alt="Grabación original con el ponente junto a la diapositiva">
  <img src="docs/images/handout.png" width="49%" alt="La misma diapositiva en el PDF, sin el ponente ni el marco">
</p>

**Video2Slides** es una habilidad (skill) para agentes de IA que extrae las diapositivas de clases y conferencias grabadas. Genera un PDF y guarda cada diapositiva como imagen a su resolución original.

**Prueba**　De una [grabación de 25 minutos](https://www.youtube.com/watch?v=_pLaV6SXmEs) obtuvimos **33 páginas** en **76 segundos**, incluida la revisión visual y sin contar la descarga ni la mejora de imagen. El coste estimado con la tarifa de DeepSeek en horario de baja demanda fue de **0,05 CNY**.

## Instalación y uso

**[Descargar la skill (ZIP)](https://github.com/sumerene/video2slides/archive/refs/heads/master.zip)** · [Enlace alternativo (de terceros)](https://gh-proxy.com/https://github.com/sumerene/video2slides/archive/refs/heads/master.zip)

Guarda el ZIP y el vídeo en la misma carpeta. Ábrela en tu agente de IA y envíale este mensaje.

```text
Usa video2slides para extraer las diapositivas del vídeo.
Si la skill aún no está instalada, instálala desde el ZIP.
Recorta la imagen para dejar fuera al ponente.
Si el contenido aparece por etapas, conserva solo la diapositiva completa.
Revisa las imágenes para detectar recortes incorrectos y diapositivas que falten.
Quita la presentación del evento y dime dónde guardaste el PDF y las imágenes.
```

**Doubao Work y WorkBuddy.** Primero importa el ZIP desde la sección de habilidades (Skills). Después abre la carpeta del vídeo y envía el mismo mensaje.

**Requisitos.** El agente debe poder leer y escribir archivos locales, ejecutar scripts y ver imágenes. Si falta Python u otra herramienta, puedes pedirle que la instale.

**Resultados.** Procesamos la misma grabación en 1080p por separado con Codex y con CodeBuddy CLI (DeepSeek). Ambos generaron las mismas 33 páginas en el mismo orden.

## ¿Qué diapositivas se conservan?

**Si el contenido aparece por etapas, se conserva la versión completa.** El ponente mostró este diagrama de cinco pasos en seis fases. Video2Slides guarda las cinco primeras imágenes por separado e incluye solo la última en el PDF. Para ver toda la secuencia, pide al agente que conserve todas las fases de la animación.

| Versión anterior · Solo hasta el paso 3 | Versión actual · Los 5 pasos |
| :---: | :---: |
| ![Diagrama con los tres primeros pasos](docs/images/build.jpg) | ![Diagrama completo con los cinco pasos](docs/images/complete.jpg) |

**Si cambia el título, se conservan ambas diapositivas aunque el gráfico sea idéntico.** Apenas las separan diez segundos. La primera destaca las diferencias entre los pasos y la segunda explica cuáles requieren conocimientos especializados.

| [21:11](https://www.youtube.com/watch?v=_pLaV6SXmEs&t=1271s) · Título original | [21:21](https://www.youtube.com/watch?v=_pLaV6SXmEs&t=1281s) · Nuevo título |
| :---: | :---: |
| ![El primer título destaca las diferencias entre los pasos](docs/images/title-a.jpg) | ![El segundo título indica qué pasos requieren conocimientos especializados](docs/images/title-b.jpg) |

## ¿Cómo ahorra tiempo y dinero?

**Recorte automático.** El script localiza los bordes de las diapositivas en 11 momentos del vídeo y marca el recorte en rojo en la vista previa. Normalmente no hace falta confirmarlo.

**Compara miniaturas y guarda las imágenes a resolución original.** Cada medio segundo, el script compara los títulos y el texto para distinguir una animación de un cambio de diapositiva. Guarda la imagen cuando se estabiliza.

**Texto pequeño más legible.** Si el recorte mide menos de 1920 píxeles de ancho, el script duplica las dimensiones de la imagen y mejora la nitidez solo en el PDF. Los PNG originales se conservan. Para desactivar la mejora, pide a la IA que use las imágenes originales en el PDF.

**Revisión visual selectiva.** La IA revisa una vista general y solo abre las imágenes que plantean dudas. En esta prueba vio cuatro imágenes en total. Tras quitar páginas, vuelve a generar el PDF con las imágenes guardadas.

Funciona mejor con diapositivas de posición fija, fondo claro y texto legible. Si la cámara se mueve, las diapositivas pasan muy rápido o solo cambia un dígito, conviene comprobar que no falten páginas en el PDF.
