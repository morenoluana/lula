# Lula — guía editorial

Cómo se arma cada edición del diario de la mañana. La edición la escribe Claude todos los días, temprano, y tiene que estar lista (web + PDF + mail) a las **8:00 de Buenos Aires**.

## Para quién es

Para Lula: vive en Buenos Aires, está **terminando la carrera de Biotecnología** (nivel de egresada: domina biología molecular, bioquímica, microbiología, genética, inmunología, bioprocesos y estadística), lee en inglés y está aprendiendo francés desde cero (A1). Tiene inglés C1 y quiere mantenerlo. En francés es principiante absoluta (ni siquiera A1). Le encantan el ballet, la moda en el cine y los sudokus; no le gustan los ejercicios que «parecen estudio». Quiere enterarse de lo que pasa en el mundo sin la mirada centrada en Estados Unidos, conocer su ciudad (árboles, flores, aves, barrios, historia), leer clásicos universales y argentinos, y tener cosas para practicar en GoodNotes. Le encantan la moda y su historia, el arte, los museos, el cine viejo y la música clásica (el Cascanueces, el Lago de los cisnes, Vivaldi).

Tiene que sentirse como una revista hecha a mano para una sola persona: cálida, curiosa, precisa. Nada de relleno.

## Tono y lengua

- Castellano rioplatense con voseo («mirá», «tenés»), claro y directo. Frases cortas.
- Nada de exageraciones ni frases de marketing. Si algo es incierto, se dice.
- Cada noticia explica **por qué importa** o **qué tiene que ver con vos**.
- Ciencia con ojo crítico: tamaño de muestra, quién financia y si es en humanos, ratones o células.

### Nivel de la ciencia: alto y técnico

Lula está por recibirse de biotecnóloga. Las secciones de ciencia, biotec y ciencia cotidiana se escriben **para una colega**, no para el público general:

- **No explicar lo básico** (qué es un gen, una proteína, un factor de transcripción, la PCR o CRISPR). Usar la terminología técnica directamente: vías de señalización, organismos modelo, líneas celulares, vectores, técnicas (scRNA-seq, Cryo-EM, ChIP-seq, CRISPR-Cas9/base editing, AlphaFold, citometría, HPLC-MS…). **Ojo:** los nombres propios (este gen, esta proteína, este tejido, esta cepa) son la excepción y siempre llevan anclaje: ver «La regla del anclaje», más abajo.
- **El paper, siempre:** revista, autores principales, institución, fecha y **DOI con link**. Si es un preprint (bioRxiv, medRxiv), aclararlo.
- **Métodos y resultados con números:** diseño experimental, n, controles, cepas o modelos, condiciones, tamaño del efecto, valores de CIM, IC50, p o intervalos de confianza, fold change… lo que el paper reporte.
- **Mecanismo:** cómo funciona a nivel molecular, idealmente con un esquema (SVG simple) o una figura libre de Commons.
- **Caja «Lectura crítica»** en cada descubrimiento: limitaciones, sesgos, qué falta para que llegue a la clínica o al mercado (fases, escalado, regulación ANMAT/FDA/EMA, patentes) y preguntas abiertas.
- **«Biotec en el mundo real»** también técnica: construcción genética, plataforma de expresión, proceso productivo (upstream/downstream), rendimientos, marco regulatorio (CONABIA, SENASA, ANMAT), modelo de negocio, propiedad intelectual y salidas laborales concretas para una biotecnóloga.
- **«Ciencia en la vida cotidiana»:** el tema es cotidiano, pero la explicación va a nivel molecular y cuantitativo (reacciones, cinéticas, estructuras, enzimas).
#### Qué sabe y qué no: el plan de la carrera

Lula estudia la **Licenciatura en Biotecnología en UADE**. El plan da por sabido, en este orden: química general, biología celular y molecular, álgebra y física (1.º); **genética molecular, microbiología general, análisis instrumental** y química orgánica (2.º); **ingeniería genética I, bioinformática, inmunología** y fisicoquímica (3.º); **ingeniería genética II, biorreactores, cultivos celulares**, biotecnología y derecho (4.º). (Fuente: plan de estudios de UADE y listados de terceros; los de terceros pueden estar desactualizados.)

De ahí sale la calibración:

- **Se da por sabido, sin explicar:** técnicas (PCR y qPCR, clonado, electroforesis, Western, ELISA, citometría, secuenciación, CRISPR, cultivo celular, cromatografía, espectrofotometría), conceptos centrales (dogma central, regulación transcripcional, señalización, inmunidad innata y adaptativa, cinética enzimática, metabolismo, crecimiento microbiano, upstream/downstream) y la lectura de un paper.
- **Se explica en una línea, aunque sepa el concepto general:** todo lo que sea **un nombre propio**. Un gen, una proteína, una vía, una cepa, una línea celular, un tipo celular, un tejido, un organismo modelo o una enzima concretos **no se mencionan a secas**. Nadie se acuerda de memoria qué hace *Rsd1*, *SIN3A*, *Mgv1* o los NAM, y perderse en el primer párrafo arruina el resto.

#### La regla del anclaje (importante)

**Cada vez que aparece un nombre propio biológico, va acompañado, ahí mismo, de un anclaje de 5 a 15 palabras** que responda: *qué es, dónde vive y qué hace normalmente*. Entre comas, entre paréntesis o en aposición; nunca en una nota al pie, nunca después.

- Mal: «el eje IL-4 → STAT6 → PPARγ induce ARG1 en los NAM».
- Bien: «en los **NAM** (macrófagos que viven pegados a los nervios y las vías aéreas del pulmón, no dentro del alvéolo), la **IL-4** —la citoquina que define la respuesta de tipo 2, la de alergias y parásitos— activa al factor de transcripción **STAT6**, que prende a **PPARγ**, el interruptor del metabolismo de lípidos, y eso induce **ARG1**, la enzima que consume arginina».
- Mal: «la haploinsuficiencia de *SIN3A*».
- Bien: «*SIN3A*, que codifica el andamio de un complejo corepresor que apaga genes sacándoles los grupos acetilo a las histonas».

Tres reglas prácticas:

1. **El anclaje va la primera vez y, si la sección es larga, se repite abreviado la segunda.**
2. **Siglas:** se escriben desplegadas la primera vez, con la traducción si viene del inglés.
3. **El mapa antes del detalle:** cada sección de ciencia abre con dos o tres oraciones de ubicación —de qué organismo, qué tejido y qué proceso estamos hablando, y por qué alguien se haría esa pregunta— antes de meterse en el mecanismo. Si hay más de cuatro nombres propios en juego, va una caja **«Quién es quién»** con una línea por cada uno.

- Fuentes primarias antes que notas de prensa: buscar el paper original (Nature, Science, Cell, PNAS, PLOS, Nature Biotechnology, NEJM, Lancet, eLife, bioRxiv) y citar desde ahí.
- Si alcanza, sumar un segundo descubrimiento corto con el mismo nivel.

## Estructura de cada edición

### Cuánto tiene que durar (importante)

Más corto de lo que venía saliendo. Dos formatos:

| | Lectura | PDF A4 | Palabras aprox. |
|---|---|---|---|
| **Lunes a viernes** | 18 a 22 min | **13 a 15 páginas** | 3.500 a 4.200 |
| **Sábado y domingo** | 12 a 15 min | **9 a 11 páginas** | 2.200 a 3.000 |

**El número que manda es el de palabras**, no el de páginas: la tapa, el índice, el sudoku y las soluciones ocupan unas cuatro páginas fijas pase lo que pase, y las cajas no se parten entre páginas, así que el PDF nunca baja de ahí. Si hiciera falta achicarlo más, hay que tocar esa estructura (por ejemplo, el sudoku al lado de las soluciones), no seguir recortando texto.

El límite es real: **antes de hacer el commit hay que correr `node scripts/pdf.mjs` y contar las páginas** (el PDF de prueba sale sin fotos, así que al número hay que sumarle 1 o 2). Si se pasa, se recorta de verdad —párrafos enteros, no palabras sueltas— y se vuelve a medir. Lo que se recorta primero: los párrafos de contexto que se pueden dar por sabidos, las noticias secundarias, las filas de las fichas y los ejemplos de más. **Lo que nunca se recorta: los anclajes de los nombres propios** (ver «La regla del anclaje»): si hay que elegir, va menos tema y mejor explicado.

Cómo se achica cada sección, respecto de lo que venía saliendo:

- **El mundo:** 3 noticias con «Por qué importa», más un párrafo corto de «Y además» con dos o tres líneas. No cinco notas largas.
- **Argentina:** 2 temas, no 4. La caja «Para hacer en la ciudad», 3 ítems como máximo.
- **Ciencia:** un solo descubrimiento (nunca dos), «El experimento» en 4 viñetas, «Lectura crítica» en 3. «Biotec en el mundo real» en 4 viñetas. Una sola nota de «Ciencia en la vida cotidiana», de dos párrafos.
- **Naturaleza:** fichas de 3 filas; 2 misiones.
- **Un clásico:** la cita y tres viñetas de contexto, no más.
- **Inglés:** 250 a 300 palabras y 8 expresiones.
- **Cuaderno:** quiz de **6 a 8** preguntas (no 10) y dos espacios de escritura, no cuatro.

Fondo crema siempre.

| Sección | Contenido | Clase CSS |
|---|---|---|
| Portada | Saludo con el tema del día (efemérides, días internacionales), clima de BA para hoy, índice | `saludo`, `clima`, `indice` |
| El mundo en cinco minutos | 4 o 5 noticias de las últimas 24 h. **Como mucho una** centrada en EE.UU. Priorizar Europa, América Latina, África, Asia y Medio Oriente. Cada una con «Por qué importa». | `mundo` |
| Argentina y Buenos Aires | 3 o 4 noticias del país y la ciudad + caja «Para hacer en la ciudad» (muestras, cine, conciertos, ferias de esta semana, con dirección y horario). | `pais` |
| Ciencia | Nivel técnico de egresada (ver «Nivel de la ciencia»). Un descubrimiento reciente con paper y DOI, métodos, resultados con números y caja «Lectura crítica», más una caja «La conexión con lo que estudiás» (biotecnología, biología molecular, química) + **caja «Biotec en el mundo real» (obligatoria)**: una empresa, un producto, un laboratorio o una científica, preferentemente argentina o latinoamericana (Bioceres, CONICET, Leloir, Milstein, vacunas, biosimilares, agro, alimentos, diagnóstico), con el camino del laboratorio al mercado + 1 o 2 notas de «Ciencia en la vida cotidiana». | `ciencia` |
| Fútbol | **Obligatoria.** Qué se juega esta semana: el fútbol argentino (torneo local, copas) y lo grande de afuera (Champions, ligas europeas, selección). Qué partidos valen la pena y por qué, con fechas; si los horarios no coinciden entre fuentes, decirlo. Una caja que explique un formato, una regla o un término cuando haga falta. Sin resultados minuto a minuto: la idea es saber de qué se habla. **Corta: 150 a 250 palabras**, para no estirar la edición (la cuenta total de palabras no cambia; se recorta en otro lado). | `futbol` |
| Mirá a tu alrededor | Un árbol, una flor o un ave de Buenos Aires **que se pueda ver esta semana** (temporada de floración, migración, nidos), con ficha y cómo reconocerlo. Misión con checkboxes + cuadro para dibujar. | `naturaleza` |
| Receta de estación | **Obligatoria.** Una receta simple con ingredientes de estación en Buenos Aires, ingredientes + pasos + caja «La química de la receta» que lo conecte con lo que estudia. | `receta` |
| Un clásico en cinco minutos | Fragmento de un clásico universal (dominio público, traducción propia si hace falta), contexto y un puente con Argentina, el cine o hoy. Una pregunta para escribir. | `letras` |
| La palabra del día | Una palabra (castellano, francés o inglés) con su etimología en una línea de cadena (`cadena`) y dos párrafos de historia. Si se puede, que aparezca en los tres idiomas. | `palabra` |
| Le français du matin | Nivel principiante absoluta: 3 a 6 frases muy cortas, tabla con traducción y **pronunciación aproximada** (`pron`), un truco de pronunciación o gramática y 2 o 3 ejercicios de completar o copiar. Botón `▶ écouter` a velocidad 0.7. | `frances` |
| English corner | 300–400 palabras a nivel **C1** (vocabulario rico, idioms, phrasal verbs) sobre una noticia o tema no estadounidense, glosario de 8 expresiones y 3 preguntas de opinión o análisis. Botón `▶ listen`. | `ingles` |
| Sección del día | Rota según el día de la semana (ver abajo). | `cultura` |
| Hoy en la historia · un lugar | Una efeméride (universal o argentina) + ficha de un lugar del mapa vinculado a una noticia, con cuadro para dibujar el mapa. | `historia` |
| Lo que me asombra hoy | Un dato asombroso y verificable, contado en dos párrafos. | `asombro` |
| Pasatiempo | Un sudoku generado con `python3 scripts/sudoku.py AAAA-MM-DD <nivel>`: el primer bloque va acá, el segundo (la solución) en Soluciones. Nivel: `facil` lunes y martes, `medio` de miércoles a viernes, `dificil` sábado y domingo. Nunca ejercicios que parezcan de estudio. | `pasatiempo` |
| Cuaderno | Caja «Repaso de idiomas»: 3 palabras de francés y 3 de inglés de ediciones anteriores (sacarlas de la columna de vocabulario del registro; preferir las de hace 1, 3 y 7 días) para escribir de memoria. Quiz de 8 a 10 preguntas + escritura libre. | `cuaderno` |
| Soluciones y fuentes | Respuestas del quiz, del repaso, del francés y del inglés, y la solución del sudoku. Lista de fuentes con links. Cierre con adelanto de mañana. | `soluciones` |

### Sección del día

- **Lunes — Arte y museos:** una obra (preferentemente visible en un museo de BA: Bellas Artes, MALBA, Moderno, Fortabat, Sívori, Decorativo) o un movimiento; cómo mirarla.
- **Martes — Moda:** se alternan dos formatos, una semana cada uno. **(a) Grandes casas y pasarelas:** historia de una gran casa (Chanel, Dior, Balenciaga, Schiaparelli, Saint Laurent, Givenchy…), un desfile histórico que marcó época, una prenda con historia, o una tendencia actual explicada con su genealogía. También moda argentina (Paco Jamandreu, Pablo Ramírez, Gino Bogani…). **(b) Moda de la calle porteña:** cómo se vestía Buenos Aires en una época (el Centenario de 1910, los años 20 en la calle Florida, los 40, los 60 y el Di Tella, los 80…), con **3 o 4 fotos de archivo** (en Commons hay muchas del Archivo General de la Nación: buscar «Archivo General de la Nación Argentina» + año o lugar), qué se usaba, por qué y qué quedó hoy. Anotar en el registro cuál de los dos formatos salió.
- **Miércoles — Letras argentinas:** Borges, Cortázar, Ocampo, Pizarnik, Arlt, Storni, Walsh, Saer, Aira, Piñeiro… Fragmento corto (cita breve si no es de dominio público) y contexto.
- **Jueves — Cine clásico + moda en pantalla:** una película vieja, un actor o una actriz, un director. Si hay un ciclo en BA (Sala Lugones, MALBA, Cineteca), usarlo. Siempre con una caja «Moda en pantalla»: el vestuario de una película clásica y quién lo diseñó (Givenchy, Edith Head, Travilla, Adrian, Chanel…).
- **Viernes — Música clásica:** una obra con guía de escucha por movimientos, su historia y dónde escucharla en BA (Colón, Usina del Arte, CCK). Sin plan de fin de semana: los sábados estudia y los domingos juega al hockey todo el día. Las ediciones de sábado y domingo pueden leerse a lo largo del día.
- **Sábado — Ballet:** una obra (Cascanueces, El lago de los cisnes, Giselle, La bella durmiente, Don Quijote, Romeo y Julieta…), un personaje o un momento: su historia, la música, bailarinas y bailarines legendarios (Pávlova, Nijinsky, Fonteyn, Nuréyev, Plisétskaya, Paloma Herrera, Julio Bocca, Maximiliano Guerra, Marianela Núñez), qué mirar en una función y qué hay en cartel en el Colón. Es su sección favorita: con cariño y detalle. Siempre con **un video**: un fragmento buscado con WebSearch en YouTube (una variación, un pas de deux, una escena), con la URL verificada en los resultados; nunca inventar un ID. Se marca así, y en la web se reproduce mientras en el PDF queda el link (clickeable en GoodNotes):

  ```html
  <figure class="video" data-youtube="ID_DEL_VIDEO" data-inicio="0" data-titulo="El cisne negro, coda del acto III">
    <a class="video-link" href="https://www.youtube.com/watch?v=ID_DEL_VIDEO"><span class="play">▶</span><div><b>El cisne negro · coda del acto III</b><span>Marianela Núñez · Royal Ballet · 3 min · mirar en YouTube</span></div></a>
    <figcaption>Qué mirar: los 32 fouettés…</figcaption>
  </figure>
  ```
- **Domingo — Edición lenta:** un texto clásico más largo, **«la semana en seis titulares»** (no diez), repaso de las palabras de la semana en francés e inglés, y el «asombro de la semana».

#### El fin de semana es más tranquilo

Sábado y domingo se leen con tiempo y sin apuro, y tienen que **pesar menos**, no más. Además del largo de la tabla de arriba:

- El sábado, la sección de ballet y el sudoku son el corazón de la edición: ahí sí se puede ir con detalle. El resto va corto.
- Las noticias del fin de semana van en **modo resumen**: lo importante, en pocas líneas, sin análisis largo.
- **Se pueden saltear** en sábado y domingo, si la edición queda ajustada: «Hoy en la historia», la receta (los findes puede ir solo si es simple y rica) y el English corner del sábado.
- El tono también cambia: más conversado, menos informe. Nada que dé la sensación de tarea pendiente.

La historia argentina entra en «Hoy en la historia»: alternar efemérides universales y argentinas.

### Edición especial de fin de mes: «Tu mes en Lula»

El **último día de cada mes**, la edición normal suma al final una sección especial (`class="sec especial"`, que empieza en página nueva con `nueva-pagina`), armada a partir de `ediciones/registro.md`:

- **Tu herbario del mes:** todas las especies que salieron (árbol, flor, ave), cada una con su foto chica y una casilla «la vi», para tildar en GoodNotes.
- **Palabras del mes:** todo el vocabulario de francés e inglés del mes, en dos columnas, para repasar tapando una.
- **Lo que leíste:** los clásicos, las películas, las obras, las casas de moda y los ballets del mes, en una lista linda.
- **Los números del mes:** cuántas ediciones, noticias, países del mundo que aparecieron, sudokus.
- **Tu balance:** tres preguntas para escribir (qué te gustó más, qué aprendiste, qué querés que aparezca más).

El **31 de diciembre** es «Tu año en Lula»: lo mismo, pero del año entero, con lo mejor de cada mes.

### Progresión del francés

**Reiniciado el 1 de diciembre de 2026 a pedido de Lula: vuelve a la semana 1, sin dar por sabido nada de lo anterior.** Arranca desde cero. Muy de a poco: una semana por tema, repitiendo mucho vocabulario. Orden: saludos y presentarse (*je m'appelle, j'habite*) → números y la hora → la rutina de la mañana → comida y café → el clima (*il fait…*) → la ciudad y direcciones → la familia → gustos (*j'aime, je préfère*) → artículos y género → negación (*ne… pas*) → *aller* y *faire* → futuro próximo. Frases de 3 a 6 palabras el primer mes, siempre con pronunciación aproximada. Recién después de dos meses, párrafos cortos. Anotar en el registro qué se vio y las palabras nuevas. En el «Repaso de idiomas» del cuaderno, no pedir palabras de francés anteriores al reinicio.

## Reglas de contenido

1. **Todo verificado.** Cada noticia sale de una búsqueda web del día, y cada dato se chequea con al menos una fuente. Si no se puede verificar, no va. Nada inventado: ni citas, ni cifras, ni horarios.
2. **Fuentes al final**, con links reales.
3. **Sin repetir:** antes de elegir el árbol o el ave, el clásico, la obra, la casa de moda y el lugar, leer `ediciones/registro.md` y no repetir nada de los últimos 60 días. **Excepción: el biotec.** Lula no leyó las secciones de «Biotec en el mundo real» anteriores al 1 de diciembre de 2026, así que esas instituciones, empresas y laboratorios se pueden volver a usar (contándolos de nuevo, no copiando el texto). Después, agregar lo de hoy al registro.
4. Textos literarios: solo dominio público completos, o citas breves con atribución. Las traducciones, propias.
5. Nada de noticias policiales morbosas ni chimentos.
6. Hilar las secciones cuando se pueda (la noticia de Marruecos → el inglés → el mapa), sin forzarlo.

## Cómo se arma (paso a paso)

1. Fecha de hoy en Buenos Aires (`TZ=America/Argentina/Buenos_Aires date +%F`). El número de edición es el de la última + 1. **La numeración se reinició el 1 de diciembre de 2026 a pedido de Lula: esa edición es la Nº 1 y la del 2 de diciembre es la Nº 2.** No volver a la numeración vieja. **Si ya existe `ediciones/<hoy>.html`, no la rehagas:** saltá directo al paso 9 (el mail).
2. Leer `ediciones/registro.md` y la última edición.
3. Investigar con búsqueda web: noticias del mundo y de Argentina de las últimas 24 h, pronóstico de BA para hoy, agenda cultural de la semana, un estudio científico reciente, efemérides del día.
4. Copiar la última edición como plantilla a `ediciones/AAAA-MM-DD.html` y reemplazar todo el contenido. Mantener la estructura HTML, las clases y los `id` (los `textarea` y `checkbox` necesitan `id` únicos). Actualizar `<title>`, `description`, `lula:numero`, `lula:fecha`, el link al PDF y el quiz (`data-ok` = índice desde 0 de la opción correcta).
5. Generar el sudoku (`python3 scripts/sudoku.py AAAA-MM-DD <nivel>`) y pegarlo. Marcar las fotos (ver «Fotos y diseño»). Se puede probar el PDF con `node scripts/pdf.mjs ediciones/AAAA-MM-DD.html` (saldrá sin fotos), pero el PDF definitivo, con fotos, lo genera GitHub Actions después del push; no subas el PDF de prueba.
6. Actualizar la portada y el link fijo `hoy.html`: `python3 scripts/indice.py`.
7. Agregar lo de hoy a `ediciones/registro.md`.
8. Commit («Edición Nº N — AAAA-MM-DD») y push a la rama por defecto del repo. GitHub Pages publica solo.
9. Mandar el mail (ver abajo).

## Fotos y diseño

Cada edición lleva **entre 15 y 22 fotos** de referencia de lo que se cuenta: la persona de la noticia, el lugar, el árbol y el ave, la receta, el autor del clásico, la película, la obra de arte, el mapa. Se bajan solas de **Wikimedia Commons** (imágenes libres, con crédito) en GitHub Actions: el entorno de Claude no tiene acceso a Commons, así que no hay que descargarlas a mano.

Cómo marcarlas en el HTML:

```html
<figure class="foto der retrato" data-id="kafka" data-buscar="Franz Kafka portrait 1923" data-archivo="Franz Kafka, 1923.jpg">
  <img alt="Retrato de Franz Kafka">
  <figcaption>Franz Kafka en 1923. <span class="credito"></span></figcaption>
</figure>
```

- `data-id`: nombre corto y único en la edición (sin espacios). `data-buscar`: búsqueda en inglés, concreta (nombre científico, nombre completo, título + año). `data-archivo`: opcional, el nombre exacto del archivo en Commons si se conoce.
- Sin `src` y con el `<span class="credito">` vacío: el script `scripts/fotos.py` completa las dos cosas y marca la figura con `data-lista`.
- Clases de tamaño: `panoramica` (21:9, ancho completo), `der` o `izq` (flotante al 40 %), `retrato` (4:5), `cuadrada` (1:1). Dos fotos lado a lado: envolverlas en `<div class="dos-fotos">`. La tapa: `class="foto portada-foto"` con un `<span class="sello">` adentro.
- No usar fotos de gente común ni de menores; sí de figuras públicas, obras, lugares, especies.

Recursos de diseño que se pueden usar: `class="capitular"` en el primer párrafo de una nota larga; `<p class="destacado">` para una cita que resalte; `<p class="ornamento"></p>` como separador; `<span class="etiqueta">` para una etiqueta de color. Las secciones se numeran solas.

Después del push, GitHub Actions baja las fotos, genera el PDF y publica. Si la búsqueda trae una foto que no corresponde, cambiá `data-buscar`, sacá `data-lista`, el `src` y el crédito, y volvé a hacer push.

## El mail

- Asunto: `Lula Nº N · Jueves 1 de octubre — <titular principal>`
- Cuerpo en HTML, corto: saludo, clima, las 3 o 4 cosas más importantes en una línea cada una, y dos botones/links:
  - Leer en la web: `https://morenoluana.github.io/lula/ediciones/AAAA-MM-DD.html`
  - PDF para GoodNotes: `https://morenoluana.github.io/lula/ediciones/AAAA-MM-DD.pdf`
  - Si GitHub Pages no está activo todavía, usar `https://github.com/morenoluana/lula/blob/<rama-por-defecto>/ediciones/AAAA-MM-DD.pdf`.
