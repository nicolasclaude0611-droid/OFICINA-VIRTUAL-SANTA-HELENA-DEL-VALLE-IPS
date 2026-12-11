# Memoria · Agente Editor de Video

Actualizada el 11-dic-2026. Rama de trabajo: `agente/editor-video`. Se lee después de `agentes/editor-video.md`.

## Trabajo en curso
- **Reel «Prevención de la intoxicación con alimentos en Navidad»**: versión 2 entregada a Nicolas el 10-dic, **esperando su aprobación** para subirla ese día.
  - Video: `entregas/editor-video/2026-12-10-reel-intoxicacion-alimentos-navidad.mp4` (37 s).
  - Proyecto: `entregas/editor-video/2026-12-10-reel-intoxicacion-alimentos-proyecto/` (`gen.py`, `comida.py` con los dibujos de cocina, `estilo.css`).
  - Guion: `entregas/copies-redes/2026-12-10-guion-reel-intoxicacion-alimentos-navidad.md`, en la rama `agente/copies-redes`.
  - Voces: `ali-1` a `ali-7` en `marca/helenita/voces/reel-alimentos/`. `ali-7` es la versión nueva de 4,3 s. La frase 6 dice «Si el vómito, la diarrea o la fiebre…».
  - La v2 corrige dos quejas de Nicolas («Helenita repetitiva» y «señala a nada»):
    - Helenita sale solo en 3 momentos: escena 1 (señala), escena 2 (pensar) y cierre (pulgar y luego corazón).
    - Las escenas 3 a 6 van con voz en off, con los dibujos ×1,12 y las tarjetas centradas.
    - El reloj de la escena 1 está en la punta del dedo.
  - Si la aprueba, faltan dos cosas: decirle a Nicolas la carpeta de Drive y recordarle el crédito de la música.
- **Reel «Diciembre saludable con Helenita»**: versión 3 entregada el 29-nov, sin respuesta de aprobación todavía.
  - Video: `entregas/editor-video/2026-11-29-reel-diciembre-saludable.mp4` (75 s).
  - Proyecto: `entregas/editor-video/2026-12-reel-diciembre-saludable-proyecto/`.
  - Contenido:
    - Gancho y cierre con boca sincronizada (`dic-gancho-boca` y `dic-cierre-boca`, con su `-audio.mp3`, normalizado con `loudnorm linear`).
    - Los 5 consejos en off con `dic-N-r.mp3` (la voz original acelerada al 1,08).
    - Fondo de la Vacunatón y música «Jingle Bells» de Kevin MacLeod (CC BY 4.0).

## Entregas aprobadas (ya cerradas)
- **Comercial «Helenita estrena casa»** (31-oct). Proyecto `2026-10-31-comercial-web-proyecto`.
- **3 reels tutorial** (12-nov), con www en el cierre desde el 14-nov. Proyecto `2026-11-12-reels-tutorial-proyecto`.
- **Reel de la página web para pacientes** (12-nov), con caption.
- **Reel antibióticos** (20-nov), con portada `2026-11-20-portada-reel-antibioticos.png`. Proyecto `2026-11-20-reel-antibioticos-proyecto`.
- **«¿Mito o verdad?» episodio 1** (26-nov). Caption en `2026-11-26-caption-mito-o-verdad-ep1.md`.
  - Plantilla de la serie en `entregas/editor-video/plantilla-mito-o-verdad/` (ver su `README.md`): episodio nuevo = copiar `episodios/ep1.py`.
  - Voces fijas de la serie en `marca/helenita/voces/serie-mito-o-verdad/`. Falta `mv-verdad`.

## Decisiones y preferencias de Nicolas
- **Helenita**:
  - No debe señalar a un sitio vacío. En `senalar.webm` el dedo apunta entre los segundos 1,4 y 3,6 del clip. Con el recuadro `#guia` de 820 px en left -150 / top 1100, la punta queda en **x 613, y 1658**. Lo que señala va justo ahí.
  - Que no sea repetitiva: pocos momentos y gestos distintos. En la explicación se prefiere su voz en off y los dibujos grandes.
  - Siempre anclada al borde de abajo, para que no se vea cortada.
- **Diseño**:
  - Todo centrado.
  - Nada se sale del cuadro: revisar con `entregas/editor-video/herramientas/revisar-bordes.js`, que se corre con node y la ruta absoluta de `index.html`.
- **Cierre**: la página web primero y grande, y el WhatsApp debajo, más pequeño. Teléfono y web solo en pantalla cuando el guion lo pide.
- **Ritmo**: dinámico, sin tiempos muertos. Música más bien baja, alrededor de 0,06 de volumen con pistas normalizadas a -16 LUFS. La mezcla final queda en unos -14 LUFS.
- **Colores de campaña** (rojos, verdes, rosados) solo si Nicolas lo pide. La campaña navideña usa el fondo de la Vacunatón, aprobado. En el reel de alimentos se usan esferas y luces doradas.
- **Música**: «The Corporate Upbeat» de Soundrider (CC BY 3.0) y «Jingle Bells» de Kevin MacLeod (incompetech.com, CC BY 4.0). El crédito va siempre en el caption.

## Detalles técnicos
- **Fuentes Eras** (licencia, nunca al repositorio; las ignora `.gitignore`). Vienen en `ERASMD.zip`, que Nicolas adjunta en el chat; se pierden si se reinicia el contenedor.
  - Instalación: descomprimir en `/tmp/claude-0/fuentes-eras`, copiar los `.TTF` a `~/.local/share/fonts` y a `assets/fonts/` de cada proyecto, y correr `fc-cache -f`.
  - Lobster (OFL), del Creativo Instagram, sí está en el repositorio.
- **HyperFrames**: `PL=$(ls /root/.claude/plugins/cache/hyperframes/hyperframes/*/skills/hyperframes/scripts/plugin-cli.mjs | tail -1)`.
  - En cada proyecto: `python3 gen.py`, luego `cp fuentes/reel.html index.html` (`index.html` está ignorado), luego `node $PL check`, `snapshot --at … --no-end -o dir --json` y `render --quality delivery --video-frame-format png -o salida.mp4`.
  - Lo que se mueve se anima con transformaciones (x, y, scale), no con left/top.
  - Subtítulos palabra por palabra: los tiempos salen de los silencios de la voz (`tiempos_palabras`).
- **Fondo navideño**: rama `agente/creativo-instagram`, carpeta `entregas/creativo-instagram/2026-11-26-vacunaton-navidena/fondo-navideno/`.
- **Helenita con gorro**: `marca/helenita/animaciones/navidad/`. Las 7 poses están ahí, al 87 % del cuadro.
- **ElevenLabs**: las voces y las animaciones las genera el Agente Helenita, y Nicolas aprueba el costo en el chat de ese agente. Voz Valeria (`JddqVF50ZSIR7SRbJE6u`), modelo `eleven_v4`. Yo no genero sin aprobación.

## Google Drive («Santa Helena IPS · Redes y web»)
- Estructura: tipo → mes → una carpeta por pieza.
- «04 Reels y videos»: `1rGKQJvQbkilQUwv5E1zfcAq3gP5Wn5ay`. Mes «2026-11 Noviembre»: `1ZD2dY9_Nk4WPuifCstZ1aNdKoxqyMpmX`.
- Carpetas de pieza ya creadas: antibióticos `1sHfClfWD7V5Wf_ZzilQNozuacbAS3-hf` y mito o verdad ep. 1 `1aIdPL9kLKA7hbEoYEqxgvDuxCOlAVyB1`. El doc del caption ya está dentro.
- La carpeta «2026-12 Diciembre» todavía no la he creado yo.
- Los videos los sube Nicolas o JARVIS; yo subo textos e imágenes de menos de 3 MB.

## Con quién coordino (sesiones)
- JARVIS: `session_01KgBCaN4xs4npux72usbWwU`.
- Agente Helenita: `session_01KgBCaMB8QHmUGaTXAHNyUM`.
- Agente Copies Redes: `session_01KgBCaJ2LjXqorjzkCFXnuX`.
- Agente Creativo Instagram: `session_01KgBCaN2Nb7mn6jAyyriR7q`.
