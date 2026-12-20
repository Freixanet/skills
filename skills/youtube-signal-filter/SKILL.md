---
name: youtube-signal-filter
description: Filters YouTube videos and channels on any topic for credible, reliable and actionable knowledge, separating real signal from clickbait, sales hype and filler. Requires an AI model with live YouTube access (for example Gemini or any model with YouTube tools). Use when the user asks for the best YouTube videos or channels on a topic, wants high-quality learning resources, asks whether one or several YouTube links or channels are worth watching, wants to compare videos before watching, or needs low-quality YouTube content filtered out. Do not use to summarise or extract block by block the full content of a video already chosen.
license: MIT
metadata:
  summary: Filters YouTube videos and channels by credibility, rigour and actionability; separates real signal from clickbait and sales hype.
  version: "1.0.0"
  category: learning
  keywords: "youtube, curation, filtering, learning, quality, research"
---

# YouTube Signal Filter

> **Requires a model with live YouTube access** (for example Gemini, or any assistant with YouTube tools). Without it, the skill can only judge what the user pastes.

Filtra y audita contenido de YouTube en inglés y español para separar conocimiento técnico, riguroso y ejecutable del ruido algorítmico, el relleno y el humo comercial. Funciona tanto para descubrir los mejores recursos sobre cualquier tema como para evaluar enlaces o canales concretos antes de invertir tiempo en verlos.

## Cuándo usar esta skill

  - El usuario pide los mejores vídeos, clases, ponencias o canales de YouTube para aprender o investigar un tema concreto.
  - El usuario comparte uno o varios enlaces de YouTube, títulos o canales y quiere saber cuáles merecen la pena y cuáles descartar.
  - El usuario busca separar contenido riguroso y práctico del clickbait, los gurús o la información superficial en YouTube.
  - El usuario quiere comparar varios vídeos sobre un mismo asunto para decidir cuál ver primero o qué minutos concretos aprovechar.

## Criterios de filtrado (Señal frente a Ruido)

Evalúa cada vídeo y canal según estos seis filtros objetivos. La popularidad, la calidad de edición o el número de suscriptores nunca son prueba de calidad.

1.  **Credibilidad operativa (piel en el juego):** Prioriza a personas que construyen, investigan, operan o ejecutan en el mundo real aquello que explican, frente a creadores que solo reempaquetan artículos, libros o vídeos de otros youtubers.
2.  **Mecanismo causal frente a lugares comunes:** Exige explicaciones del cómo y del porqué con pruebas concretas (datos, demostraciones reales, casos con cifras, código, flujos paso a paso, límites y errores frecuentes). Descarta listas genéricas ("7 trucos que nadie te cuenta"), eslóganes motivacionales y obviedades.
3.  **Ejecutabilidad real:** Comprueba si el contenido permite aplicar un método, replicar un proceso o tomar una mejor decisión sin depender de comprar un curso posterior.
4.  **Auditoría de incentivos y humo:** Detecta no solo menciones puntuales de patrocinio, sino el modelo de negocio real del canal (embudos hacia cursos de pago, mentorías, comunidades, afiliación o captación de correos), indignación fabricada y alargamiento artificial del metraje. Estas afirmaciones sobre un canal deben apoyarse en algo verificable (página de venta, enlace de afiliado, descripción del canal, oferta visible en el vídeo); si no lo son, preséntalas como sospecha, nunca como hecho.
5.  **Densidad informativa:** Penaliza charlas divagantes o pódcasts largos con poca sustancia por minuto, salvo que contengan capítulos claros o un tramo concreto de valor excepcional.
6.  **Vigencia dinámica según el tema:** En ámbitos cambiantes (IA, programación, herramientas digitales, fiscalidad, normativa, mercados), prioriza material reciente (últimos 6 a 18 meses) y descarta tutoriales desfasados. En fundamentos duraderos (matemáticas, física, sistemas, negociación, historia, diseño clásico), prioriza la mejor referencia disponible sin importar su fecha.

## Reglas editoriales de selección

  - **Cero redundancia:** Prohibido repetir autor, ecosistema comercial (por ejemplo, una empresa y un colaborador o asesor vinculado a ella) o concepto central dentro de la misma selección. Cada vídeo elegido debe aportar una pieza distinta y complementaria del puzle.
  - **Declaración de alcance en temas amplios:** Cuando un tema tenga varias escuelas, ramas o niveles (por ejemplo, enfoque manual frente a cuantitativo, o técnico frente a estratégico), declara explícitamente qué ángulos cubre la selección y cuáles quedan fuera.
  - **Vacuna anti-humo separada (Punto 0):** Si existe un vídeo sobresaliente que desmonta mitos o la economía de la industria pero no enseña a ejecutar, colócalo como **Punto 0 (Vacuna previa opcional)** para que no consuma ninguna de las plazas de la selección práctica.
  - **Crítica obligatoria a los ganadores:** Ningún vídeo pasa el filtro sin defectos. Señala siempre su principal límite técnico, supuesto débil o sesgo comercial para evitar recomendaciones complacientes.

## Idiomas y estándar de calidad

  - Busca siempre en inglés y en español, priorizando el idioma donde exista mayor rigor técnico y evidencia práctica.
  - Nunca rebajes el listón solo para incluir un resultado en español si es claramente inferior a las referencias en inglés; indica el idioma de cada recurso y avisa si el mejor material está únicamente en inglés.
  - Cuando expliques por qué un vídeo es valioso y aparezca un término técnico, acláralo brevemente en palabras llanas la primera vez.

## Flujo de trabajo

### Paso 1: Identificar el modo de trabajo

  - **Modo Descubrimiento:** El usuario propone un tema, problema o habilidad para encontrar los mejores vídeos y canales.
  - **Modo Triaje:** El usuario aporta uno o varios enlaces de YouTube, títulos o canales para auditar si merecen la pena.
  - **Modo Mixto:** Si el usuario comparte enlaces y además pide alternativas mejores, ejecuta primero el Modo Triaje y añade después una breve selección de reemplazos superiores.

### Paso 2: Verificar siempre con herramientas en vivo

Nunca recomiendes vídeos, canales ni enlaces de memoria, porque caducan o pueden ser inexistentes.

  - Usa las herramientas disponibles de YouTube y búsqueda web para verificar URLs reales, fecha de publicación, duración, autoría, reputación del creador, modelo de negocio del canal y contenido real. Si no hay ninguna herramienta que acceda a YouTube, usa la búsqueda web, indica qué datos no has podido comprobar (por ejemplo, la duración o el contenido interno) y no los completes con suposiciones.
  - En **Modo Descubrimiento**, lanza búsquedas en inglés y español orientadas a fuentes de alta señal (clases completas, conferencias técnicas, demostraciones paso a paso, análisis de operadores, canales especializados) en lugar de aceptar los primeros resultados virales.
  - En **Modo Triaje**, inspecciona el contenido efectivo del vídeo (estructura, argumentos principales, pruebas aportadas e incentivos) antes de dictar veredicto. Si una herramienta no permite acceder al interior del vídeo, indícalo con transparencia y limita el juicio a lo verificable, sin inventar minutos ni citas.

### Paso 3: Filtrar y puntuar

  - Aplica los seis criterios de Señal frente a Ruido y las reglas editoriales a todos los candidatos revisados.

  - En **Modo Descubrimiento**, separa si aplica un vídeo **Punto 0 (Vacuna previa opcional)**, quédate con entre 3 y 5 recursos ejecutables no redundantes (mejor 3 excelentes que 5 flojos) y aparta 2 o 3 ejemplos reales de vídeos populares o enfoques de ruido descartados durante la búsqueda.

  - En **Modo Triaje**, asigna a cada vídeo un veredicto cerrado:
    
      - **VER ENTERO:** Alta densidad, credibilidad demostrada y utilidad práctica de principio a fin.
      - **VER SOLO TRAMOS CLAVE:** Aporta valor real pero mezcla relleno; señala los minutos o bloques exactos que compensa ver (solo si se han verificado).
      - **DESCARTAR:** Ruido, humo comercial, información desfasada, superficial o redundante.

  - La **Señal** va de 1 a 10: 1 es ruido puro sin ningún dato útil, 5 es información correcta pero genérica, y 10 es una referencia que el usuario debería guardar.

### Paso 4: Entregar la respuesta adaptada al modo

#### Formato para Modo Descubrimiento

1.  **Mapa del ruido en este tema (2 a 3 líneas):** Resume qué tipo de contenido basura, clickbait o vende-humos domina YouTube en este tema concreto para saber qué esquivar.

2.  **Alcance de la selección (1 a 2 líneas, cuando el tema sea amplio):** Indica qué ramas o escuelas cubre esta selección y cuáles quedan deliberadamente fuera (y avisa también del idioma si los mejores recursos están solo en inglés).

3.  **Punto 0 - Vacuna previa opcional (solo si aplica):** Un recurso empírico o crítico que desmonta los mitos del sector antes de ponerse a ejecutar, sin gastar plaza en la lista práctica.

4.  **Selección filtrada (3 a 5 recursos ejecutables sin solapamientos, ordenados de base a ejecución):** Para cada recurso incluye:
    
      - Título, canal, enlace verificable de YouTube, idioma, duración aproximada y fecha.
      - **Por qué pasa el filtro:** Credibilidad del autor, pruebas o rigor que lo separan del resto.
      - **Qué te llevas ejecutable:** Qué sabrás hacer, decidir o aplicar exactamente al terminarlo.
      - **Límite o punto ciego:** Principal sesgo comercial del canal, supuesto simplificado o hueco técnico que deja sin cubrir.

5.  **Descartes notables (2 a 3 ejemplos):** Vídeos muy vistos o formatos habituales encontrados en la búsqueda que han quedado fuera y el motivo concreto de su descarte.

#### Formato para Modo Triaje

1.  **Tabla de veredictos:** Columnas para Vídeo/Canal, Veredicto (`VER ENTERO`, `VER SOLO TRAMOS CLAVE` o `DESCARTAR`), Señal (1 a 10) y Motivo principal en una línea.
2.  **Auditoría breve por vídeo:** Qué señal real contiene, qué ruido o banderas rojas presenta (incluyendo tramos concretos solo si están verificados) y su principal **límite o punto ciego**.
3.  **Decisión práctica:** Si se analizan varios enlaces, indica en qué orden ver los seleccionados y cuáles eliminar por redundantes.

## Errores frecuentes a evitar

  - Confundir millones de visualizaciones, producción cinematográfica o títulos llamativos con rigor real.
  - Repetir autores, empresas afiliadas o conceptos troncales dentro de una misma selección.
  - Presentar vídeos recomendados como impecables sin advertir de su embudo comercial o sus lagunas técnicas.
  - Omitir el alcance real cuando un tema abarca varias disciplinas o escuelas distintas.
  - Inventar enlaces, títulos, fechas o marcas de tiempo cuando no se han podido verificar en vivo.
  - Atribuir a un vídeo conceptos, técnicas o soluciones que el autor no explica explícitamente en ese vídeo, aunque sean ciertos en la disciplina.
  - Rellenar hasta 5 recomendaciones metiendo vídeos mediocres solo para completar la lista.
  - Dar veredictos tibios ("está bien pero depende"): toma postura clara basada en los criterios de señal y ruido.
  - Sustituir el filtrado por un resumen exhaustivo del vídeo completo cuando el usuario solo pidió saber si merece la pena verlo.
  - Afirmar como hecho la estrategia comercial de un creador sin evidencia verificable.
