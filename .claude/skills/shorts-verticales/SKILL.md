---
name: shorts-verticales
description: Hacer Reels/Shorts verticales (9:16) de Alejandro a partir de un vídeo largo ya hecho con el método inventario (Chico rosa, estilo «Estoy Tiesa»): guion reescrito en piezas cortas, voz nueva, reutilizar los dibujos del largo, encuadre vertical, rótulos y efectos. Úsala cuando pida shorts, reels o vídeos verticales sacados de un vídeo largo. NO cambia nada de la skill video-inventario.
---

# Shorts verticales derivados de un vídeo largo

Separada a propósito de `video-inventario` (Alejandro pidió no tocar la de los largos). Herramientas propias en
`herramientas/shorts/` (copias: `montar_vertical.py`, `voz.py`, `efectos.py`, `variante.py`, `preparar_escena.py`).
Ejemplo completo: `herramientas/shorts/domingo/` (3 shorts del vídeo «domingo»).

## Flujo
1. **Guion**: NO son cortes del largo. Se reescriben 2-3 piezas de 30-40 s, cada una con una idea completa:
   gancho en la primera frase (pregunta o frase chocante), un desarrollo con 3-4 imágenes literales y un remate
   (callback al gag visual). Se le enseñan a Alejandro y se espera su visto bueno. Sin CTA salvo que la pida.
   Nombres raros escritos como suenan para la voz («Biung Chul Jan»).
2. **Voz**: `voz.py` (misma voz que el largo) → `voz/shortN.mp3` + `.json` (palabras con `inicio`).
3. **Plan** (`shortN_plan.py` → `shortN.json`, helpers en `comun.py`): un plano por frase o golpe, reutilizando
   los dibujos de `herramientas/video/<proyecto>/img/` con sus mismos cambios, alternas y bocas (mirar en los
   `trozo*.json` del largo cómo se usó cada dibujo: `cambios`, `alterna`, `boca_en`, `bocas`). Cada cambio y
   rótulo en el `inicio` de SU palabra. Solo se dibuja nuevo en Magnific si falta algo imprescindible.
4. **Montar**: `python3 ../montar_vertical.py shortN.json salida.mp4 [--frames t1,t2…]`; revisar con `--frames`
   y con una hoja de contactos a 1 fps del vídeo final antes de entregar.
5. **Sonido**: sin música. `efectos.py video efectos/shortN.json final.mp4` (mismos mp3 del largo; pop en cada
   rótulo-golpe, whoosh 0,18 s antes de los cortes grandes, sonidos literales: sirena, alarma, libros…).
6. Entregar los MP4 a Alejandro (no se suben al repositorio: `.gitignore`).

## Encuadre vertical (1080×1920) desde dibujos 16:9
- **TODO A PANTALLA COMPLETA** (lo pidió Alejandro: nada de franjas difuminadas). Cada dibujo ancho se AMPLÍA por
  arriba y abajo con Magnific `images_expand` (130 créditos): subir el dibujo base (`creations_request_upload` +
  PUT + `creations_finalize_upload`), `customWidth` 1920, `customHeight` ≥ 1920/marco·16/9 (2400 vale para
  marco ≥ 1.35; más alto para marcos menores), `imageX` 0, `imageY` = (alto−1072)/2 y un `prompt` del tipo
  «continue the same flat cartoon drawing seamlessly: <techo/pared/cielo> above, <suelo> below, no new
  characters, no text». Se guarda en `lleno/<familia>.jpg` y se apunta en `lleno/hechos.txt` («nombre id alto»);
  `lleno(P)` de `comun.py` lo pone solo en cada plano con `marco`. Solo se amplía el dibujo BASE: el montador pega
  encima el dibujo real del instante (cambios, alternas, bocas) en su sitio, así las variantes encajan.
- Revisar cada ampliación: a veces REPITE la escena en viñetas o la fila de figuras (evolución). Fondo liso →
  rellenar por código con su color; dibujo con marco blanco propio → recortarlo, ampliar el recorte y pegar
  solo esas filas (`pegar_y`). A veces prolonga el cuerpo de él (piernas): subir el marco y `ly` negativo
  (desplaza el encuadre hacia arriba, en fracciones del alto del dibujo) para que no se vea.
- `marco` 1.35-1.8 = escala sobre el ancho; `cx` = qué parte queda centrada. Los rótulos de pantalla van sobre
  el techo/cielo (y≈230-370) o el suelo (y≈1650-1720).
- **recorte** (sin `marco`): altura completa; `cx`/`cy` 'auto' centran la cabeza magenta (cabeza al 33 %).
  Solo cuando el personaje es lo único importante; si lo que cambia (portátil, tele, zorro…) queda fuera del
  recorte, usar marco.
- Si la cabeza se sale por el borde con marco grande, bajar la escala o mover `cx`.
- Rótulo `R(...)` = coordenadas de pantalla; `D(...)` = coordenadas del dibujo 1920×1080 (pantallas, carteles,
  pancartas del dibujo), se convierten solas con el encuadre.
- Un plano sin `_bocao.png` necesita `boca_o` apuntando a la `_boca.png` (si no, falla al renderizar entero
  aunque `--frames` funcione).

## Lecciones
- Que se vea QUIÉN hace cada cosa: si la frase habla del abuelo, el plano es del abuelo (en el short 3 salía él con
  el encargado en «un no tiene final» y él con una señal de STOP en «el no te deja parar»: no se entendía). Nada de
  personajes sin presentar (él de niño junto al abuelo). Si el remate es «sin mirar el móvil», que se vea el móvil.
- Revisar CADA rótulo terminado de escribir (fotograma en t0 + letras·0,045 + 0,25 s) y ampliado: en los rótulos
  `D` la `y` es la parte de ARRIBA del texto, no su centro (el «4» del cartel quedaba en el borde de abajo); y que
  todo lo que lleva texto dentro del dibujo (las dos pancartas) quepa en el encuadre: bajar el `marco` o mover `cx`.
- Cada short tiene que entenderse SIN haber visto el largo: el guion del short 3 hablaba de «su banco» y «mis
  cursos» sin presentarlos y acababa en «entrenando algo que no sé hacer» (¿qué?). Se reescribió con un remate
  propio y concreto (él en el mismo banco, sin aguantar dos minutos sin el móvil). Antes de grabar, leer el guion
  como si fuera la primera vez.
- Revisar la ANATOMÍA de cada dibujo reutilizado (brazos y manos): `es_bano_pancarta_b` tiene TRES brazos y se
  coló; en el short 1 se quitó ese cambio. Si hace falta el gesto, redibujarlo pidiendo «exactly two arms».
- Al ampliar en vertical, si el dibujo corta al personaje, la IA le inventa la parte de abajo (pantalón corto,
  piernas o pies descalzos magenta). En el `prompt` describir su ropa: «his LONG grey sweatpants continue down to
  his ankles and he wears white sneakers… no shorts, no bare legs».
- Cada plano tiene que ILUSTRAR lo que se dice en ese momento, no reutilizar un dibujo «porque sale el personaje»:
  el short 1 empezaba en la cama con «el jefe más tóxico… soy yo» y no tenía sentido (ahora: él de jefe en la
  oficina y, en «soy yo», se ve que el empleado también es él). Mirar qué cuenta cada dibujo en el largo.
- Nada se nombra con «el/la» sin haberlo presentado antes en ESE short (en el largo sí estaba; en el short no):
  «Prometeo con la pulsera» sin haber salido la pulsera. Se arregla en el guion (`voz.py rehacer` de la frase:
  «me cuenta los pasos con la pulsera» → se ve la pulsera contando pasos; luego «con MI pulsera»).
- En recorte, un rótulo arriba le tapa la cabeza: pasar ese plano a marco o poner el rótulo abajo.
- Los rótulos se escriben letra a letra: en un fotograma suelto parecen cortados; comprobar el ancho con el
  rótulo terminado.
- Rótulos cortos y gordos (1-2 palabras, tam 110-190); repetir el mismo rótulo como estribillo funciona
  («MÓVIL» tres veces). Nada de «¡ !» (la fuente los hace parecer «I»); «i» minúscula en mayúsculas (SiN, OPTiMiZAMOS).
- El remate final se sostiene ~2 s después de la última palabra (`duracion` = voz + 1,6-2 s).

## Vídeos verticales NUEVOS (no sacados de un largo): ejemplo `herramientas/video/qr_restaurante/`
- Se dibuja directamente en 9:16 (Magnific `aspectRatio: 9:16`), mismo método de escenas con gags del largo (voz,
  movimientos, dos bocas, efectos). Un solo sitio que se repite (el restaurante) con el mismo secundario (camarero)
  da continuidad. Montaje con `herramientas/shorts/montar_vertical.py` en modo recorte (`zoom` 1,2-1,45 para
  acercarse a él: la imagen de 2k tiene resolución de sobra; móviles con `zoom` 1,35 centrado en la pantalla).
  Textos dentro de pantallas con `D(...)` en unidades de 1920 de ancho (medir la pantalla en píxeles × 1920/ancho).
- Lecciones de la revisión (2026-11-17, «revisa el vídeo completo porque tiene fallos»):
  1. Mirar qué hay DETRÁS de su cabeza: una planta en la pared parecía que le salían hojas. Quitarla con una
     edición «REMOVE ONLY the plant…» de cada base; las variantes ya hechas se reaprovechan protegiendo la zona
     que cambió (si no, la vuelven a pintar) y, si un brazo cruzaba esa zona, rehacer esa variante desde la base limpia.
  2. La IA escribe palabras falsas (en inglés) en cartas, PDFs y pantallas aunque se pida «no text»: al acercarse se
     leen. Pasar las líneas de texto a rayas grises por código (`pdf_limpio.py`) y hacer los «zoom» como página
     limpia recortada (no con `zoom` 4 sobre el móvil: asomaban el borde y la mano).
  3. Ningún plano de más de ~3 s casi quieto: el formulario de 5,5 s se partió con un plano de él con la ceja
     levantada en «para una mejor experiencia». El final quieto se anima con un segundo dibujo (la nubecita sube).
- Segunda revisión (2026-11-17: «al principio no se entiende lo que dice; al señalar el QR el brazo se vuelve
  translúcido; al final el texto se corta; hay que poner subtítulos»):
  1. Escuchar (transcribir) el arranque: la voz metió un «allí» y se trababa. La primera frase no se puede rehacer
     con `voz.py rehacer` (no hay silencio delante): `empalme_inicio.py` la graba aparte con el resto como contexto
     y la empalma; luego `reajustar.py` lleva plan y efectos a la voz nueva.
  2. Una variante hecha sobre la base vieja deja «fantasmas» (brazo medio transparente) si la base cambia: rehacer la
     variante editando la base nueva.
  3. Ningún rótulo debe cortarse a medio escribir o recién escrito: `vel_letra` 0,03 en el plan, rótulos 0,1 s antes
     de su palabra y, si cae en el cambio de plano, repetirlo en el plano siguiente (con `t1`). Comprobar con un
     listado «tiempo que se ve completo» (≥ 0,9 s).
  4. SUBTÍTULOS siempre en los verticales: `"subtitulos": {"y": 230, "tam": 76}` en el plan (letra blanca gruesa con
     contorno negro, grupos de ≤5 palabras cortados en la puntuación). Se ocultan solos mientras hay un rótulo grande
     de pantalla (los de dentro del dibujo, `D`, no los ocultan). Si tapan algo del dibujo, `"sub_y"` en ese plano
     (p. ej. 1700 = abajo) o `"sin_subtitulos": true`.
- Tercera revisión (2026-11-17): 1) al final de la voz había un resoplido («pff») tras la última palabra: medir la
  energía del audio y cortar la voz justo después de la última palabra (`atrim` + fundido de 0,08 s). 2) Subtítulos y
  rótulos coincidían: ahora el subtítulo se oculta mientras hay CUALQUIER rótulo (también los de dentro del dibujo) y
  0,35 s antes de que aparezca uno grande, aunque sea del plano siguiente. Revisar con una hoja de la franja de arriba
  cada 0,2 s. 3) Lo que se escribe raro para que la voz lo pronuncie («zum») se corrige en los subtítulos con
  `"subtitulos": {"cambiar": {"zum": "zoom"}}`.
- Portadas (2026-11-19, «no se ve bien el texto» en la de la pasta de dientes): sobre un fondo cargado (estanterías,
  pasillos llenos de colores) el halo blanco no basta. Poner el título en CARTELES blancos con borde negro grueso,
  sombra y un poco girados (`herramientas/video/pasta_dientes/portada.py`), letra más grande y el remate en rojo.
- Narrador que CITA a otros (2026-11-24, «La báscula» de la nutri: «cuando dice "¿Y la báscula?" debería sonar la
  paciente» y «en varios momentos la nutri no está animada»): 1) cada frase citada de otro personaje (paciente, señora,
  abuela…) va con SU voz: `nutri_bascula/voces_citas.py` parte de la locución aprobada y sustituye solo esas frases
  (cada palabra lleva `quien`; los tiempos de después se recolocan solos con `Tt`), subtítulo de otro color por persona.
  2) La narradora mueve la boca en TODOS los planos donde se le ve la cara, no solo en los suyos de cerca, y el que
  habla en cada momento abre la suya: `esc(..., hablan={'ANA': {dibujo: capa}, 'PACIENTE': {...}})`. Un dibujo donde
  alguien tiene la boca ya abierta y no habla se cierra antes con una edición (`CERRADAS` en `preparar.py`).
  3) «Ruido de fondo cuando habla la paciente»: algunas voces de la biblioteca de ElevenLabs vienen grabadas bajas y
  con siseo; al igualar el volumen sube también el ruido. Medir el suelo de ruido de cada toma (percentil 10 por
  ventanas de 50 ms) antes de usarla y limpiar las citas con `highpass` + `afftdn` suave (el `agate` se comía el «¿Y…»).
  Después «ahora está súper baja»: la voz elegida (Carolina) era apagada, con la mitad de energía en 1-4 kHz que la
  narradora; a igual RMS se oía floja. Elegir voces con PRESENCIA parecida a la narradora (proporción 1-4 kHz ≈ 0,3),
  medir cada frase en LUFS en el vídeo final (`ebur128`), y quien reclama o se impacienta, 1-2 dB por encima.
  En «El Tetris» la primera paciente «sonaba muy mal»: era una voz de atención al cliente (Gloria), lenta y rígida, y
  además pasada por el filtro de ruido. Para personajes, voces de diálogo o de personajes (Sara Martín, Estela, Marco),
  probar 3-4 con la frase real y quedarse con la limpia; el `afftdn` SOLO si la toma tiene ruido (mínimo por ventanas
  > 20 dB): en una voz limpia la deja «a lata» (`voces_citas.py` ya lo decide solo).
- «El comienzo muy estático» (El Tetris): los primeros 5 s piden un cambio cada ~1,5 s ligado a la frase (Ana enseña el
  plan de dieta en «dietas», sube un bloque en «Tetris» y caen piezas sobre el planificador con su sonido; coge el
  móvil en «me escribe»). Objetos que caen: `"cae": s, "y0": -250` en `objetos` de `montar_vertical.py`.
- Lo que se ve DENTRO de un móvil (story, foto, videollamada) tiene que ser el MISMO sitio que la escena donde está
  esa persona («no coinciden la escena donde escribe y la story», «hay 2 sofás», «el sofá está girado respecto a la
  tele»): dibujar la foto con el dibujo de esa escena como referencia («same room: the same TV, cabinet…») y desde sus
  ojos (sus manos en primer plano), y luego meterla en la pantalla editando el dibujo del móvil («replace ONLY the
  picture inside the phone screen with the second reference»). Comprobar que el mueble principal mira a la tele.
- «Poca animación de los pacientes, parecen fotos fijas» (El Tetris): TODO personaje que sale más de ~1,5 s necesita un
  segundo dibujo (misma cabeza, cambia una mano/gesto o algo del decorado: pulgares tecleando, risa, plato que se aleja,
  bocado al cruasán, espiar entre los dedos, chorro de agua) alternado con `alterna` cada 0,25-0,7 s; con `hasta` se
  para antes de un `cambio`. Y el mismo personaje en dos escenas, con la MISMA ropa (editar con su dibujo como 2.ª
  referencia). Planos con marcos (videollamada) o personaje pequeño: zoom hasta que llenen el cuadro.
- Ritmo (El Tetris: «corta los espacios sin locución», «falta sonido, cuando quitas la música cae el ritmo», «el agua
  entra tarde»): 1) toda pausa entre palabras > 0,18 s se deja en 0,14 s aunque tenga respiración (al final de
  `voces_citas.py`; ritmo_voz solo corta silencio absoluto); 76 s → 71 s. 2) Base de 8 bits por código todo el vídeo
  (`efectos/fondo.mp3`) → DESCARTADO: «la música de fondo no me cuadra, es una locura». Sin base musical continua; el
  ritmo, con pausas cortas, efectos y la melodía solo donde se menciona.
  3) Golpe de aire en cada corte sin efecto y «pop» en cada rótulo (automático en el plan). 4) Un sonido de algo que
  se VE desde el primer fotograma (agua saliendo) empieza con el plano, no en la palabra que lo nombra.
  4) «No van bien los sonidos con lo que hace»: cada efecto tiene que tener su dibujo. Si suena el golpe de la báscula
  contra el suelo, en ese momento se tiene que VER en el suelo (un dibujo intermedio, `es_miercoles_s`).
  5) Los `Tt(palabra, desde)` anclados a otra palabra (`Tt('el', T('pesarse'))`), nunca a segundos fijos: al cambiar una
  voz los segundos se mueven y el plan se rompe.

## Sketch de DIÁLOGO entre dos personajes (ejemplo `herramientas/video/buhardilla/`, Chico rosa + agente)
- Personaje secundario completo antes (como el agente: `public/personajes/agente/`), y su referencia en cada escena.
- Voz: `herramientas/video/dialogo.py guion.txt voz/x` (líneas «QUIEN: texto», voces en `VOCES`; cada frase con la
  anterior y la siguiente como contexto; `--rehacer N` rehace solo una). El json lleva `quien` en cada palabra.
- Dibujos: decorados vacíos primero (`loc_*`) y cada escena editando su decorado con las DOS referencias (siempre
  el mismo piso). Bocas: una edición por personaje que habla en ese dibujo («_rboca» del rosa, «_aboca» del otro,
  «Change ONLY the mouth of the bearded man…»); `preparar.py` recorta cada una (rosa por la cabeza magenta, el otro
  por la mancha de cambio). Un movimiento con la cabeza en el mismo sitio reutiliza la boca de su base.
- Plan: `"hablan": {"ROSA": {dibujo: [boca]}, "AGENTE": {...}}` en cada plano: el montador abre solo la boca del
  que habla en ese instante. Subtítulos de un color por personaje: `"subtitulos": {"colores": {"ROSA": [255,120,210],
  "AGENTE": [255,222,90]}}` (se cortan al cambiar de personaje).
- Coste real: ~100 imágenes (≈6.500 créditos) para 66 s, sin contar el personaje nuevo.
- Para descargar de Magnific sin gastar contexto: `creations_get` con 40+ ids (rellenar con ids viejos) para que la
  respuesta vaya a fichero y leerla con `herramientas/dl_magnific.py`; con 28 aún salía en línea.
- REVISIÓN de «La buhardilla» («no se entiende bien, en el que te pasé había un plano más fijo»): un dibujo nuevo por
  frase, cada uno con otro encuadre (el agente diminuto en uno y gigante en el siguiente) y los dos mirando a cámara
  no se lee como conversación. Estructura que funciona: 1) PLANO FIJO de los dos mirándose, grandes (de rodillas
  arriba), que vuelve una y otra vez; los gestos son ediciones de ESE dibujo; 2) PRIMER PLANO de cada uno mirando
  fuera de cuadro hacia el otro, para las preguntas y las reacciones; 3) los gags, planos aparte y cortos.
  Subtítulos de 2-3 palabras (`"max": 3`), `tam` 96 y `contorno` 14; casi sin rótulos (los rótulos ocultan el
  subtítulo y en un diálogo lo que importa es saber qué dice cada uno). Si el subtítulo tapa una cabeza: `sub_y` 1700.
- RITMO (Ana Cardo, 2026-11-22: «siento que le falta algo de ritmo»): 1) voz más ágil sin rehacerla:
  `herramientas/video/ana_cardo/ritmo_voz.py entrada salida 1.1 0.22` (deja cada silencio en ≤ 0,22 s y acelera un
  10 % sin cambiar el tono; corrige el json): 80 s → 67 s. 2) GOLPES DE ZOOM en el remate de cada frase: copia del
  plano con `zoom` 1,3-1,45 centrado en la cara (sacada de su capa de boca) en la palabra del remate y vuelta al
  plano abierto en la frase siguiente (`GOLPES` en su plan.py) + un whoosh muy bajo (-14 dB) en cada golpe.
  Ningún plano de más de 3-4 s sin un corte o un cambio.
- 2026-11-22 (Ana Cardo, vídeo vertical de la nutri): «le falta el aguacate en el jersey en algunos planos; el súper con
  los alimentos a la altura de los ojos no es realista; siempre está de frente». 1) Revisar el VESTUARIO de cada dibujo
  (seña del personaje: aguacate en la sudadera) en una hoja de todos los `img/*.jpg`; si falta, edición «Change ONLY her
  sweatshirt: big avocado print… like the reference» con la referencia como segunda imagen, y que lo que sujeta no lo tape.
  2) Los gags del mundo real, como son de verdad (pasillo de cereales: los de mascotas a la altura de los ojos y de los
  niños, avena sencilla abajo; nada de verduras en bandejas por el suelo). 3) Variar el ÁNGULO: no todo de frente a
  cámara; de lado o de tres cuartos haciendo la acción (estudiando de perfil, recogiendo el título de una profesora, de
  perfil con la lupa, en la nevera leyendo la etiqueta), y a cámara solo cuando se dirige al público (presentación,
  remates, «sígueme»). Una boca de perfil que gira la cara entera no vale: ese plano va en voz en off.
- 2026-11-22 «el aguacate le palpita en el jersey»: la capa de boca de un dibujo se había sacado comparando con OTRA
  versión del dibujo (la base se cambió después por una con el aguacate) y la diferencia más grande era el aguacate:
  al hablar aparecía y desaparecía. La boca se compara siempre con el dibujo del que se editó (`ORIGEN` en
  `ana_cardo/preparar.py`). Comprobación automática: buscar fotogramas que cambian y vuelven al siguiente con más de
  ~200 px (a 180×320) fuera de los subtítulos; si caen en el cuerpo y no en la cara, es una capa mal recortada.
- 2026-11-22 (air fryer, «revisa el vídeo entero: cuando sale corriendo, el dedo raro al comprar»): antes de montar,
  hoja de TODOS los `img/*.jpg` a ~420 px de ancho y mirar la anatomía y la pose de cada uno: 1) un «corriendo» con dos
  dibujos de posturas distintas alternados parece que da saltitos: mejor UNA pose de carrera clara de lado con líneas de
  velocidad (y si se alterna, la variante tiene que ser la misma pose con solo las piernas cambiadas); 2) manos que
  aprietan teclas salen deformes: contar la acción con un plano de detalle limpio (el dedo pulsando el botón de la web)
  y su cara decidida aparte; 3) poses inclinadas raras (piernas atravesando el marco de la puerta) → redibujar de pie.
  También: cada imagen cuando se dice («todas las semanas entraba a mirarla» = él mirando el portátil; el hospital
  entra en «como quien va a ver…»; «ahí está mi air fryer» = la web) y ningún rótulo tapa una frase entera de la voz
  (darles `t1` para que el subtítulo vuelva).
- 2026-11-22 (nutri, «no está bien el clip de la madre»): al pedir un personaje ya visto usando como referencia una
  ESCENA anterior, la IA copió el decorado entero (el comedor familiar con la silla vacía de Ana y dos mesas con la
  misma olla, ella de pie detrás de una silla): no se entendía dónde estaba. Pedir «use the image ONLY for her
  appearance… a NEW simple clean scene: one single room, no other people» y describir el sitio que toca (de noche en
  su sillón con el teléfono). Revisar que cada escena tenga UNA composición clara, sin elementos duplicados.
- 2026-11-23 (app de ligar, «tiene fallos y el comienzo es algo estático»): 1) el ARRANQUE no puede ser un solo dibujo
  5-7 s: partir la primera frase en 2-3 planos (ella da golpecitos al reloj en «ya va siendo hora», la app instalándose,
  él sorbiendo espaguetis alternando en «mientras cenaba»). 2) Comprobar por código cada rótulo: tiempo que se ve
  ENTERO hasta su `t1` o el corte (≥ 0,9 s); un GOLPE de zoom copia el plano SIN rótulos, así que un rótulo que empieza
  después de un golpe no sale nunca («47 EN 2 SEGUNDOS» no se veía): no poner golpes antes de un rótulo del mismo plano.
  3) Los planos de pantalla de móvil de más de 4 s se parten (notificación en la pantalla bloqueada → la foto), y las
  acciones repetidas (deslizar) llevan dos dibujos alternando cada 0,15 s.
- 2026-11-23 (app de ligar v3, «tiene 3 brazos con los 47 corazones; la hermana estática es raro»): la IA dibuja TRES BRAZOS
  casi siempre que se pide «desliza con el dedo / sujeta el móvil con una mano y toca con la otra» (dos antebrazos
  saliendo del mismo lado); tres intentos fallaron aunque se pidiera «exactly two arms». Lo que funcionó: EDITAR un
  dibujo que ya tiene los brazos bien («keep BOTH ARMS AND HANDS EXACTLY AS THEY ARE… change ONLY the face, add hearts»).
  Revisar los brazos con recortes AMPLIADOS de la zona de las manos (en la hoja pequeña no se ve). Y un secundario que
  está en el plano no se queda congelado: dos dibujos suyos alternando (golpecitos al reloj ↔ señalarle, teclear) o
  un cambio en su palabra; si el segundo dibujo la mueve entera, mejor como cambio único que alternando (salta).
- 2026-11-23 (app de ligar, «la intro va atropellada»): la voz decía «…conozca a alguien, así que…» del tirón y
  `ritmo_voz.py` dejó «cenaba. Primero» casi pegado. Las primeras frases (el gancho) NO se aceleran ni se les recortan
  pausas: se rehacen solas con <break> de la propia voz y se empalman con el resto (`app_ligar/empalme_intro.py`);
  el plan y los efectos se recolocan solos porque salen de la voz. Escuchar (transcribir) el arranque siempre.
- 2026-11-27 («Nutricionista de Instagram», nutri + «gurú»: «no has animado nada, solo salen imágenes»): un dibujo por
  frase con UN cambio no basta. Cada plano lleva 2-3 dibujos de gesto del mismo personaje (ediciones del dibujo: otra mano,
  otra cara, sorbe, guiña, se rasca) alternando cada 0,35-0,6 s mientras dura (`alterna` con `hasta` hasta la palabra del
  cambio) y el gesto que cuenta la frase en SU palabra; si después del cambio también tiene que moverse, otro plano con
  `seguido` (sin golpe de aire) y su propia alternancia. A Ana se le cambian solo los brazos (misma cabeza = sirve la
  misma capa de boca). Un gesto hecho editando OTRO gesto se pega primero sobre ese gesto en bruto y se lleva a la escena
  con la MISMA afín del gesto madre (medirla otra vez fallaba y salía la imagen emborronada).
- 2026-11-27 («la boca permanece cerrada todo el rato»): la locución de `voz.py generar` NO lleva `quien` en las palabras
  y con `hablan` el montador solo abre la boca del que habla según ese campo: sin él, NADIE abre la boca. Poner
  `quien='ANA'` (o el narrador) en todas las palabras al preparar la voz. Antes de entregar, mirar SIEMPRE una tira de
  recortes AMPLIADOS de la boca a 8 fps en dos planos del narrador (la hoja de contactos pequeña no lo enseña).
- 2026-11-27 («¿no tienes las imágenes de la nutri?»): los planos de Ana se dibujaron con su referencia suelta y salió
  OTRA consulta y otra Ana. Los vídeos de un personaje que ya tiene vídeos se hacen EDITANDO sus escenas anteriores
  (Ana: `nutri_bascula/img/es_orgullosa.jpg`, `nutri_tetris/img/es_portatil.jpg` = su consulta de siempre con diploma,
  reloj, póster de verduras y mesa con fruta), no con la referencia de personaje sola.
- 2026-11-28 («lo siento muy plano, siempre los mismos recursos visuales, le falta ritmo… los otros estaban mejor»): el
  secundario salía SIEMPRE igual (de cuerpo entero, de frente, en el centro, plano general). Lo que tenían los buenos y
  faltaba: 1) un ENCUADRE distinto por plano (`zoom` 1,1-1,3 y `cy` hacia la cara, no todo general); 2) planos de detalle
  intercalados (la pantalla del móvil con su vídeo, los comentarios con la pregunta escrita, él en la impresora); 3) GOLPES
  de zoom (1,3-1,9) en el remate de cada frase, apuntando a lo que cuenta el chiste (la cara, el panadero llorando, la
  seguidora desmayada) con un whoosh muy bajo. Y revisar brazos en recortes ampliados de CADA dibujo base (se coló uno con
  tres brazos) y la capa de boca sobre una cara con sonrisa torcida (asomaba la sonrisa: pedir la boca «centrada, sin labios»).
- 2026-11-28 («hay un cacho que le salen 3 manos, revisa fotograma a fotograma»): los GESTOS editados son los que fallan
  (la mano que sujetaba la pizarra se queda y aparece otra en las gafas; el brazo que se encogía se queda y otro se rasca).
  Al pedir un gesto, decir qué hace CADA mano y que la otra «deja» lo que sujetaba. Revisión obligatoria: hoja de TODOS los
  dibujos usados (bases, gestos, cambios) recortando la mitad de arriba a ~480 px y contar manos uno a uno. Además: los
  GOLPES de zoom deben conservar los rótulos (si no, borran el rótulo a medio escribir), y buscar por código destellos de
  un fotograma y rótulos que se ven enteros menos de 0,9 s.
- 2026-11-30 («Elecciones», chico rosa: «algunas partes no están bien animadas la boca»): TODO plano donde se le ve la cara
  al narrador mientras habla necesita su capa de boca, también los de gag con más gente (vecino, panadería, reunión): no
  solo los planos «es_». Revisar con la hoja de (dibujo + capa) que ninguna capa sea una boca enorme (la edición «boca
  abierta» de un primer plano llorando salió gigante: pedir «SMALL open mouth, same size as his current smile»).
- 2026-11-30 («la boca en la cama y la ventana ocupa espacios que no debería»): 1) la capa de boca se recorta SIEMPRE al
  interior de la cabeza magenta erosionada 10 px (`preparar.py` de rosa_elecciones): así nunca pisa el contorno, la
  almohada ni la ventana; 2) pedir la boca abierta «SMALL… same place and same size as his current mouth» (la IA la
  dibuja enorme); 3) si el gesto alterno mueve o inclina la cabeza, ese dibujo lleva SU propia capa de boca (no la de la base).
- 2026-12-02 («Cena de Navidad», nutri + paciente Lorena): 1) «no me convence el inicio, siempre la misma pantalla de la
  paciente con la nutri sentada»: el arranque (los primeros ~15 s) necesita un dibujo DISTINTO por frase (dónde pasa,
  el gag literal, primer plano de cada una), no variantes de la misma consulta. 2) «la imagen de la nutri en el sofá es
  otro estilo»: al reutilizar una escena de otro vídeo como referencia, comprobar que tiene el mismo trazo y colores que
  las demás del vídeo (el salón de `nutri_dia` era más oscuro y pictórico); si no, dibujar el sitio nuevo con una escena
  de ESTE vídeo como referencia de estilo. 3) «la intro la veo muy atropellada»: el primer párrafo se rehace con
  <break> de la propia voz y sin recortar sus pausas (`nutri_navidad/empalme_intro.py`, y `voces_citas.py` no recorta
  antes de `intro_fin`). 4) Fluidez: nada de golpes de zoom que duren < 0,8 s antes de un corte ni que empiecen < 0,8 s
  después de uno (dos movimientos seguidos = salto); `plan.py` lista la duración de cada plano para revisarlo.
- 2026-12-03 («Speed dating», chico rosa): 1) «el chaval que hace match, cuando habla, tienes que animarle»: TODO personaje
  que habla con su voz necesita boca animada; si su dibujo ya tiene la boca abierta (sonrisa), se pide una edición con la
  boca CERRADA y esa es la base; la boca abierta = el dibujo original (`rosa_speed`: br_diez_c + capa br_diez_c_w). 2) «el
  personaje rosa es bastante más bajito que la otra / en la barra»: al dibujarle con otros adultos pedir «an ADULT the SAME
  SIZE as her, heads at exactly the same height» (o «as tall as the bartender»); revisar la altura en cada plano. 3) «la del
  signo tiene tres brazos»: un brazo que sale de detrás de un chal se lee como un tercero; al pedir el gesto, decir qué
  hace CADA mano (RIGHT hand…, LEFT hand…) y «her arms come from her shoulders».
- 2026-12-05 («Fibermaxxing», nutri): un personaje NUEVO que sale en muchos planos se dibuja primero UNA vez (dibujo
  maestro) y todos sus planos se piden con ese dibujo como referencia («EXACTLY the same young woman as the reference»);
  pedidos todos a partir de la referencia de Ana, la paciente salía distinta en cada uno (con las gafas de Ana, canosa,
  con otro jersey). Pedir sacos y tarros «plain, no labels» evita los «OATS/BRAN/CHIA SEEDS» en inglés.
- 2026-12-07 («Fibermaxxing», «la locución va como leída, no hablada»; tras probar seis voces): VOZ NUEVA DE LA NUTRI =
  Amaia `f9DFWr0Y8aHd6VNMEdTt` con el modelo expresivo (`voz.py generar … --voz f9DFWr0Y8aHd6VNMEdTt --modelo eleven_v3`)
  y el guion con indicaciones de interpretación entre corchetes, en inglés, por frase («[casual, telling a funny story to a
  friend]», «[amused]», «[deadpan]», «[laughs softly]», «[ironic]», «[sighs]», «[incredulous]»: ver
  `nutri_fibra/guion_v3.txt`). Después `nutri_fibra/ritmo_v3.py`: quita de la alineación las palabras de los corchetes (la
  API las devuelve aunque no se oyen) y sube el ritmo un 10 % (atempo, sin cambiar el tono). Pausas: Alejandro las quiere CORTAS («sin las pausas, le
  falta ritmo»): en `voces_citas.py` toda pausa de más de 0,3 s se recorta, dejando 0,05 s tras la palabra y 0,2 s antes de
  la siguiente (la voz v3 arranca antes de lo que marca su alineación: con 0,07 s se comía el «Nor» de «Normal»). La
  voz anterior (Sofía `eZxqQzb5CuYo3Kl6EXfZ`, modelo estable) queda descartada para la nutri.
- 2026-12-07 (después): Alejandro DESCARTÓ también la voz de Amaia («volver a la voz original, no me está convenciendo»).
  La voz de la nutri SIGUE SIENDO Sofía `eZxqQzb5CuYo3Kl6EXfZ` (modelo estable) y lo que anula la nota anterior sobre
  Amaia. Pausas: TODAS cortas (MAXP 0,18 → 0,14 s), también en el primer párrafo («quita el tema de las pausas»).
- 2026-12-07 («las animaciones son repetitivas, los gestos de la nutri son los mismos, la del baño hace todo el rato lo
  mismo»): con 2-3 gestos por personaje NO basta en un vídeo de un minuto. Mínimo 5 gestos de Ana de pie (los de
  `nutri_fibra`: dedo arriba, mano en la frente, pensando, señala a cámara, brazos en jarras, encogida de hombros, brazos
  cruzados, móvil) y 4-5 por cada plano que se repite (videollamada: señala la pantalla, cuenta con los dedos, vaso de
  agua, mano en la frente; la paciente: bolsa de chía, pulgares, cuchara de avena, hombros, abraza el papel). Repartirlos
  como CAMBIOS en la palabra que los justifica (uno por idea), no como una alternancia de dos.
- 2026-12-07 («las animaciones de la chica del ordenador se salen de la pantalla»): en un plano de VIDEOLLAMADA (persona
  dentro de una pantalla), las ediciones dibujan objetos y brazos por encima del marco y del teclado. En `preparar.py`
  (`DENTRO`) la máscara de cada gesto se limita al interior de la pantalla medido en la base (y la ventanita de la otra
  persona se protege): así lo que sobresale queda cortado por el marco, como en una videollamada real.
- 2026-12-07 (portada de «Fibermaxxing»: «no me convence, se repite la imagen»): NO montar portadas empalmando dos dibujos
  para bajar el cartel al centro (se veían las estanterías dos veces). Pedir UN dibujo con la composición en bandas
  («TOP 35% = …, MIDDLE band from 38% to 62% = blank board…, BOTTOM 35% = …») y 2-3 variantes, y elegir la que ya trae
  el cartel en el centro.
- 2026-12-08 («Propuesta de convivencia», chico rosa): Higgsfield cambió de cuenta/plan a mitad (de creator a ultra) y los
  `job_id` anteriores dejaron de servir como referencia («Medio de entrada no encontrado»): seleccionar el workspace
  (`select_workspace`) y SUBIR de nuevo los dibujos base desde `crudo/` (media_upload + PUT + media_confirm). En las bocas
  de personajes secundarios (`*_w`) no aplicar el recorte «dentro de la cabeza magenta»: los labios rosados de una mujer
  pasan por magenta y la capa se quedaba en un trocito sin abrir.
- 2026-12-08 («Propuesta de convivencia»: «el primer clip es muy repetitivo; cuando pregunta a otras personas siempre es
  demasiado pequeño»): 1) el plano de arranque necesita 4-5 gestos, uno en cada frase (`cambios`), nunca una alternancia de
  dos. 2) El chico rosa sale de tamaño niño junto a otros adultos casi siempre que se le dibuja con alguien: pedir en
  TODAS las escenas compartidas «an ADULT EXACTLY AS TALL AS <la otra persona>: the top of his round head at the same
  height as the top of her head» (sentados: los dos sentados, cabezas a la misma altura) y comprobarlo en la hoja antes de
  hacer bocas y gestos. Para rehacerlo, editar la escena anterior con ella y un dibujo del chico como referencias.
- 2026-12-08 («en el clip inicial salen 3 manos»): en un personaje SENTADO CON UN PORTÁTIL, la IA deja las dos manos en el
  portátil y añade una tercera para el gesto. Pedirlo así: «his LEFT hand …; his RIGHT hand …; No hand on the keyboard. He
  has EXACTLY TWO arms and TWO hands in total, no third hand». Y los títulos de un documento en pantalla se escriben DENTRO
  del documento (en su barra de título, por código), no como rótulo flotante.

### Lecciones de «Propuesta de convivencia» (revisión 4)
- MIRAR LOS PIES: la IA puede dejar a alguien «subido» a un mueble (la madre parecía de pie sobre la pata de una
  silla). En la hoja de contacto comprobar que cada persona pisa el suelo; si no, editar quitando el mueble de
  delante y rehacer desde ESE dibujo sus bocas y gestos (todas las variantes tienen que salir de la misma base).
- DOCUMENTOS Y PANTALLAS se enseñan ENTEROS (zoom 1.0) y SIN SUBTÍTULOS en ese plano (`sin_subtitulos: True`):
  con zoom quedaba cortado y los subtítulos tapaban lo que hay que leer.
- Un rótulo largo al final de un plano corto tiene que dar tiempo a leerse: `vel` por rótulo en
  `montar_vertical.py` (segundos por letra, p. ej. 0.015) para que se escriba deprisa.
- 2026-12-08 (portada de «Propuesta de convivencia»): EDITAR un dibujo para bajar un cartel al centro NO funciona (la IA
  devuelve la misma composición). Lo que sí lo trae al centro de primeras: los personajes de CUERPO ENTERO sujetando un
  papel grande A LA ALTURA DEL PECHO («ONLY TWO people, each exactly one head»: en una variante salió una cabeza suelta de
  más). El título se escribe en ese papel por código (`rosa_convivencia/portada.py`), con un 74 % del ancho del papel para
  no pisar las manos que lo sujetan.
- Al reutilizar gestos de Ana de otro vídeo, mirar que lleven el aguacate en el jersey (es_ana_jarras de la fibra NO lo lleva: no usarlo).
- Dos rótulos que dicen lo mismo («DHT: IGUAL», «PELO: IGUAL») van apilados y los dos a la vista hasta el corte; si uno sustituye al otro en <1 s no se lee.
- CONSULTA DE LA NUTRI: no repetir siempre el mismo plano (paciente a la izquierda, Ana a la derecha, mesa de frente). Cada vídeo, encuadres distintos en la consulta: general desde la esquina, por encima del hombro del paciente con Ana explicando, primer plano del paciente escuchando/asintiendo y primer plano suyo cuando habla (con su boca). Se piden con el maestro de la consulta y un primer plano del paciente como referencias para que sea siempre la misma persona.
- VOZ DE LA NUTRI (receta aprobada por Alejandro en «La creatina», usarla en TODOS los vídeos de la nutri):
  1. `python3 ../voz.py generar guion.txt voz/x_v1 --voz eZxqQzb5CuYo3Kl6EXfZ` (Sofía, multilingual v2 = acento de España).
     NUNCA `--modelo eleven_v3`: con v3 Sofía suena LATINA (rechazado).
  2. Acelerar un 6 % sin cambiar el tono: `ffmpeg -i voz/x_v1.mp3 -af atempo=1.06 voz/x_v2.mp3` y dividir entre 1.06
     los tiempos del json (`voz/x_v2.json`).
  3. Voces de los demás y ritmo con `voces_citas.py` (copiar el de nutri_creatina): parte de `x_v2` y deja pausas SOLO
     por puntuación (`tope`): tras punto/dos puntos 0,2 s, tras coma 0,1 s, sin puntuación 0,06 s (menos se come el
     final de las palabras). Recortarlas todas por igual (MAXP/DEJA de antes) dejaba puntos y medias frases con la misma
     pausa y paraba donde no tocaba («años | y», «sube | y»): «no hace las pausas donde tiene que hacerlas».
  4. Medir: ~4,4 palabras/s hablando, 0 pausas sin puntuación, LUFS de cada voz iguales; `comprobar` el texto (la
     transcripción larga a veces se equivoca: repetir el trozo dudoso con `comprobar audio desde hasta`).
- PORTADA CON CARTEL EN EL CENTRO (creatina): la IA no centra el cartel aunque se le pida. Se toma el dibujo bueno, se
  añade lienzo blanco por la derecha/arriba para que el cartel quede en el centro (9:16), se sube y se pide a Nano Banana
  «fill ONLY those white areas continuing the same room» (2 versiones: una dejó franja blanca). En `portada.py` el papel
  se busca como blanco PURO (la pared rosada se confundía) y `z = 1.25` acerca a los personajes.
- «Comer deprisa» (nutri sin paciente, todo en «tú»): el «tú» es un PROTAGONISTA GENÉRICO dibujado una vez (chico de camiseta
  mostaza en su comedor, `nutri_deprisa/crudo/m_1.png`) y todas sus escenas se piden con ese dibujo de referencia (mismo
  comedor y misma ropa). Las explicaciones del cuerpo como corte transparente (estómago-globo, intestino que manda un sobre
  al cerebro) y una metáfora que vuelve como remate (el caracol cartero de los «20 minutos» llega cuando el plato ya está
  vacío). La IA escribe onomatopeyas en inglés («burp», «BUTTER COOKIES»): repetir quitando las letras. Sonidos que no hay
  en la biblioteca (eructo, aspiradora): `search_sound_effects` + `download_sound_effect` de Higgsfield, y medir dónde
  empieza el sonido de verdad para adelantarlo (la aspiradora arranca a los 0,25 s).
  Revisión: los rótulos de una palabra al final de un plano corto se veían enteros < 0,9 s: `vel` 0,015 y 0,08 s antes en
  todos (en `R`), y si la idea sigue en el plano siguiente se repite allí con `t1` (AIRE, EL FRENO). Al pedir «quita X» la IA
  a veces deja X tenue y la mezcla por diferencias no lo quita: usar ese dibujo limpio como BASE y el otro como variante.
- PORTADA SIN CARTELES (2026-12-14, «Comer deprisa»: «no quiero carteles, el título integrado dentro de la imagen»): pedir a
  Nano Banana que DIBUJE el título dentro de la escena (texto corto en español entre comillas, en dos líneas, «Exactly this
  text, correct spelling, nothing else written»). Tres ideas a la vez: letras hechas del objeto del gag (espaguetis), rotulado
  en la pared y letras gordas de dibujo animado metidas en la acción (que se traga la aspiradora). Las tres salieron bien
  escritas; se eligió la de las letras en la acción, centrada, sin taparle la cara. `portada.py` solo recorta para centrar.
- 2026-12-15 («Dejar el Ozempic», nutri): Nano Banana 2 de Higgsfield fallaba SIEMPRE que llevaba imagen de referencia
  («Algo salió mal», también con imágenes recién subidas); sin referencia sí iba. Se hizo todo con `gpt_image_2_6` (2k, 9:16,
  `image_references`): mismo trazo que las escenas de la nutri y sus EDICIONES conservan el encuadre al píxel (cambia solo
  lo pedido, 5-25 %), así que `preparar.py` y las capas de boca funcionan igual. Si Nano Banana vuelve a fallar con
  referencias, usar ese modelo en lugar de esperar. Coste: 41 imágenes para 70 s.
- 2026-12-15 («Dejar el Ozempic»: «falta animación en algunas partes»): en la v1 la mitad de los planos tenían un solo
  dibujo (la panadería, la notaría, la cama, la bechamel, el huevo, la gráfica, el plan, la canela…). TODO plano necesita
  al menos un segundo dibujo, aunque dure 1,5 s: andar = mismo dibujo con la otra pierna delante alternando cada 0,35 s;
  remover = la cuchara al otro lado del cazo cada 0,25 s; agitar un bote; y si no, un cambio en la palabra fuerte (el
  humo crece en «huevo», el bocadillo se llena en «croquetas», suspira en «suspendido», levanta la vista en «nada»).
  Antes de entregar, listar los planos sin `cambios` ni `alterna` y hacerles su dibujo.
- 2026-12-15 («Compartir piso», chico rosa, 82 s, 60 imágenes con gpt_image_2_6): con la voz rápida del narrador casi todos los
  rótulos caen al final de la frase y no se leen antes del corte. `rosa_piso/plan.py` lo resuelve solo: alarga el `t1` de cada
  rótulo hasta que se vea entero ≥ 0,95 s y, si el corte llega antes, lo ARRASTRA al plano siguiente ya escrito (mismo `t0`,
  `arrastre: True`, sin «pop»); si ese plano estrena rótulo enseguida, la copia va arriba (y 330) para no pisarse («780 €» con
  «SIN INTERESES»). Higgsfield: `generate_image_batch` y `jobs_wait` admiten como mucho 12 trabajos por llamada. Una cabeza en
  penumbra o a contraluz no pasa el filtro «magenta» de `preparar.py`: darle la caja de la boca a mano en `BOCAS`. Las citas
  de varios compañeros en un mismo plano: una edición de boca por persona (`_wk1/2/3`) y `hablan` con cada uno.
- «Actividades» (chico rosa, 2026-12-16): 1) si un dibujo base sale con la boca del chico ya ABIERTA (y su edición «boca
  abierta» también), no se gasta otra imagen: se cierra la boca por código (óvalo del color de la cabeza + una línea corta,
  `crudo/es_banco_cerrada.png`) y el original abierto hace de capa de boca. 2) Una «variante» que la IA devuelve con OTRO
  encuadre (las cañas: el bar enfrente) no se mezcla con la base (salen fantasmas): va como plano propio. 3) En el plan,
  anclar con `T(palabra, n)`/`Hd` cada palabra que se repite («eso no cuenta» / «eso en el metro»): con la primera el
  plano saltó 50 s hacia delante. 4) Los rótulos sin `t1` siguen puestos en las copias de los golpes de zoom y tapan
  subtítulos de otro personaje: darles siempre `t1`. 5) Revelación de un personaje que se repite (Paco): cortes rápidos
  con zoom 1,9-2 sobre él en cada escena anterior, en la palabra que la nombra.
- «Actividades» v2 («no dice bien "a actividades"; el psicólogo está muy quieto; falta animación»): 1) una «a» delante de
  palabra que empieza por «a» se la come la voz: rehacer la frase con `<break time="0.12s" />` entre las dos, 3 tomas,
  quedarse con la de más energía en la «a» y recortar el silencio que deja a 0,1 s (`rosa_actividades/empalme_inicio.py`).
  2) Cada plano necesita movimiento de TODOS los que salen, no solo del narrador: el que escucha (psicólogo) con 3 gestos
  (escribe asintiendo, explica con la palma, duda con el boli) y el fondo de las escenas con gente (parejas de baile en
  otro paso, la pelota de pádel cruzando, páginas que pasan) alternando cada 0,45-0,6 s. Un dibujo de gesto de otra
  persona puede arrastrar cambios del narrador (la boca abierta): limitar la máscara a su lado (`SOLO_DERECHA`).
- «Actividades» v3: 1) el que ESCUCHA, sutil: 1-2 cambios suaves por frase (escribe, vuelve a mirar), nunca alternando
  cada medio segundo («se mueve demasiado»). 2) Mirar hacia DÓNDE mira cada cosa: el móvil con la pantalla hacia el
  público y la espalda hacia su cara no tiene sentido (redibujar: «screen facing him, we see the back of the phone, its
  light on his face»); «voy el último» = todos corren en la MISMA dirección, él detrás (de espaldas, tres cuartos). 3) Ojos
  ampliados en CADA dibujo: la IA a veces pinta dos pupilas por ojo (se borra la sobrante por código, `PARCHES`).
  4) Si Alejandro dice que falta un trozo de locución, comparar con lo que QUIERE decir, no solo con el guion escrito
  («en tres» → «en tres meses»): `voz.py rehacer` de esa frase y volver a pasar `voces_citas.py`.
- «Come mal» (nutri_delgado, 2026-12-16): un golpe de zoom que cae < 0,8 s después de un corte (la pierna en «mueve la
  pierna») se cambia por empezar ese plano YA acercado. `plan.py` repite solo en el plano siguiente los rótulos que no
  llegan a verse 0,9 s enteros antes del corte (bloque «rótulos que no llegan a leerse»): copiarlo en los próximos.
- «Come mal» v2 («le has hecho demasiado delgado»): «paciente delgado que quiere subir de peso» NO es un chico esquelético.
  Pedir «an ordinary slim young man of healthy weight, just on the thin side… not skinny, not lanky, not bony». Para
  arreglarlo sin perder las escenas: rehacer el maestro editándolo (solo el cuerpo), editar cada escena con ella + el
  maestro nuevo como 2.ª referencia («change ONLY his BODY BUILD to match the second image») y rehacer después sus
  gestos y bocas desde las escenas nuevas (los prompts anteriores se recuperan del registro de la sesión).
- «Come mal» v3 («el chico tiene una estética distinta a la del personaje principal y se anima poco»): los pacientes y
  demás gente de la nutri se dibujan con EL MISMO DISEÑO QUE ANA: cara redonda sencilla, ojos grandes redondos con
  pupila de punto (sin gafas), nariz mínima, trazo fino de lápiz y colores planos sin sombreado, cabeza algo grande.
  Pedirlo así en el maestro («EXACTLY the same simple cartoon style as the nutritionist…»), elegir el que no le pone gafas,
  y editar cada escena con el maestro de 2.ª referencia. Y por plano del paciente: 2-3 gestos en sus palabras (rascarse
  la nuca, encogerse en la báscula, jurar, morder con hilo de queso, silbar mirando al techo, leer la libreta…), no solo uno.
- 2026-12-16 («Come mal» v4: «los efectos de sonido me resultan repetitivos, mete otras cosas y quita los que se repiten»):
  el whoosh automático en CADA corte y el pop en CADA rótulo (76 efectos, 61 iguales) cansan. Ahora: aire solo en los
  golpes de zoom, pop solo en 2-3 cifras grandes (una vez por texto) y un sonido LITERAL distinto por acción que se ve
  (mordisco, alarma, bostezo, crujido de patatas, muelle de la pierna, pasos, platos, mancuerna, rasgón, aplauso, pitido
  de báscula), sacados de Epidemic con Higgsfield `search_sound_effects` + `download_sound_effect` y recortados con
  ffmpeg (`silenceremove` + `atrim` + fundido). ~30 efectos por minuto, casi ninguno repetido. Ritmo: pausas de la voz
  0,14 s tras punto y 0,07 tras coma (antes 0,2/0,1). Mirar los brazos también en las figuras DE ESPALDAS (en el espejo le
  faltaba uno) y que ningún rótulo tape cabezas, también las de un reflejo.
- 2026-12-17 («Microbiota», nutri): en el plan, una palabra que sale dos veces en el guion («cinco» en «setenta y cinco» y en
  «Cinco. Moverse») coloca el plano en la primera: mirar el listado de tiempos de `plan.py` y usar `H(palabra, n)`. Rótulos
  largos (más de ~14 letras) con `tam` ≤ 75 o se salen por los lados. Las ediciones de Higgsfield siguen dando gafas a la
  paciente aunque se pida quitarlas: si el pelo y la ropa ya la distinguen de Ana, se acepta. Coste: ~57 imágenes por 63 s.
- 2026-12-19 («Nochebuena», nutri: «en una cena familiar solo hay una mesa»): el maestro de la cena salía con Ana en una
  mesa delante y la familia en otra detrás. Una cena familiar = UNA SOLA mesa larga vista desde la cabecera, Ana en el
  extremo cerca de cámara y la familia a los dos lados de la MISMA mesa («There is only ONE table in the whole picture»).
  Revisar en el maestro que no haya dos mesas antes de hacer escenas, gestos y bocas.
  Y que Ana se siente CON ellos, no en la cabecera de espaldas a la familia («está de espaldas a todos, no tiene sentido»):
  mesa larga vista de frente, Ana en el centro del lado del fondo entre su madre y su tía, todos mirando a cámara o
  entre ellos; los planos cercanos de Ana son esa misma mesa más cerca, con la madre y la tía a los lados.
- «La regla y el baño» (nutri, «la locución está mal al comienzo»): la pregunta del gancho («¿Por qué con la regla vas tanto
  más al baño?») salía acelerada y cayendo de tono (-7 semitonos con `tono.py`), sin sonar a pregunta. El gancho se rehace
  aparte SIN atempo, con comas que marquen la frase («¿Por qué, con la regla, vas…?») y <break> entre frases, 4 tomas, y se
  elige la que más sube al final (`nutri_regla/empalme_intro.py`); `voces_citas.py` no recorta pausas antes de `intro_fin`.
  Si los planos usan anclas en segundos (`F(pal, desde)`), sumarles el desfase del gancho nuevo. Y «le falta animación»
  en el primer plano: una carrera necesita dos pasos alternando cada 0,17 s (mismo cuerpo, solo cambian las piernas) y
  un gesto en la palabra clave (cara de retortijón en «regla»).
  Segunda vuelta («la primera frase sigue mal locutada, igual hay que cambiar la frase»): Sofía (multilingual v2) baja el
  tono al final de las preguntas casi siempre (8 tomas, entre -8 y +0,6). Si el gancho es una pregunta y no suena bien,
  REESCRIBIRLO como afirmación («Si con la regla vas mucho más al baño, no es por lo que has comido. Es tu útero.»).
  «Se escuchan voces de fondo»: no eran palabras de la voz (transcrito entero) sino efectos con gente o respiraciones
  (aplauso de público, suspiro de otra persona, cubiertos de restaurante con murmullo). En la nutri, nada de efectos con
  voces humanas.
- «La regla» v4 («los clips del intestino son muy estáticos, no pasa nada; cuando dice inocente tiene que tocar el mazo
  siempre»): en una explicación anatómica cada frase necesita su VARIACIÓN que cuente lo que pasa: el contenido bajando
  (dos dibujos alternando 0,2 s), el órgano con carita agobiada en «mal», el agua saliendo por la pared (alternando 0,45 s),
  un despertador en «no le da tiempo». No alternar un dibujo con cara/objeto con otro sin él (parpadea). Y un gag que se
  repite (el juicio) repite su golpe en CADA ocasión: un dibujo de mazo abajo por acusado, en la palabra, con su sonido.
- «Tránsito» (nutri, estreñimiento): los planos de Ana de cerca con un alimento en la mano se hacen EDITANDO un mismo primer plano suyo
  (`es_ninguna` de nutri_regla) y todos comparten su boca abierta (`BOCAS` con la misma fuente y una caja alrededor de la boca): no hace
  falta pedir una boca por plano. La elipse de la capa tiene que tapar entera la sonrisa vieja (+60 px a lo ancho): si no, queda un punto
  negro junto a la boca abierta. Dos rótulos seguidos en el mismo sitio: el primero se quita 0,1 s antes de que empiece el segundo (si no,
  se pisan a medio escribir: «GR STILINA»).
- «Tránsito», «bacterias buenas que… está mal locutada»: la voz alargaba el «queeee» (0,4 s; en la alineación se ve una palabra corta
  que dura demasiado). Se rehízo la frase con `voz.py rehacer` sobre `x_v1` (3 tomas, comas «que, a algunas personas,» para que no lo
  arrastre) eligiendo la de palabras con duración normal, y luego atempo + `voces_citas.py` de nuevo. OJO: tras rehacer, la alineación
  puede quedar desplazada en la frase de DESPUÉS («mejor» de 0,9 s y el «No» siguiente marcado 0,2 s tarde) y el recorte de pausas se
  come la palabra real («Hace milagros»). Transcribir siempre el tramo rehecho y el siguiente; si falta una palabra, medir la energía y
  corregir `inicio`/`fin` en el json antes del recorte.
- Segunda vuelta del kéfir («locuta mal "a algunas personas" y "no hace milagros"»): las comas metidas para que no arrastrara el «que»
  sonaban raras. Lo que funcionó: rehacer JUNTAS las dos frases seguidas con el texto original (sin tocar la puntuación), 4 tomas,
  pasarlas por el mismo proceso (atempo + `voces_citas.py`) y mandar las muestras a Alejandro para que elija (eligió la D). No cambiar
  la puntuación del guion para «arreglar» la entonación.
- «Visibilidad» (chico rosa narrador + la jefa con la voz de la entrevistadora, 2026-12-29): 1) «la boca de la jefa falla»:
  su sonrisa cerrada era más ancha que la boca abierta de la edición y al hablar asomaban las comisuras viejas a los lados
  (`MAS` en `rosa_visibilidad/preparar.py`: elipse +70/+18 px para esa capa); y con una voz suave y seguida (Carolina) la
  energía casi no baja entre sílabas y la boca se quedaba abierta toda la frase: `"boca_max": 3` en el plan
  (`montar_vertical.py` corta en el valle más hondo todo tramo abierto de más de 4 fotogramas, repetidamente).
  2) Cambios de guion sobre la voz aprobada: frase cambiada con `voz.py rehacer` (la frase vieja tal cual está en la
  alineación, con «» y ¿?), frase quitada con `cortar.py` (recorta audio y json después de `voces_citas.py`). Tras cada
  rehacer, medir el arranque real de las palabras siguientes por energía: la alineación salía 0,14 s tarde y el recorte de
  pausas se comía «Me», «Le», «La», «A»; se corrige el json antes de `voces_citas.py`.
- «Ocho cosas» (nutri, 2026-12-30, 66 s, ~49 imágenes de Magnific Nano Banana 2.1): lista de 8 nutrientes contada con un
  contador en rótulos («1. PROTEÍNA» verde si lo tiene, «NO» rojo si no) y un gag literal por nutriente (órgano o
  alimento con carita) alternando con el paciente. 1) En los planos ANCHOS de la consulta la cabeza de Ana se mueve unos
  píxeles en cada edición: una boca de otro dibujo cae fuera de sitio. Pedir una boca por dibujo ancho donde ella habla
  (`es_*_k`) y buscarla en una caja solo alrededor de su cabeza. 2) Un dibujo del paciente con otra postura de brazos
  NO se mezcla como variante de otro (queda un brazo fantasma): va como base propia con su boca. 3) El gesto de sacar bíceps («¿voy bien?») salió con el brazo de la mesa todavía puesto (tres brazos): pedir «his LEFT arm LEAVES the table… the table is EMPTY» y usarlo como dibujo propio, no como variante. Pedir «hold a raw
  chicken while reading» le puso TRES manos (dos en el papel y una con el pollo): decir qué hace cada mano y «one hand
  on the paper, one hand on the chicken». 4) Los «NO» rojos no se arrastran al plano siguiente (`sigue=True`): en otro
  dibujo parecen decir otra cosa («5. CALCiO» + «NO»). 5) Objetos que aparecen uno a uno (cereal, legumbre, verdura,
  yogur): un solo dibujo con los cuatro + el mismo con la mesa vacía, y los intermedios por código separando la
  diferencia en componentes por columnas (sin gastar imágenes).
