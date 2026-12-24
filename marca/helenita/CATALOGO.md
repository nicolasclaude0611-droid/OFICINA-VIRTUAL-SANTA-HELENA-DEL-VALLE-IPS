# Catálogo de Helenita

> Lo mantiene el **Agente Helenita**. Antes de pedir o generar algo nuevo, revisa aquí si ya existe.
> "Web" = repositorio público `nicolasclaude0611-droid/santa-helena` (rama `main`).

## Animaciones (todas sin fondo, se repiten sin corte, 5 s)
Cada una tiene en la web: `media/helenita/<nombre>.webm` (transparente), `<nombre>-stack.mp4` (Safari/iPhone)
y `<nombre>.png` (primer cuadro). El PNG también está en esta oficina, en `marca/img/helenita/`.
Original en verde: `helenita/fuentes/<nombre>-verde.mp4` (web).

| Nombre | Qué hace | Uso sugerido |
|---|---|---|
| `saludar` | Saluda con la mano derecha, sonríe | Inicio, bienvenida, presentaciones |
| `reposo` | Respira, parpadea, sonríe (quieta) | Espera, fondo de cualquier pieza |
| `hablar` | Habla y explica con la mano abierta | Explicaciones, consejos, guías |
| `pensar` | Se toca el mentón, piensa y sonríe | Preguntas frecuentes, "¿sabía que…?" |
| `senalar` | Señala hacia la derecha de la pantalla | Indicar un botón, texto o dato a la derecha |
| `pulgar` | Pulgar arriba, guiña el ojo | Confirmaciones, cierres, "¡listo!" |

Variantes:
- **Navidad (prueba, sin publicar):** `saludar` con gorro, en `media/helenita/navidad/` (web).
- **Navidad · corazón con gorro** (2026-11-26, para el post y la historia de la Vacunatón Navideña del 12-dic; pedido de Copies Redes, autorizado por Nicolas; 0 créditos, hecho con `gorro.py`): `marca/helenita/animaciones/navidad/corazon.webm` (transparente), `corazon-stack.mp4` (Safari/iPhone), `corazon.png` (primer cuadro) y `corazon-cuadro.png` (imagen fija haciendo el corazón, para el post). Revisado cuadro por cuadro: el gorro sigue la cabeza sin tapar el rostro. Rehecho el 26-nov siguiendo la referencia aprobada por Nicolas (`marca/helenita/referencias/gorro-navidad/`): centrado en la cabeza, ala curvada del ancho de la cabeza, borde justo sobre el flequillo con las cejas visibles, sombra suave y color armonizado (`gorro.py`: ALA_CENTRO (368, 77), ALA_ANCHO 168, ALA_GIRO 0, ALA_CURVA 18; aplica también a futuros usos). Helenita queda un poco más pequeña en el cuadro (87 %) para que quepa el gorro. Herramienta:
  `marca/helenita/tools/gorro.py`. El dueño avisará cuándo aplicarlo a las 6 y programarlo para diciembre.

**Para que Helenita señale algo** (decisión de Nicolas, 19-nov): usar `senalar` (hacia la derecha de la pantalla),
`senalar-izquierda` (hacia la izquierda) o `invitar`, y acomodar a Helenita en la pantalla para que apunte a lo que
se quiere mostrar. No se generan direcciones nuevas (arriba, abajo, diagonales) salvo que un video lo necesite de
verdad: cada una cuesta ~2.100 créditos y se pide a Nicolas.

Imagen base en verde para generar nuevas: `helenita/fuentes/helenita-base-verde.png` (web).
Referencias de apariencia: `marca/img/helenita/helenita-referencia.jpg` (cuerpo) y `helenita-closeup.jpg` (rostro).

## Voces (Valeria - Friendly Woman, `eleven_v4`)
En la web, `media/voz/`:

| Archivo | Texto exacto |
|---|---|
| `saludo.mp3` | «¡Hola! Soy Helenita. Con gusto le acompaño a agendar su cita.» |
| `paso1.mp3` | «Para comenzar, elija la sede donde desea ser atendido.» |
| `paso2.mp3` | «Muy bien. Ahora, elija el servicio que necesita.» |
| `paso3.mp3` | «Por último, escriba los datos del paciente.» |
| `listo.mp3` | «¡Listo! Su mensaje ya está en WhatsApp. Solo debe enviarlo.» |

## Piezas hechas con Helenita
- `entregas/editor-video/2026-10-30-prueba-helenita-logo.mp4` (rama `agente/editor-video`): video de prueba de
  10 s presentando el logo (saludar, señalar, pulgar), sin voz.
- `entregas/editor-video/2026-10-31-comercial-helenita-estrena-casa.mp4` (rama `agente/editor-video`): comercial
  interno de la web nueva, 88 s, 16:9, para directivos. Usa saludar, pensar, sorpresa, celebrar, corazón, pulgar,
  boca-v3, boca-v8 y las voces v1–v8 de `voces/comercial-web/`. **Pendiente de aprobación del dueño.**
- `entregas/editor-video/2026-11-12-reel-tutorial-1-recorrido.mp4`, `-2-pedir-cita.mp4` y `-3-pqrs.mp4` (rama
  `agente/editor-video`): 3 reels tutorial verticales de la página nueva. Usan las voces `tutorial-pagina/` (tut-r1,
  r2, r3), `paso1`, `paso2`, `paso3` y `listo`, y las animaciones saludar, hablar, invitar, senalar, pensar, pulgar,
  reposo y empatia. **Aprobados por Nicolas (12-nov).**

## Nuevas (agregadas por el Agente Helenita)
_Formato: fecha · archivo · qué hace o texto exacto · créditos gastados · para qué pieza/agente._

Animaciones nuevas en esta oficina: `marca/helenita/animaciones/<nombre>.webm` (transparente), `<nombre>-stack.mp4`
(Safari/iPhone) y `<nombre>.png` (primer cuadro). Cuadro suelto con la expresión en su punto máximo (PNG
transparente, para imágenes fijas): `marca/helenita/animaciones/cuadros/<nombre>-cuadro.png`. Originales en verde:
`entregas/helenita/2026-10-30-expresiones/verde/<nombre>-verde.mp4` (rama `agente/helenita`).
Todas duran 5 s, empiezan y terminan en la pose neutra (se repiten sin corte y se pueden encadenar).

| Fecha | Nombre | Qué hace | Uso sugerido | Créditos | Pedido por |
|---|---|---|---|---|---|
| 2026-10-30 | `celebrar` | Levanta los dos brazos, muy contenta | Logros, buenas noticias, aniversario | 2.121 | JARVIS (biblioteca) |
| 2026-10-30 | `empatia` | Mano en el pecho, sonrisa suave | Mensajes de cuidado, condolencias, salud mental | 2.121 | JARVIS (biblioteca) |
| 2026-10-30 | `sorpresa` | Ojos grandes, manos en las mejillas (sorpresa alegre) | «¿Sabía que…?», novedades, datos curiosos | 2.121 | JARVIS (biblioteca) |
| 2026-10-30 | `invitar` | Abre el brazo hacia la derecha de la pantalla, gesto de «pase» | Invitar a agendar, presentar una sede o servicio a la derecha | 2.121 | JARVIS (biblioteca) |
| 2026-10-30 | `corazon` | Corazón con las manos frente al pecho | Gracias, Día de la madre, amor y amistad, cierres | 2.121 | JARVIS (biblioteca) |
| 2026-10-30 | `senalar-izquierda` | Señala hacia la izquierda de la pantalla (espejo de `senalar`) | Indicar algo a la izquierda | 0 (volteo con ffmpeg) | JARVIS (biblioteca) |

Nota `senalar-izquierda`: al ser un espejo, el logo del pecho queda al otro lado y con las letras al revés (a
tamaño web casi no se nota). Aprobado así por el dueño. No usarla en primer plano grande.

### Comercial «Helenita estrena casa» (2026-10-31, pedido del Agente Editor de Video, aprobado por el dueño)
**Voces** (Valeria, `eleven_v4`, 1 toma c/u, silencios recortados y -16 LUFS) en `marca/helenita/voces/comercial-web/`.
Originales sin procesar: `entregas/helenita/2026-10-31-comercial-web/voces/original/`. Total: 919 créditos.

| Archivo | Texto exacto (en la voz se escribe «Elenita») | Duración |
|---|---|---|
| `v1.mp3` | «Aquí adentro todo está quieto. Letra pequeña, espacios vacíos, números que cuesta encontrar. Yo quiero ayudar a nuestros pacientes… pero así no me puedo mover.» (baja, triste) | 11,0 s |
| `v2.mp3` | «Necesito salir de aquí.» (decidida) | 1,8 s |
| `v3.mp3` | «¡Por fin! ¿La escucharon? ¡Esa soy yo! Hola, soy Helenita. En mi nuevo hogar ya puedo hablar con nuestros pacientes.» | 7,9 s |
| `v4.mp3` | «Y acompaño a cada paciente, paso a paso, hasta pedir su cita.» | 4,5 s |
| `v5.mp3` | «Todo es claro, se ve bien en el celular y los servicios están ordenados por áreas.» | 5,2 s |
| `v6.mp3` | «Hay noticias y consejos de salud, las tres sedes con su mapa, preguntas frecuentes y un formulario de PQRS que deja el correo listo para enviar.» | 9,6 s |
| `v7.mp3` | «Ya no soy una imagen quieta. Hablo, saludo, pienso y celebro: en la web, en redes y en videos como este.» | 7,9 s |
| `v8.mp3` | «Una casa nueva, a la altura de veinte años cuidando a las familias del Cesar y La Guajira. ¡La salud, nuestro compromiso!» (rehecha el 31-oct: en la voz se escribe «Cesár» para que diga Ce-SAR, el departamento; 137 créditos) | 7,8 s |

**Helenita hablando con boca sincronizada** (OmniHuman 1.5, 1080p, desde la imagen base en verde) en
`marca/helenita/animaciones/comercial-web/`: `boca-v3` (sorpresa y emoción, 8,2 s, 7.834 créditos) y `boca-v8`
(cálida, 8,0 s, 7.679 créditos). Por cada una: `-verde.mp4` (con voz), `.webm` (transparente, sin audio),
`-stack.mp4` (Safari/iPhone), `.png` y `-audio.mp3` (la voz exacta con la que se sincronizó la boca).
No se repiten en bucle: son tomas únicas para ese texto. En `boca-v8` la voz se cambió por la corregida («Cesar»), ajustada gratis
tramo por tramo a los tiempos de la boca original (diferencias de centésimas; el tramo «¡La salud,» quedó 11 % más lento).

### Reels tutorial de la página nueva (2026-11-12, pedido del Agente Copies Redes, aprobado por Nicolas)
Voces (Valeria, `eleven_v4`, 1 toma c/u, silencios recortados, -16 LUFS) en `marca/helenita/voces/tutorial-pagina/`. **Helenita no dice «PQRS»** en estos reels: Nicolas pidió decir «peticiones, quejas o reclamos». Las 3 frases que la nombraban se rehicieron (primero con «pecuerreése», +189 créditos; luego sin sigla, +236). Total de este pedido: 1.475 créditos. Ninguna dice «Soy Helenita». Originales: `entregas/helenita/2026-11-12-voces-tutorial-pagina/original/`.
El reel 2 reutiliza además `paso1`, `paso2`, `paso3` y `listo` de la web.

| Archivo | Texto | Duración |
|---|---|---|
| `tut-r1-e1.mp3` | «¡Hola! Le muestro cómo usar la página nueva de Santa Helena del Valle IPS.» | 5.0 s |
| `tut-r1-e2.mp3` | «Arriba está el menú: servicios, sedes, preguntas frecuentes y peticiones, quejas o reclamos.» | 7.3 s |
| `tut-r1-e3.mp3` | «Para pedir una cita, toque Agendar cita.» | 3.2 s |
| `tut-r1-e4.mp3` | «En Servicios elija un área y vea lo que ofrecemos.» | 3.5 s |
| `tut-r1-e5.mp3` | «En Sedes encontrará el mapa, las direcciones, los horarios y cómo llegar.» | 5.0 s |
| `tut-r1-e6.mp3` | «Y aquí puede enviarnos sus peticiones, quejas o reclamos, y también sugerencias o felicitaciones.» | 6.5 s |
| `tut-r1-e7.mp3` | «Si necesita ayuda, toque mi carita abajo.» | 2.9 s |
| `tut-r2-e1.mp3` | «¡Hola! Hoy le muestro cómo pedir su cita.» | 2.8 s |
| `tut-r2-e2.mp3` | «Toque el botón Agendar cita.» | 2.1 s |
| `tut-r2-e6.mp3` | «Acepte la autorización y toque Pedir esta cita.» | 3.7 s |
| `tut-r2-e8.mp3` | «Nuestro equipo le confirmará la fecha y la hora por WhatsApp.» | 3.2 s |
| `tut-r3-e1.mp3` | «¡Hola! Hoy le muestro cómo enviar una petición, queja o sugerencia.» | 4.6 s |
| `tut-r3-e2.mp3` | «Toque Peticiones, quejas o reclamos en el menú.» | 3.2 s |
| `tut-r3-e3.mp3` | «Elija el tipo de solicitud y escriba sus datos de contacto.» | 3.7 s |
| `tut-r3-e4.mp3` | «Cuéntenos qué ocurrió, con fecha, sede y servicio.» | 3.7 s |
| `tut-r3-e5.mp3` | «Toque Preparar correo y se abrirá el mensaje listo.» | 3.1 s |
| `tut-r3-e6.mp3` | «Revíselo y envíelo: llega a atención al usuario, con copia a Calidad.» | 5.1 s |
| `tut-r3-e7.mp3` | «Respondemos dentro de los términos de ley, hasta quince días hábiles.» | 4.4 s |
| `tut-r3-e8.mp3` | «Gracias por ayudarnos a mejorar.» | 2.1 s |

### Reel de la página para pacientes (2026-11-12, pedido del Agente Editor de Video, aprobado por Nicolas)
Voces (Valeria, `eleven_v4`, 1 toma c/u, silencios recortados, -16 LUFS) en `marca/helenita/voces/reel-pacientes/`. Total: 710 créditos.

| Archivo | Texto | Duración |
|---|---|---|
| `rp-e3.mp3` | «Desde su celular o computador, en nuestra página puede hacer todo esto.» | 4,3 s |
| `rp-e4.mp3` | «Pida su cita en tres pasos: la sede, el servicio y sus datos. El mensaje le queda listo en WhatsApp.» | 7,3 s |
| `rp-e6.mp3` | «Encuentre nuestras tres sedes, con su mapa y su horario.» | 3,5 s |
| `rp-e7.mp3` | «Lea nuestras noticias, campañas y guías paso a paso.» | 3,7 s |
| `rp-e8.mp3` | «Y envíenos sus peticiones, quejas o reclamos: el correo queda listo para enviar.» | 5,3 s |
| `rp-e10.mp3` | «Visítenos en triple doble u punto Santa Helena del Valle IPS punto com.» (en la voz: «triple doble u», «i pe ese»; aprobado por Nicolas; 76 créditos) | 5,0 s |
| `boca-v8-audio.mp3` | Cierre «…las familias del Cesar y La Guajira. ¡La salud, nuestro compromiso!» con «Cesar» bien dicho (ce-SAR); escrito «Ce-sár» en la voz, escogido por Nicolas entre 2 versiones. Ajustado tramo por tramo a la boca de `animaciones/comercial-web/boca-v8` (usar con ese video). | 8,0 s |

### Reel de antibióticos (2026-11-19, pedido del Agente Copies Redes, aprobado por Nicolas)
Voces (Valeria, `eleven_v4`, 1 toma c/u, silencios recortados, -16 LUFS) en `marca/helenita/voces/reel-antibioticos/`. Total: 1.159 + 216 (frases 2 y 5 corregidas) = 1.375 créditos. Guion: `entregas/copies-redes/2026-11-19-guion-reel-antibioticos-v2.md` (rama `agente/copies-redes`). Originales: `entregas/helenita/2026-11-19-voces-reel-antibioticos/original/`.

| Archivo | Texto | Duración |
|---|---|---|
| `abx2-e1.mp3` | «¿Los antibióticos sirven para la gripa? En esta Semana Mundial de Concientización sobre la Resistencia a los Antimicrobianos, le explicamos cómo funcionan.» | 9,2 s |
| `abx2-e2.mp3` | «Hay varios tipos de gérmenes que pueden enfermarnos; los más comunes son las bacterias y los virus.» (corregida por Nicolas) | 6,1 s |
| `abx2-e3.mp3` | «Las bacterias son seres vivos muy pequeños. Cuando entran al cuerpo, se multiplican y pueden causar infecciones.» | 7,2 s |
| `abx2-e4.mp3` | «El antibiótico las ataca: las elimina o no las deja multiplicarse, y así ayuda al cuerpo a recuperarse.» | 7,0 s |
| `abx2-e5.mp3` | «Los virus son distintos: causan enfermedades como la gripa y el resfriado, y los antibióticos no sirven contra ellos.» (corregida por Nicolas) | 7,5 s |
| `abx2-e6.mp3` | «Por eso solo su médico puede decidir si usted necesita un antibiótico, cuál y por cuántos días.» | 6,5 s |
| `abx2-e7.mp3` | «Si se toman cuando no hacen falta, o se dejan a medias, algunas bacterias sobreviven.» | 5,5 s |
| `abx2-e8.mp3` | «Esas bacterias se multiplican y se vuelven resistentes: el antibiótico ya no las puede eliminar.» | 6,0 s |
| `abx2-e9.mp3` | «Así, una infección común puede volverse más difícil de tratar.» | 4,1 s |
| `abx2-e10.mp3` | «Por eso, no se automedique, no use sobrantes ni medicinas de otra persona, y siga el tratamiento como su médico se lo indicó.» | 8,0 s |
| `abx2-e11.mp3` | «En esta semana mundial, cuidar los antibióticos es cuidar la salud de todos.» | 5,0 s |
| `abx2-e12.mp3` | «¿Qué tema de salud quiere que le expliquemos? Cuéntenos en los comentarios.» | 3,8 s |

## Referencia aprobada: gorro de Navidad (y cualquier accesorio)
Aprobado por Nicolas el 26 nov 2026. Archivos en `marca/helenita/referencias/gorro-navidad/`: imagen aprobada
(`helenita-corazon-gorro-APROBADO.png`), acercamiento, `LEEME.md` y el script `gorro-montaje.py`.
**Reglas para el gorro o cualquier accesorio en la cabeza:** centrado en la cabeza; ala de un ancho similar al
de la cabeza; borde justo sobre el flequillo, con las cejas visibles; ala curvada que baja hacia los lados;
sombra suave sobre el pelo y la frente; color armonizado (menos saturado).
> Los archivos antiguos de `navidad/` en el repositorio de la web tienen el gorro a otra altura y sin estos
> ajustes: no los uses como referencia.

### Serie «¿Mito o verdad?» · episodio 1 (2026-11-26, pedido de Copies Redes, aprobado por Nicolas)
Voces (Valeria, `eleven_v4`, 1 toma c/u, silencios recortados, -16 LUFS) en `marca/helenita/voces/serie-mito-o-verdad/`. Total real: 1.209 créditos (las etiquetas de emoción entre corchetes también se cobran). Flujo ElevenLabs `YAP3liUmcJrNdKoyl5IC`. Guion: `entregas/copies-redes/2026-11-25-serie-mito-o-verdad-ep1.md` (rama `agente/copies-redes`). Las creencias (`-a`) van con tono de «lo que dice la gente»; las respuestas (`-b`), cálidas y claras. Falta `mv-verdad` («¡Verdad!»): se genera cuando haya un episodio con una verdad.

| Archivo | Texto | Duración | Se reutiliza |
|---|---|---|---|
| `mv-pregunta.mp3` | ¿Mito o verdad? | 1,7 s | **sí, toda la serie** |
| `mv-mito.mp3` | ¡Mito! | 0,7 s | **sí, toda la serie** |
| `mv-cierre.mp3` | Si tiene dudas, agende su cita por WhatsApp. | 2,7 s | **sí, toda la serie** |
| `mv1-a.mp3` | «Si me siento bien, no necesito chequeo.» | 2,5 s | ep. 1 |
| `mv1-b.mp3` | Muchas enfermedades, como la hipertensión arterial, la diabetes o las dislipidemias, no dan síntomas al comienzo. Un chequeo las detecta a tiempo, cuando es más fácil tratarlas y prevenir complicaciones. | 12,4 s | ep. 1 |
| `mv2-a.mp3` | «Las vacunas son solo para niños.» | 2,1 s | ep. 1 |
| `mv2-b.mp3` | Las vacunas protegen toda la vida, no solo en la niñez. Algunas necesitan refuerzos con los años, como la vacuna contra el tétanos. Y otras se aplican cada año, como la vacuna contra la influenza. | 12,2 s | ep. 1 |
| `mv5-a.mp3` | «Las vacunas debilitan las defensas.» | 2,3 s | ep. 1 |
| `mv5-b.mp3` | Al contrario: una vacuna le enseña al cuerpo a reconocer un germen, sin enfermarlo, para que sepa defenderse. | 6,9 s | ep. 1 |
| `mv6-a.mp3` | «Ya casi no hay esas enfermedades, no hace falta vacunarse.» | 3,7 s | ep. 1 |
| `mv6-b.mp3` | Son poco comunes, como el sarampión o la polio, justamente porque la mayoría se vacunó. Pero los gérmenes siguen existiendo, y si baja la vacunación, esas enfermedades pueden volver. | 11,8 s | ep. 1 |

### Navidad · 6 animaciones más con gorro (2026-11-29, para el reel «Diciembre saludable»; pedido del Editor de Video; 0 créditos)
`saludar`, `hablar`, `senalar`, `pensar`, `pulgar` e `invitar` con el gorro de la referencia aprobada, en `marca/helenita/animaciones/navidad/` (`<nombre>.webm` transparente, `<nombre>-stack.mp4` para Safari/iPhone, `<nombre>.png` primer cuadro). Hechas con `gorro.py` (ahora acepta cualquier pose: busca la cabeza respecto a la pose «corazon» de la referencia). Revisadas cuadro por cuadro: el gorro sigue la cabeza y no tapa la cara. Hoja de revisión: `entregas/helenita/2026-11-29-navidad-6-animaciones/`.

### Reel «Diciembre saludable» (2026-11-29, guion aprobado por Nicolas; pedido del Editor de Video y JARVIS)
Voces (Valeria, `eleven_v4`, 1 toma c/u, silencios recortados, -16 LUFS) en `marca/helenita/voces/diciembre-saludable/`. Total real: 1.217 créditos. Flujo ElevenLabs `GTrrNuF3MSkFSy5CTerT` (ahí también está la base verde con gorro y los nodos de boca sincronizada, sin generar). Originales y escucha de prueba: `entregas/helenita/2026-11-29-voces-diciembre-saludable/`.

| Archivo | Texto | Duración |
|---|---|---|
| `dic-gancho.mp3` | Diciembre es para disfrutar… pero su salud no se va de vacaciones. Le cuento cinco cosas que sí o sí debe tener en cuenta. | 8,3 s |
| `dic-1.mp3` | Las comidas de temporada suelen ser altas en sal, grasa y azúcar. Si usted tiene hipertensión arterial o diabetes, estos excesos pueden elevar su presión y su glucosa. Modere las porciones y no se salte comidas. | 13,7 s |
| `dic-2.mp3` | Con el calor de la región, la deshidratación aparece rápido, sobre todo en niños y adultos mayores. Beba agua con frecuencia, aunque no sienta sed. | 9,0 s |
| `dic-3.mp3` | El alcohol puede interactuar con medicamentos como analgésicos, antibióticos, antihipertensivos y los que controlan la glucosa, y reducir su efecto o causar reacciones. Consulte a su médico antes de combinarlos y, si toma, no conduzca. | 14,7 s |
| `dic-4.mp3` | Si está en tratamiento, no lo suspenda ni cambie la dosis durante las fiestas o los viajes. Lleve sus medicamentos en el equipaje de mano, con su fórmula médica. | 9,2 s |
| `dic-5.mp3` | Si va a viajar, revise que su esquema de vacunación esté al día, en especial influenza y, según el destino, fiebre amarilla. | 8,4 s |
| `dic-cierre.mp3` | Antes de las fiestas, agende su control. Santa Helena del Valle IPS: ¡La salud, nuestro compromiso! (en la voz: «i pe ese») | 6,9 s |

Imagen base verde con gorro para clips hablando: `entregas/helenita/2026-11-29-base-gorro-hablar/` (hecha con `tools/base-gorro.py`, 0 créditos). Costo estimado de boca sincronizada (OmniHuman 1.5): gancho 8.066, cierre 6.748 (la resolución 720p no baja el precio; Creatify Aurora sale casi igual, 7.635 el gancho).

**Corrección del gorro (29-nov, Nicolas):** el gorro quedaba corrido hacia la derecha de la imagen y torcido. Se midió sobre la imagen que Nicolas mandó como «así debe quedar» (`marca/helenita/referencias/gorro-navidad/asi-debe-quedar-nicolas-29nov.png`) y quedó en `gorro.py`: ALA_CENTRO (356, 70), ALA_ANCHO 170, ALA_GIRO -1, ALA_CURVA 18 (segundo ajuste de Nicolas el mismo día: un poco más grande y corrido hacia la izquierda de la imagen para cubrir ese lado; `entregas/helenita/2026-11-29-base-gorro-hablar/correccion-nicolas.jpg`). Se rehicieron las 7 animaciones de `navidad/` (corazon, saludar, hablar, senalar, pensar, pulgar, invitar) y la base verde con gorro.

**Boca sincronizada · «Diciembre saludable» (29-nov, aprobado por Nicolas: «gorro bien, opción A»):** OmniHuman 1.5 en 1080p sobre la base verde con gorro (2.º ajuste), en `marca/helenita/animaciones/navidad/`: `dic-gancho-boca` (8,4 s, 8.066 créditos) y `dic-cierre-boca` (7,1 s, 6.748 créditos). De cada uno: `.webm` transparente, `-stack.mp4` (Safari/iPhone), `.png`, `-verde.mp4` (original sin recortar) y `-audio.mp3` (la voz exacta que mueve la boca, sin recortar silencios: usar junto con su video desde el segundo 0). Son tomas únicas para ese texto; no se repiten en bucle. Vistas previas con sonido: `entregas/helenita/2026-11-29-boca-diciembre-saludable/`. Total del reel (voces + boca): 16.031 créditos.

### Reel «Intoxicación con alimentos en Navidad» (2026-12-10, guion de Copies Redes, aprobado por Nicolas)
Voces (Valeria, `eleven_v4`, 1 toma c/u, silencios recortados, -16 LUFS) en `marca/helenita/voces/reel-alimentos/`. Total real: 298 créditos (en diciembre la voz salió a ~0,5 créditos por carácter, la mitad que antes). Flujo ElevenLabs `Ib4UqCSNbL01AR6ZsFTW`. Animaciones con gorro para este reel: `animaciones/navidad/` (senalar, pensar, hablar, pulgar). Escucha de prueba: `entregas/helenita/2026-12-10-voces-reel-alimentos/`.

| Archivo | Texto | Duración |
|---|---|---|
| `ali-1.mp3` | ¿Cuánto lleva esa natilla afuera? | 1,9 s |
| `ali-2.mp3` | Con el calor de la región, la comida se daña más rápido. | 3,6 s |
| `ali-3.mp3` | No deje la natilla, el pernil ni las ensaladas con mayonesa horas afuera. Refrigere las sobras. | 6,3 s |
| `ali-4.mp3` | Lávese las manos antes de cocinar y de servir, y cocine bien las carnes. | 4,9 s |
| `ali-5.mp3` | Cuidado con la comida y las bebidas de la calle, y tome agua potable. | 4,1 s |
| `ali-6.mp3` | Si el vómito, la diarrea o la fiebre no ceden, sobre todo en niños y adultos mayores, consulte. (con artículos, corregida por Nicolas) | 6,5 s |
| `ali-7.mp3` | Santa Helena del Valle IPS: ¡La salud, nuestro compromiso! — **recortada de `dic-cierre`** (la toma propia sonaba cortada en «IPS»; Nicolas eligió este recorte, 0 créditos) | 4,3 s |

## Navidad 2026 · imagen fija «Helenita pone la margarita en el árbol» (24-dic)
- `imagenes/navidad/arbol-margarita.png` — PNG transparente 832×1040 (4:5). Helenita con gorro, de cuerpo entero, de puntillas,
  poniendo la margarita con la S en la punta del árbol (adornos azules y amarillos, regalos). Para el post de Navidad.
- GPT Image 2.5 Sunburst, calidad alta, con 2 referencias (saludar con gorro + icono margarita). Costó 370 créditos.
- Flujo ElevenLabs `70zzXtd0TkEKOSOr8Y9k`. Vista en fondo claro: `entregas/helenita/2026-12-24-navidad-arbol-margarita/`.
- Detalle: el logo del pecho salió solo con la margarita (sin letras).
