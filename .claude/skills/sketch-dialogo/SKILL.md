---
name: sketch-dialogo
description: Hacer sketches verticales (9:16) de DIÁLOGO entre dos personajes de Alejandro (p. ej. Chico rosa + el agente inmobiliario), al estilo del vídeo de referencia del pasillo-habitación: un plano fijo de los dos mirándose casi todo el rato, con animación limitada por capas, primeros planos de reacción y clips de gag animados. Úsala cuando Alejandro pida un vídeo con dos personajes hablando, un sketch o una conversación. Es un formato DISTINTO del narrador a cámara (video-inventario) y de los shorts derivados (shorts-verticales).
---

# Sketch de diálogo entre dos personajes

Formato pedido por Alejandro tras ver un sketch de referencia (un agente inmobiliario enseña un pasillo como
«habitación», 49 s, vídeo generativo). Ejemplo terminado y aprobado: `herramientas/video/buhardilla/` («La buhardilla»,
Chico rosa + agente, 47 s, versión 7; las versiones viejas del plan están como `plan_v2…v5.py`).
Personajes con repertorio y voz: chico rosa (Aaron Abad `t9LRTh3y1ioN00e9wsNh`), agente (`public/personajes/agente/`,
Rafa `Zb72NBThGN2Rv3y1RSTT`), nutri, Alejandro (Daniel - Podcast). Si falta el otro personaje, se crea completo antes
(como el agente: posturas, inventario, caras; ~210 imágenes).

## Lo que funciona (copiado de la referencia y de 7 revisiones de Alejandro)
1. **Empieza ya en el sitio**: «Pues este es el piso». Nada de entradas ni puertas que haya que entender («Pasa,
   pasa» + ruido de puerta + él a gatas «no pasa a ningún sitio, no se entiende»).
2. **UN PLANO FIJO de los dos ~70 % del vídeo**, del que solo se sale para la reacción y los gags. Un dibujo nuevo por
   frase NO se entiende (v1: 21 cortes en 66 s, el agente diminuto en un plano y gigante en el siguiente).
3. En ese plano, **los dos GIRADOS EL UNO HACIA EL OTRO** (tres cuartos, el que enseña dirigiéndose al otro), de
   cuerpo entero y del mismo tamaño, en el decorado donde el chiste SE VE (él doblado bajo el techo). Mirando al frente
   «no es natural, no se entiende».
4. **Animación limitada**: dibujos quietos = «animación casi nula». Cada personaje tiene capas de gesto que se pegan
   sobre el plano fijo por separado (ver abajo). Pero **un gesto por frase, con sentido**: gestos al azar «gesticulan
   demasiado, movimientos sin sentido». El que ESCUCHA, QUIETO (solo parpadea; como mucho una reacción con motivo,
   p. ej. brazos cruzados tras «esto es un trastero»).
5. **Primer plano de reacción** del que se queja (cara de hartazgo, mirando hacia el otro), 2 veces, en la frase clave.
6. **Clips de gag ANIMADOS**, 2-4 por vídeo, ~3 s, en la frase que los cuenta (ducha sentado, cocina de rodillas,
   amigos apiñados, escalera llena de interesados). Se recrean con 2 dibujos que se alternan cada ~0,4 s (`alterna`:
   cae el agua, sale vapor, la gente se mueve) y un cambio en el remate («spa» = toalla y pepinos).
7. **Voces con ritmo de conversación**: pausas cortas (`--hueco 0.16`); si uno habla lento, `--tempo QUIEN=1.15`
   (sin cambiar el tono). **Las preguntas tienen que sonar a pregunta**: `--preguntas 4` (ver Voz).
8. **Subtítulos** en MAYÚSCULAS, 2-3 palabras, arriba, un color por personaje (agente amarillo [255,226,40], chico
   rosa [255,100,205]), que se van al acabar la frase (`cola` 0,2). Sin rótulos (tapan el subtítulo).
9. Remate final con imagen y ~2,4 s de cola (la escalera con 20 interesados agachados y murmullo).

## Pasos
1. **Guion** `guion.txt`: líneas «QUIEN: texto», 45-50 s, en situación desde la primera frase; preguntas del que se
   queja + respuestas absurdas del otro; remate con imagen. Visto bueno de Alejandro antes de gastar.
2. **Voz**: `python3 herramientas/video/dialogo.py guion.txt voz/x --hueco 0.16 --tempo AGENTE=1.15 --preguntas 4`.
   Cada frase con la anterior y la siguiente de contexto; guarda cada frase en `voz/x_frases/NN` (`--rehacer N` para
   una). El json lleva `quien` por palabra y `frases` con su inicio. Comprobar con `voz.py comprobar voz/x.mp3`: debe
   decir el texto exacto y escribir «¿…?» en las preguntas (si sale «Porque tengo…» sin interrogación, no suena a
   pregunta: rehacerla). `tono.py <mp3>` da la subida final en semitonos (≤ 0 afirmación, ≥ +3 pregunta clara).
3. **Dibujos (Magnific Nano Banana 2.1, 9:16)**, con la referencia de cada personaje:
   - decorado vacío (`loc_*`, 2 versiones) → **plano fijo** de los dos mirándose sobre él (2 versiones, elegir);
   - **gestos editando el plano fijo, sin mover la cabeza**: «Keep EVERYTHING exactly the same (room, the boy…, the
     agent's head and face in exactly the same place). Change ONLY the estate agent's free arm: …». Uno por cada
     frase que lo pida (presenta el piso, señala el techo, mano al pecho, dedo arriba, «no, no, no», señala abajo,
     brazos abiertos, la casita, el reloj; el chico: palmas arriba, señala el techo, brazos cruzados) + un PARPADEO de
     cada uno («Change ONLY the eyes…: closed for a blink») + los gestos que cambian la cabeza (chichón) con su boca;
   - bocas del plano fijo: una edición por personaje («Change ONLY the mouth of the bearded man…: open, talking…»);
   - primer plano del que reacciona en el mismo decorado (+ su boca);
   - clips de gag: dibujo con los dos dentro + 1 edición «a moment later…» para alternar (+ boca si habla alguien).
   - Coste real de la buhardilla v7: ~45 imágenes (≈3.000 créditos) sin contar el personaje nuevo.
4. **Capas**: `capas.py` (copiar de buhardilla y ajustar `BASE`): cada edición `cv_*` → RGBA de un solo personaje
   con solo lo que cambia. Reglas que salieron de los fallos:
   - la zona de cada personaje llega hasta donde empieza el otro (un margen alrededor de su cabeza le cortaba la mano);
   - al agente se le protege la cara con un ÓVALO ajustado (un rectángulo le cortaba el hombro al levantar el brazo);
     al chico NO (su brazo pegado a la cabeza quedaba cortado; si la cabeza no cambió, no entra en la capa igualmente);
   - descartar ediciones que giran el cuerpo entero (el metro) y revisar TODAS las capas a tamaño real pegadas sobre
     el plano fijo (hoja de recortes por personaje) antes de montar.
   Los gags y primeros planos se preparan con `preparar.py` (variantes que solo copian lo que cambia + bocas).
5. **Plan** `plan.py` (copiar de buhardilla): TODOS los tiempos salen de la voz (`L[i]` inicio de la frase i,
   `T(palabra, n)`), también los efectos (`efectos.json`), así que si se rehace la voz todo se recoloca solo.
   - `charla(t0, gestos)`: el plano fijo con `vivas` (solo `parpadeo` de cada uno; listas `habla`/`escucha` VACÍAS),
     `hablan` (la boca del que habla va encima de todo) y `gestos` [G(t0, t1, QUIEN, capa, boca)] — UN gesto por
     frase, desde su inicio hasta la frase siguiente; un gesto concreto no congela más de ~2 s (la casita solo en
     «mini loft», luego otro).
   - `gag(base, t0, otro, hasta)` y `esc('es_pprosa', …)` para los cortes; cortes y gestos 0,08 s antes de su palabra.
   - `subtitulos`: `{'y': 250, 'tam': 92, 'max': 3, 'contorno': 14, 'mayusculas': True, 'cola': 0.2, 'colores': …}`.
6. **Montar**: `python3 herramientas/shorts/montar_vertical.py plan.json salida.mp4` (antes `--frames …` en momentos
   clave), efectos suaves sin música (`herramientas/video/efectos.py`: whoosh en los cortes a gag, golpe, ding, agua,
   sartén, tictac, murmullo). **Revisar el vídeo ENTERO** con hojas a 3-4 fps y recortes ampliados (brazos cortados,
   manchas junto a hombros, subtítulos que pisan el plano siguiente, quién gesticula mientras escucha) antes de entregar.
7. **Portada** con carteles (`portada.py`: plano fijo de los dos + carteles blancos con borde negro, sombra y un poco
   girados; título arriba, remate en rojo abajo).

## Herramientas de este formato
- `herramientas/video/dialogo.py` (voces de diálogo: `--hueco`, `--tempo`, `--preguntas`, `--rehacer`).
- `herramientas/video/tono.py` (subida de tono al final de una frase).
- `herramientas/shorts/montar_vertical.py`: `hablan` (boca solo del que habla), `vivas` y `gestos` (capas por
  personaje), `alterna`, subtítulos con `colores`/`max`/`mayusculas`/`contorno`/`cola`.
- Descargas de Magnific sin gastar contexto: `creations_get` con 40+ ids (rellenar con ids viejos) para que la
  respuesta vaya a fichero y leerla con `herramientas/dl_magnific.py` (con 28 aún salía en línea).

## Lecciones del sketch de Tinder (`herramientas/video/tinder/`, chico rosa + Ana Cardo, v2)
- **La analogía no se fuerza**: la v1 llenaba la cita de jerga de entrevista de trabajo («¿indefinido o de prácticas?»,
  «punto débil», «referencias», «ya te llamaremos, el siguiente») y a Alejandro le pareció forzada. Mejor una situación
  normal con UN detalle absurdo (ella lo apunta todo en una carpeta) y preguntas que suenen a cita.
- **El remate es la respuesta a la pregunta que se devuelve**: él pregunta «¿Y tú qué buscas?» y ella, tras el
  interrogatorio, dice «No lo sé. Fluir.» (contradicción con lo que ha hecho). Después, 1,5 s de reacción en silencio.
- Capas: gestos que cambian la cara (gafas, mirar el papel, sonrisa final) llevan la cara ENTERA del dibujo nuevo
  (copiada por bloques quedaba un ojo partido) y su propia boca (`G(..., boca=...)`); en los gestos de brazos del chico
  solo se copia la piel y su contorno (la IA redibujaba la camiseta sin la montaña).
- Revisión de la v2 (Alejandro): «¿Perdona?» suelto no sonaba a pregunta (aunque el tono subiera) → mejor una pregunta
  con contenido que repite lo absurdo («¿Cómo que hipoteca?»). El remate NO termina en un primer plano con zoom (no
  tenía sentido): se queda en el plano fijo y el que encaja el golpe MIRA A CÁMARA, serio (`cv_r_camara`).
- Revisar en cada gesto que los objetos no cambien (la carpeta salía del revés con el boli), restos raros en los
  primeros planos, que la cara del gag cuadre con lo que se dice (vergüenza solo en «tu madre no cuenta», no mientras
  él presume) y que los planos de gag no pisen la frase siguiente: `dialogo.py --pausa N=0.7` deja respirar el gag.
  Subtítulos con `cola` 0,05 para que no pasen al plano siguiente.
- 2026-11-24 (microloft, «no se le mueven bien las bocas»): si el dibujo base ya tiene la BOCA ABIERTA (sonrisa de
  vendedor con dientes), la capa de «boca hablando» apenas cambia y parece que no habla. La base del plano fijo y de
  cada gag tiene que tener la boca CERRADA de quien habla: pedir una edición «closed-lips smile» y usarla de base
  (solo su zona de boca/cabeza, para no mover nada más); el parpadeo de ese personaje se recorta a los ojos (su dibujo
  trae la boca vieja). Revisar las bocas con recortes de la cara a 15 fps mientras habla cada uno.
- Revisión del microloft v3: comprobar por código que NINGÚN encuadre (planos, golpes de zoom, primeros planos) enseña
  el marco blanco que traen los dibujos de Magnific (unos 40-70 px por cada lado): con zoom z, el centro tiene que caer
  dentro del contenido menos medio encuadre. El plano fijo con cy 0,56 enseñaba una franja blanca abajo todo el vídeo.
  Y transcribir cada frase: «tienes respiradero» salía «tiene» (rehacer con `--rehacer N`; si la nueva toma sale peor,
  recuperar la anterior desde una copia de `voz/x_frases`).

## Con Higgsfield (ejemplo `herramientas/video/veterano/`, «El veterano», 2026-11-25)
- Nano Banana 2 en Higgsfield (`nano_banana_2`, 2k, 9:16) cuesta 2 créditos por imagen: se pueden pedir 2-3 versiones de
  todo. Referencias: subir con `media_upload` + curl PUT + `media_confirm`; luego los `job_id` de imágenes ya hechas
  sirven directamente como referencia (`medias: [{value: job_id, role: image_references}]`). `generate_image_batch`
  lanza 12 ediciones a la vez; `jobs_wait` y `dl.py` (sirve con cualquier URL).
- Personaje nuevo: 4 propuestas de hoja de personaje con el chico y un plano de un sketch anterior como referencias de
  estilo («NOT magenta, he is not the boy»), se elige una y su job_id es su referencia para todo lo demás.
- ¡IMPORTANTE! Las ediciones de Nano Banana en Higgsfield salen AMPLIADAS ~1,1 % respecto al dibujo base: pegadas como
  capas, los cuerpos «se parten, se salen de la forma». Medir la afín base→edición (correlación por parches) y usar
  como BASE el plano fijo transformado igual (`crudo/mf_2_alin.png`); las capas pasan del 20 % al 2-3 %.
  Lo mismo en los planos sueltos (`alineada()` en `preparar.py` lleva cada edición al marco de su dibujo). Y si el
  dibujo de un personaje que habla ya tiene la BOCA ABIERTA (Paco), pedir antes su versión cerrada para la base.
- (antes) Las ediciones de Nano Banana en Higgsfield DESPLAZAN un poco a todo el personaje: las capas de gesto salen grandes
  (cuerpo entero); recortarlas por debajo de lo que redibuja (el panel de números de la pared) y proteger cabezas.
  La boca del veterano (bigote) cambiaba también los ojos: capa de boca solo por debajo de las gafas.
- «Todos se levantan»: EDITANDO el plano sentados la IA los deja sentados; hay que pedirlo como dibujo nuevo con el
  plano como referencia de sitio. Apagón: edición «all lights switched off… only the eyes glow».
- Megafonía: voz formal + filtro de altavoz (`highpass 350, lowpass 3400, aecho`) solo en sus frases; `nivelar.py`
  iguala cada frase (cada voz de ElevenLabs sale a un nivel distinto: los avisos finales quedaban a −28 LUFS).
- **Frases cortadas** («Jornada de reflexión»): ElevenLabs a veces entrega la frase con la última sílaba a medias (el
  audio acaba en plena vocal: «colocar», «¿…todo esto?»). `dialogo.py` ya lo evita (`voz_entera`: añade «...» a las
  afirmaciones y repite la toma si acaba en pleno sonido; a las preguntas NO se les ponen puntos, les quitan la subida).
  Comprobar siempre la cola de cada frase (energía de los últimos 40 ms) y acortar las pausas de más de 0,3 s dentro de
  las frases (`nivelar.py` de reflexion). Si una buena pregunta viene cortada, se puede alargar su última vocal
  repitiendo un periodo con fundido (0,09 s).
- **Dibujo de un personaje mirando a otro**: comprobar que cabeza y cuerpo miran hacia el mismo lado (salió el chico de
  espaldas con la cabeza de perfil: «está girado raro»). La camiseta de montaña va DELANTE: de espaldas, lisa.

- **Al rehacer un plano que ya tenía capas** (boca, gestos): recalcular las capas sobre el dibujo nuevo y limitar la
  caja de la boca a la cara de quien habla (la caja antigua cogía la cabeza vieja del otro y la pegaba encima). Al
  rellenar los bordes negros que deja la alineación, borde = filas/columnas CASI ENTERAS negras (con «casi ninguna
  negra» se tomaban por borde las filas con trazos y se emborronaba media imagen). Mirar el dibujo final ENTERO.
- «El banco» (2026-12-01): revisar las MANOS también en los primeros planos de remate (el señor con las llaves tenía dos
  manos en el bastón y otra con las llaves) y en las ediciones «levanta X como un trofeo» (queda la mano que lo recibía:
  pedir «the clerk has let go… exactly two arms» ). Ningún efecto con música encima de una frase (la musiquilla retro
  pisaba «pagaba en pesetas»: «el audio entra mal»). Los textos que la IA pone en inglés en carteles/sellos se cambian
  por código al castellano (PAID → VENDIDO).
- «El banco» («no está bien sincronizado»): al rehacer una frase de voz, el audio igualado y su JSON de tiempos tienen que
  salir JUNTOS del mismo paso (`igualar.py` copia `bc_v0.json` → `bc.json`); si no, el vídeo usa los tiempos viejos y todo
  lo de después de la frase va desfasado. Comprobar con `voz.py comprobar entrega.mp4 t0 t1` en los tramos tocados.

## «La entrevista» (2026-12-10, chico rosa + entrevistadora de RR. HH., `herramientas/video/entrevista/`)
- Personaje nuevo hecho entero en Higgsfield (`public/personajes/entrevistadora/`, ~178 imágenes): si lleva ropa BLANCA
  (blusa), NO pasar `huecos_secundario` a las posturas (le borraba la blusa y los papeles) y usar
  `inventario_secundario.py … --cabezon --ropa_blanca` (los cuerpos con calendario, gráfica o cartel van en `CON_BLANCO`).
  Las capas de complementos pueden arrastrar pelo movido (la bombilla): quedarse solo con la pieza.
- Los job_id de otra cuenta/espacio de Higgsfield NO sirven de referencia (404 «Medio de entrada no encontrado»): subir la
  referencia del chico (`public/personajes/chico-magenta/referencia.jpg`) y un plano de estilo con `media_upload`.
- VOZ DE LA ENTREVISTADORA: Carolina Ruiz (`h2cd3gvcqTp3m65Dysk7`). Azu M (`4v1uoUi065MedHZMinXC`) se descartó por «muy
  artificial» (salía a −38 LUFS y al subirla y limpiarla con `afftdn` sonaba peor). Para elegir voz: muestras de 4-5 voces
  de España (`creative_list_voices`, accent peninsular, conversational) diciendo 2-3 frases del personaje y que Alejandro
  elija; preferir las «natural/casual» a las «professional/calm». Comprobar cada frase con `voz.py comprobar`: Carolina
  a veces tartamudea («p-por») o mete un «eh» que no está en el guion → `--rehacer N` hasta que salga limpia.
- GESTOS «muy repetitivos» (v1: el mismo brazo extendido hacia él en casi todas las frases, dedo ×3, presenta ×3): un
  gesto DISTINTO por idea y que cambie de tipo, no solo de ángulo: mano al pecho («tu perfil nos encaja»), lee la carpeta
  (las cifras), mano arriba entusiasta («más incentivos»), palma abierta tranquilizadora, gesto de quitar importancia
  («flexibles»), barrido hacia arriba («en crecimiento»), manos juntas sobre la carpeta («eso sí…»). En frases largas,
  2-3 gestos encadenados en sus palabras. El que escucha solo cambia con motivo (barbilla escéptica en «eso sí»).
  Si la IA cambia algo del cuerpo al editar (la blusa salió beige en un gesto) se quita esa zona de la capa en `capas.py`.
- PORTADA con el título en el centro (la entrevista): un dibujo nuevo con la entrevistadora enseñando un cartel en blanco y el
  chico escéptico; el título se escribe por código en el papel (`entrevista/portada.py`). La IA no cierra el encuadre aunque
  se le pida (4 intentos salieron iguales) y el cartel quedaba a la derecha: se amplió el dibujo con `outpaint_image` (dos
  veces: 4:5 y luego 9:16, que añade suelo y techo) y se recorta lo más ancho posible con el cartel justo en el centro.
- Un plano de menos de ~0,5 s parpadea: si una palabra suelta («Sí,») dura tan poco, el corte va al plano siguiente.
- La cara de un personaje con melena: medir el centro de la CARA a mano (el centro del pelo queda descentrado y el
  óvalo cortaba un ojo en el parpadeo y media boca en los gestos).
- Capas y variantes: borrar siempre 40-60 px de borde de la máscara (la alineación deja rayas negras abajo y a la
  izquierda) y los planos sueltos a zoom 1,02 (los dibujos 1536×2752 son un pelín más estrechos que 9:16).
- Estructura que funcionó (46 s): plano fijo sentados frente a frente; gags de 2-3 s en la respuesta absurda (dardos de
  dirección, escalera hacia el objetivo, oficina de noche, calendario con los trimestres tachados, frutero de plátanos);
  primer plano del chico en «Ya.», «(asiente despacio)» con dos dibujos alternos y «¿Fruta?»; comillas con los dedos
  en «oficialmente»; remate: vuelta al plano fijo y él mira a cámara 2 s.

## Lecciones de «La cena de empresa» (`herramientas/video/cena/`)
- Con más gente en el plano fijo (compañeros de mesa), sus gestos van como un tercer personaje en `VIVAS`
  (`'COMP'` sin parpadeo) y su zona en `capas.py` excluye la cabeza del chico; a los gestos del jefe se les quitan
  las cabezas de los compañeros (círculos medidos a mano) para que la IA no cuele caras redibujadas.
- Mirar en cada gesto que la mano ANTERIOR desaparezca y CONTAR manos y objetos (copas) en una hoja ampliada de
  todas las capas: `cv_j_pulgar` y `cv_j_vosotros` salían con tres manos y `cv_j_senala` con dos copas (Alejandro lo
  vio). Al pedir el gesto: «his hand holding the glass EXACTLY as it is… change ONLY his OTHER arm… ONLY ONE glass».
- Los gestos de un grupo: nombrar a TODOS en la petición (la chica de la coleta no aplaudía) y, como manos de piel
  sobre pared clara dan poco contraste, su capa usa umbral 25 y manchas desde 400 px.
- Al pedir una variante de un gag con el chico dentro, insistir en «EXACTLY one magenta character»: la roca
  salió con dos chicos rosas.
- Una frase que se dice «en voz baja» se iguala 4 dB por debajo (`igualar.py`).

## Lecciones de «Media jornada» (`herramientas/video/contrato/`, 2026-12-22, hecho en Magnific: Higgsfield sin créditos)
- Reutiliza el plano fijo, las capas de gesto y el primer plano de «La entrevista»: solo se dibujan los gags (9 imágenes).
- «Tiene fallos, revísalo entero»: 1) al pedir «deja de teclear y apoya la mano» la IA dibujó un brazo que salía del
  hombro contrario y cruzaba el cuerpo: para una reacción, cambiar SOLO los ojos y dejar las manos como estaban;
  2) en un gag con tres personas, la mano con la que él decía adiós quedaba encima de la entrevistadora y parecía suya:
  pedir «nobody overlaps anybody» y el saludo con la mano bien alta; 3) la segunda imagen donde alguien SE VA no se pega
  como variante (copiando solo lo que cambia quedaba su sombra flotando): se usa la imagen entera; 4) los relojes tienen
  que marcar la hora que dice el chiste (20 h a la semana = sale a la una, no a las dos).
- «El final es algo abrupto» y luego «el clip final sigue entrando raro»: 1) no cortar a un gag EN MEDIO de la frase del
  remate; 2) NO volver del gag al plano fijo si el gag es la MISMA sala con otro encuadre (parece un salto de imagen) o
  si en el gag él se ha ido (vuelve a estar sentado). Lo que funcionó: la frase entera en el plano fijo, él mira a cámara
  SIN cortar (capa `r_camara`, ~1,6 s), y el gag como cierre (2 dibujos) con fundido a negro de 0,7 s (imagen y sonido,
  ffmpeg `fade`/`afade` sobre el vídeo con efectos).
- «Colaboradores» (fisio, 2026-12-26: «dice raro "colaboradores", alguna locución de ella se corta, revisa todo»): 1) la «s»
  final es floja y `dialogo.py` cortaba a 0,12 s de la última palabra («colaboradore-»): ahora `--cola 0.25` (usar siempre).
  2) ElevenLabs entrega a veces la frase con el audio cortado en plena vocal («la recepción…», «las sesiones»): medir la
  energía del final de CADA frase (último 40 ms / pico < 0,1) y transcribir cada una; las afirmaciones cortas («Doce euros.»)
  pueden salir como pregunta (la transcripción pone «¿…?»). `fisio/tomas.py 1,3,5 4` hace 4 tomas de cada frase y las mide
  (cola, tono, texto) para elegir. Antes de entregar: `voz.py comprobar` del vídeo final debe dar el texto EXACTO, sin «-».
- Mismo plano fijo en OTRO sitio sin rehacer gestos: editar el plano fijo cambiando SOLO la decoración («keep the two people…
  pixel for pixel… nothing new behind them below shoulder height»), alinearlo y pegar la decoración nueva sobre el plano
  viejo (los personajes quedan al píxel): todas las capas `cv_*` sirven tal cual. Borrar a mano los restos del sitio viejo
  que queden entre las cabezas (ventana).
- «Sigue fallando» (Colaboradores v3): ElevenLabs entrega a menudo el audio empezando YA en la primera sílaba (se comía
  «Ci-» de «Cincuenta», el «Ah», la «D» de «Doce»). `dialogo.py --previo` pide cada frase con `<break time="0.4s" />`
  delante (con «...» delante la voz metía muletillas: «Mmm», «Eh», «Pues…»), y el final ya no se alarga hasta un golpe o
  respiración suelta posterior (dejaba un chasquido). `fisio/elegir.py` rehace cada frase hasta 5 tomas y se queda la que
  dice el texto exacto, empieza y acaba limpia y tiene el tono correcto. Usar SIEMPRE:
  `dialogo.py guion.txt voz/x --hueco 0.06 --cola 0.25 --previo` y revisar por frase: energía en los 30 ms del principio y
  del final (≈0 %), transcripción de cada tramo del montaje y golpes sueltos.

## «El hijo del casero» (2026-12-30, `herramientas/video/piso/`)
- Personajes nuevos en 3 pasos baratos: 4 propuestas de cuerpo entero con la referencia de la entrevistadora (mismo trazo),
  elige Alejandro, y la elegida es la referencia de todos los planos (`public/personajes/marta`, `public/personajes/hijo_casero`).
  Voces: 4 muestras por personaje con sus frases reales (Marta = Sara Martín, chaval = David Martín).
- Un tercero que ENTRA en el plano fijo: pedirlo «in the FOREGROUND… BIG, his head higher than the seated people» (la
  primera vez salió diminuto al fondo de la cocina). Aun así tapa a uno de los sentados: después de su entrada, el resto
  del diálogo va en primeros planos (plano/contraplano) y el plano con él solo para enseñarle («Diecinueve años»).
- «(en voz baja)»: la frase se baja 6 dB en `voz/pi.mp3` tras `dialogo.py` (multilingual v2 no susurra).
- Coste: 37 imágenes de Magnific (≈2.400 créditos) para 31 s, con los dos personajes nuevos incluidos.
- v2 («la voz de ella demasiado enérgica y poco conversacional; la entrada del chico no me convence»): voz de Marta = Silvia
  Anguera (adulta, limpia, de conversación), elegida entre 5 muestras de voces «calm/relaxed». ENTRADA de un personaje: un
  plano propio desde el sofá hacia la puerta, los dos de espaldas (pedir el sofá «seen FROM BEHIND, only its back»: la IA
  lo dibujó de frente con ellos de espaldas), puerta cerrada → cambio a puerta abierta con él en el marco mirando el
  móvil, con sonido de puerta y pasos y 1,4 s de pausa en la voz para que se vea. Nada de que aparezca de golpe junto al sofá.
- v3 («a veces habla la chica y no mueve la boca; al aparecer el chico desaparecen ellos; dice chicas y es chicos»):
  1) Comprobación AUTOMÁTICA antes de montar (está en la revisión de `piso`): por cada palabra, el dibujo que se ve en ese
     instante debe tener `hablan` para quien la dice; si no, o el plano no enseña su cara (detalle, pantalla) o se le hace
     boca. Cuenta también el cambio de dibujo dentro del plano (el bostezo del laboratorio caía en «doctorado») y los planos
     de recuerdo con ella dentro (la foto): se quitan o se les pone boca. Con 3 personas en un dibujo, la capa de boca se
     busca contra el dibujo del que se editó (`REF` en preparar.py), si no, sale la boca de otro.
  2) La ENTRADA de un tercero: plano ancho de frente con los dos en el sofá y la puerta del piso AL FONDO entre ellos; puerta
     cerrada → abierta con él en el marco, los dos giran la cabeza, y él dice su primera palabra ahí (con boca). Desde
     detrás del sofá se veían solo dos cogotes («desaparecen ellos»).
  3) Leer el guion con atención a quién se dirige cada frase: «Chicas» a un chico y una chica = «Chicos» (`--rehacer`).
