> **Copia de `helenita/ELEVENLABS.md` del repositorio de la web** (`nicolasclaude0611-droid/santa-helena`).
> Las rutas como `helenita/fuentes/`, `media/helenita/` o `media/voz/` son de ese repositorio (público): clónalo
> para tener los videos y fuentes. `keyer.py` y `gorro.py` también están copiados aquí, en `marca/helenita/tools/`.
> Si actualizas la receta, la versión oficial es la del repositorio de la web.
> Nota: el símbolo del logo es una **margarita amarilla**, no un sol (en los prompts escribir "yellow daisy").

# Receta: animaciones de Helenita con ElevenLabs

Guía paso a paso para generar nuevas animaciones de Helenita **sin fondo** con el conector de
ElevenLabs (herramientas `mcp__ElevenLabs__creative_*`). Sirve para una persona en la web de
ElevenLabs o para Claude en cualquier sesión.

## Resumen del método

1. **Una sola imagen base** de Helenita sobre verde chroma (ya existe, no hay que rehacerla).
2. **Imagen a video** con Kling 2.5 Turbo: la imagen base es el **cuadro inicial y el cuadro final**,
   así la animación termina en la misma pose y se repite sin corte.
3. **Quitar el verde localmente** con `helenita/tools/keyer.py` (gratis). No se usa el removedor de
   fondo de ElevenLabs.
4. Publicar en `media/helenita/` y usar con `helenita/helenita-player.js`.

## Lo que ya existe en ElevenLabs

Flujo **"Helenita · animaciones web"** en la cuenta actual, id `AJAfEJsy6Qq6KRPY6h89`.

| Nodo | id |
|---|---|
| Imagen base · verde (subida desde `helenita/fuentes/helenita-base-verde.png`) | `IOkSMzBv4r5HiNtu8gKG` |
| 04 · Señalar (Kling 2.5 Turbo) | `SzIPZkfp3TyOXdbDyIdG` · hecho |
| 05 · Pulgar arriba (Kling 2.5 Turbo) | `woGMbA09k0y79ssVUctX` · hecho |
| 07 · Celebrar · 08 · Empatía · 09 · Sorpresa · 10 · Invitar · 11 · Corazón | `4HYksDT8dOQd8IURVqon` · `k8VQECLbA2yVEmcMSNdV` · `iFlcFERRce3XbzOpRXxB` · `lCKoYS4xZcvaIxYzc1Ry` · `7fSznh3sFnskvoYIaUAc` · hechos (2026-10-30) |

Para una animación nueva se reutiliza `IOkSMzBv4r5HiNtu8gKG` como `start_frame` y `end_frame`.

**Si cambias de cuenta de ElevenLabs** (los flujos no se comparten entre cuentas), no hace falta
volver a generar la imagen base: se crea un flujo nuevo con `creative_create_flow` y se sube la base
con `creative_attach_reference_file` usando su URL pública:
`https://raw.githubusercontent.com/nicolasclaude0611-droid/santa-helena/main/helenita/fuentes/helenita-base-verde.png`
Luego se sigue desde el paso 1, reemplazando `flow_id` y el id del nodo base en los ejemplos.

Historial: las primeras 4 animaciones (saludar, reposo, hablar, pensar) se hicieron en otra cuenta,
flujo `oyyDrMJREPp3iuenJcMs`; ahí la base se generó con Nano Banana 2 a partir de
`img/helenita-referencia.jpg`.

## Costos medidos (octubre 2026)

| Paso | Modelo | Créditos |
|---|---|---|
| Imagen base 1:1, 1K, 1 variación | `gemini-3.1-flash-image` (Nano Banana 2) | ~609 |
| Video 5 s, 1:1, sin audio | `kling-2.5-turbo` | **~2.121** ← el usado |
| Video 5 s, 1:1, 720p, sin audio | `bytedance-seedance-v2-mini` | ~4.581 |
| Video 5 s, 1:1, 720p, sin audio | `bytedance-seedance-v2-fast` | ~7.333 |

El plan tiene un tope de 40.000 créditos. Antes de generar, estimar siempre con
`estimate_only: true` (no cobra). Una generación que falla por cuota no se cobra.

## Paso a paso (con el conector de Claude)

### 0. Reutilizar o crear el flujo

- Reutilizar: usar `flow_id = AJAfEJsy6Qq6KRPY6h89` y `base_node = IOkSMzBv4r5HiNtu8gKG`.
- Cuenta nueva: ver arriba (subir la base del repo, sin regenerarla).
- Crear todo desde cero (solo si se quiere una base distinta):
  1. `creative_create_flow` con nombre "Helenita · animaciones web".
  2. `creative_attach_reference_file` con `flow_id` y la URL pública de la ilustración:
     `https://raw.githubusercontent.com/nicolasclaude0611-droid/santa-helena/main/img/helenita-referencia.jpg`
     Para un archivo local, usar `creative_create_asset_upload` → PUT de los bytes →
     `creative_finalize_asset_upload`.
  3. Imagen base: `creative_add_flow_node` tipo `image-generation`, modelo `gemini-3.1-flash-image`,
     `model_parameters: {"aspect_ratio": "1:1", "resolution": "1K"}`, `connect_from: [nodo referencia]`,
     con el **prompt de imagen base** (abajo). Ejecutar con `creative_run_flow_nodes` y
     `generations_count: 1`.

### 1. Crear el nodo de video

`creative_add_flow_node`:

```json
{
  "flow_id": "AJAfEJsy6Qq6KRPY6h89",
  "node_type": "video-generation",
  "model_id": "kling-2.5-turbo",
  "label": "07 · <Nombre>",
  "connect_from": ["IOkSMzBv4r5HiNtu8gKG"],
  "model_parameters": {
    "aspect_ratio": "1:1",
    "duration_secs": 5,
    "cfg_scale": 0.6,
    "negative_prompt": "camera movement, zoom, pan, background change, shadows on the background, floor, morphing clothes, distorted hands, extra fingers, flickering, changing face, changing logo, text, blur"
  },
  "prompt": "<prompt de animación, ver plantilla>"
}
```

`connect_from` conecta la base a `start_frame`. Luego conectar también el cuadro final:

```json
creative_connect_flow_nodes {
  "flow_id": "AJAfEJsy6Qq6KRPY6h89",
  "edges": [{ "source_node_id": "IOkSMzBv4r5HiNtu8gKG", "target_node_id": "<nuevo nodo>", "target_port": "end_frame" }]
}
```

### 2. Estimar y generar

1. `creative_run_flow_nodes` con `estimate_only: true` → confirmar ~2.121 créditos.
2. `creative_run_flow_nodes` sin `estimate_only` (los nodos de video producen 1 clip).
   **Nunca repetir la llamada para "reintentar"**: cobra otra vez.
3. Consultar `creative_get_flow_run_status` con `flow_id` y `session_ids`, esperando
   `poll_after_seconds` entre consultas (tarda ~2 a 4 minutos), hasta `all_completed`.

### 3. Descargar y revisar

Del estado completado, tomar `content_url` (MP4 1440×1440, 24 fps, ~5 s, URL firmada que vence en 2 h):

```bash
curl -s -o /tmp/nombre.mp4 "<content_url>"
ffmpeg -v error -y -i /tmp/nombre.mp4 -vf "fps=2,scale=240:-1,tile=11x1" /tmp/hoja.png   # hoja de contacto
```

Revisar que: el fondo verde no cambie, la cámara no se mueva, Helenita no cambie de cara ni de
uniforme y termine en la pose inicial.

### 4. Quitar el fondo y publicar

```bash
python3 helenita/tools/keyer.py /tmp/nombre.mp4 nombre
# guardar el original para futuros recortes
ffmpeg -v error -y -i /tmp/nombre.mp4 -an -vf scale=1080:1080 -c:v libx264 -crf 16 -preset slow -pix_fmt yuv420p helenita/fuentes/nombre-verde.mp4
```

Genera en `media/helenita/`: `nombre.webm` (transparente), `nombre-stack.mp4` (Safari/iPhone) y
`nombre.png` (póster transparente). Agregar la tarjeta en `helenita/demo.html` y la fila en la tabla
de `helenita/README.md`.

Para probar el reproductor hay que servir por HTTP (no `file://`):
`python3 -m http.server 8765` y abrir `http://localhost:8765/helenita/demo.html`.
Con `data-format="stack"` se fuerza el modo Safari para probarlo en Chrome.

## Prompts

### Imagen base (solo si hay que rehacerla)

> Recreate exactly the same character from the reference image: same face, big brown eyes, warm smile,
> auburn-brown hair with side-swept bangs, small braid along the hairline and a long wavy ponytail over
> her right shoulder; same royal blue medical scrub top with mandarin collar and V-neck, with the small
> "Santa Helena del Valle IPS" logo (yellow flower) on the left chest; same royal blue scrub pants. Same soft
> 2D illustrated cartoon style, same colors and proportions. Pose: standing facing the camera, relaxed and
> friendly, both arms hanging naturally at her sides, hands fully visible. Framing: centered, from the top
> of the head down to mid-thigh, the character occupies about 75% of the image height, with empty space on
> both sides and above the head. Background: perfectly flat solid chroma-key green (#00FF00), uniform, no
> shadows, no gradient, no floor, no other objects. Crisp clean edges.

### Plantilla de animación (Kling 2.5 Turbo)

> The young nurse cartoon character in the blue scrubs stands on a flat solid chroma-key green background.
> **[UNA sola acción, en orden, con detalle de manos y mirada]**, then [baja la mano / vuelve a mirar al
> espectador] and settles back exactly into her starting pose. Static locked-off camera, medium shot, no
> camera movement. Smooth 2D animated cartoon style, same character, the green background stays perfectly
> flat and unchanged.

Reglas que funcionaron:
- Una acción principal por clip (Kling 2.5 Turbo se confunde con muchas).
- Siempre cerrar con "settles back exactly into her starting pose" (con el `end_frame` da loop perfecto).
- Siempre "static locked-off camera" y "green background stays perfectly flat".
- Su mano derecha queda a la izquierda de la pantalla. Para señalar hacia el contenido a la derecha
  de la pantalla, usar "her left arm ... toward the right edge".

### Acciones ya usadas

| Clip | Acción (parte central del prompt) |
|---|---|
| saludar | She smiles warmly at the viewer, raises her right hand to shoulder height with the palm open and waves hello in a friendly way three times, tilting her head slightly, then lowers her arm |
| reposo | She breathes softly, blinks naturally twice, smiles at the viewer, her head tilts very slightly and her ponytail sways gently; arms stay relaxed at her sides. Subtle, calm, looping idle animation (negativo extra: "walking, big movements") |
| hablar | talks warmly to the viewer, explaining something helpful: her mouth moves as she speaks, she nods gently, raises her left hand in front of her chest with an open palm in a welcoming explaining gesture, then lowers it |
| señalar | She smiles, extends her left arm out to the right side of the frame and points with her index finger toward the right edge, turning her head and eyes to look in that direction as if inviting the viewer to look there, then looks back at the viewer with a smile, lowers her arm |
| pulgar | She gives the viewer a happy, confident thumbs up with her right hand raised in front of her chest, smiling broadly with a cheerful little nod and a quick wink, then lowers her hand |
| celebrar | She celebrates joyfully: she raises both arms up high above her head with open hands, smiling very broadly with bright happy eyes and a cheerful little bounce, then lowers her arms (negativo extra: "jumping out of frame") |
| empatia | She looks at the viewer with a gentle, caring expression, slowly places her right hand softly on the center of her chest over her heart, tilts her head slightly and gives a warm, soft smile, then lowers her hand (negativo extra: "sad, crying") |
| sorpresa | She reacts with a happy surprise: her big eyes open wide and her eyebrows rise, she brings both hands up and gently places her palms on her cheeks with a delighted open-mouth smile, then lowers her hands (negativo extra: "scared, screaming, fear, sad") |
| invitar | She smiles warmly and makes a welcoming "come in, please" gesture: she sweeps her left arm open out toward the right side of the frame with the palm facing up, as if kindly inviting the viewer to come in, with a friendly nod, then brings her arm back down (negativo extra: "walking") |
| corazon | She smiles lovingly at the viewer and brings both hands together in front of her chest to form a heart shape with her fingers, fingertips curved and touching at the top and thumbs touching at the bottom, holds the heart for a moment with a sweet smile, then lowers her hands (negativo extra: "fused fingers") |
| pensar | She thinks for a moment: she raises her right hand and gently touches her chin with her index finger, looks up and to the side with a curious, thoughtful expression, then her face lights up with a friendly smile as if she found the answer, she lowers her hand (negativo extra: "sad, worried") |

Medido (2026-10-30): 5 clips de 5 s en una sola corrida = 10.605 créditos (2.121 c/u), ~2 min. Las 5 salieron
limpias a la primera. Varias expresiones en un solo clip de 10 s no se probó: la receta indica una acción por clip.
Volteo gratis (espejo): `ffmpeg -i fuente-verde.mp4 -vf hflip ...` y luego `keyer.py`; ojo, invierte el logo.

Ideas para nuevas: despedirse, aplaudir, sostener un celular (WhatsApp), señalar hacia abajo,
llevarse la mano al corazón (gracias), sostener una tabla de citas.

## Problemas conocidos

- El texto del logo en la imagen base sale algo borroso ("oel Valls IPS"). A tamaño web no se nota.
- En movimientos rápidos la mano queda difusa en 2 o 3 cuadros (desenfoque de movimiento del modelo).
- No usar `despill` de ffmpeg: vuelve naranja la flor amarilla del logo. `keyer.py` ya lo resuelve.


## Voz de Helenita

- Voz: **Valeria - Friendly Woman** (`JddqVF50ZSIR7SRbJE6u`, colección «santa helena»), modelo `eleven_v4`.
- `creative_generate_speech` con `generations_count: 1` (una toma por frase). Cuesta ~1 crédito por carácter.
- Flujo: `zRkRwkVPQEaFglX6gKux`. Las 5 frases actuales costaron 261 créditos.
- Frases (`media/voz/`): `saludo` «¡Hola! Soy Elenita. Con gusto le acompaño a agendar su cita.» (**escribir «Elenita» sin H**: con «Helenita» la voz dice «Gelenita». Igual con el departamento: **escribir «Ce-sár»** (con guion; «Cesár» solo no bastó y Nicolas aún oía «César», 12-nov); ojo: en una frase corta «Santa Helena del Valle i pe ese:» puede sonar cortado (10-dic, `ali-7`); para el cierre «Santa Helena del Valle IPS: ¡La salud, nuestro compromiso!» reutilizar el final de `voces/diciembre-saludable/dic-cierre.mp3` (desde 2,55 s), aprobado por Nicolas; la web: «triple doble u punto Santa Helena del Valle i pe ese punto com» (así se dice en Colombia, aprobado por Nicolas); y las siglas PQRS: **mejor no decirlas** (Nicolas prefiere «peticiones, quejas o reclamos»); si hace falta la sigla, «pecuerreése» en una palabra suena más fluido que «Pe Cu Erre Ese») · `paso1` «Para comenzar,
  elija la sede donde desea ser atendido.» · `paso2` «Muy bien. Ahora, elija el servicio que necesita.» · `paso3`
  «Por último, escriba los datos del paciente.» · `listo` «¡Listo! Su mensaje ya está en WhatsApp. Solo debe enviarlo.»
- Procesado (gratis): recortar silencios, normalizar volumen y comprimir:
  `ffmpeg -i in.mp3 -af "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,apad=pad_dur=0.1,loudnorm=I=-16:TP=-1.5" -ac 1 -ar 44100 -b:a 64k media/voz/nombre.mp3`


## Helenita hablando con boca sincronizada (medido 2026-10-31)
- Flujo «Helenita · comercial web (voz y boca)» `nI0TQ6XQbtpMcO23rUko`: base verde subida por URL (nodo
  `dA0TtlEY8LsIDrRggbXL`), nodos de voz `eleven_v4` y nodos `avatar` con `bytedance-omnihuman-v1.5` conectados a la
  imagen (puerto `image`) y a la voz (puerto `audio`). El modelo no acepta indicaciones: el gesto sale de la voz.
- Costo real: ~960 créditos por segundo de video en 1080p (8,2 s = 7.834). El estimado antes de tener la voz sale más
  alto: re-estimar después de generar la voz. MiniMax H3 Max Lip Sync costaba ~5.000 por clip (alternativa barata).
- Etiquetas de emoción en `eleven_v4` funcionan entre corchetes al inicio: `[softly, a little sad]`, `[determined]`,
  `[surprised, happy]`, `[warmly, proud]`, `[cheerful]`. No se leen en voz alta. **Pero sí se cobran** (cuentan como caracteres): en frases cortas pesan mucho (p. ej. «¿Mito o verdad?» 15 caracteres → 34 créditos). Al estimar, sumar el largo de la etiqueta.
- La toma salió limpia a la primera; el fondo verde se recorta bien con `keyer.py --size 1080`.

- Muchas voces a la vez: ElevenLabs las procesa de a pocas («concurrency limit») y las reintenta solo, sin cobrar de nuevo. 19 frases tardaron ~5 min.

## Precios de boca sincronizada (estimados el 14-dic-2026, créditos por segundo de voz)
| Modelo | Resolución | Créditos/s | Máx. por toma | Probado con Helenita |
|---|---|---|---|---|
| OmniHuman 1.5 | 720p = 1080p | ≈960 | largo | sí, queda bien |
| Creatify Aurora | 720p | ≈910 | 5 min | no |
| Creatify Aurora 2.0 | 720p | ≈640 | 59,7 s | no |
| MiniMax H3 Max Lip Sync | 768p | ≈520 | 14,8 s (sin indicaciones) | no |
| HeyGen Avatar 6 Turbo | 1080p | ≈325 | igual al audio | no |
| Veed Fabric 1.0 | 720p | ≈1.300 | — | no (la más cara) |
| MiniMax H3 Max Lip Sync | 480p / 1080p | ≈325 / ≈1.040 | 14,8 s | no |
| Sync Lipsync v2 Pro (boca sobre animación existente) | la del video | ≈305 (hasta ≈505 si cobra por el video) | — | no |
| Sync Lipsync v3 (boca sobre animación existente) | la del video | ≈490 (hasta ≈810) | — | no |
Los modelos baratos están hechos para fotos de personas: antes de usarlos en una pieza, hacer una prueba corta (con el «sí» de Nicolas).
