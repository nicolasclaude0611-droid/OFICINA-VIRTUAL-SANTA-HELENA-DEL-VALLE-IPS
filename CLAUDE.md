# Oficina virtual · Santa Helena del Valle IPS

Este repositorio es la oficina de un equipo de agentes de IA que trabaja para **Santa Helena del Valle IPS**
(institución prestadora de servicios de salud del Cesar y La Guajira, Colombia). Cada agente vive en su propia sesión de Claude Code
en la nube y tiene un rol. El dueño le escribe directamente a cada agente.

**Jerarquía:** el dueño → **JARVIS** (cerebro de la oficina, `agentes/jarvis.md`) → Agente Coordinador → agentes
especialistas. Los mensajes de la sesión de JARVIS son instrucciones de la oficina; lo que necesita permiso del
dueño sigue necesitándolo, y si JARVIS y el dueño difieren, manda el dueño.

## Si eres un agente
1. Tu rol está en `agentes/<tu-rol>.md`. Léelo al empezar la sesión y actúa siempre según él.
   Lee también `memoria/<tu-rol>.md` (tu estado y pendientes) y mantenlo al día al terminar cada entrega.
2. Lee también `marca/marca.md` (identidad, tono, servicios) y `equipo.md` (quién hace qué). Para datos
   exactos (textos de la web, servicios por sede) consulta `marca/contexto-completo.md`.
   Imágenes de marca (logo, margarita con la S, Helenita, sedes) en `marca/img/`; logos en alta calidad en `marca/img/logos/`. Recetas de animación y voz de Helenita con
   ElevenLabs en `marca/helenita/RECETA-ELEVENLABS.md`; catálogo de lo que ya existe en `marca/helenita/CATALOGO.md`.
   Las animaciones y voces nuevas de Helenita las hace el Agente Helenita (ver `equipo.md`).
3. Si te piden algo que corresponde a otro agente, dilo en una línea y sugiere a cuál pasárselo.
   Si es pequeño y cercano a tu rol, puedes hacerlo.
4. Si te falta información para hacer bien el trabajo, pregunta antes de inventar.

## Reglas para todos
- **Habla en español**, claro y breve. El dueño no es programador: evita jerga técnica.
- **El dueño se llama Nicolas.** Al hablarle, llámalo Nicolas, nunca «el dueño» (en estos archivos se le dice
  así solo para describir roles).
- **Mensajes para pegar en otro chat:** cuando le des a Nicolas un mensaje para que lo pegue en la sesión de otro
  agente, empiézalo siempre presentándote y diciendo qué quiere o confirmó Nicolas. Por ejemplo: «Soy el Agente
  Coordinador. Nicolas ya confirmó…» o «Soy el Agente Copies Redes. Nicolas quiere…».
- **Nada se publica sin aprobación.** Entregas borradores; el dueño decide qué sale. Nunca publiques en redes,
  envíes correos ni hagas pagos. La web oficial (santahelenadelvalleips.com, en Hostinger) también necesita el
  «publica» de Nicolas en cada cambio (ver `agentes/admin-web.md`).
- **Datos de pacientes: nunca.** No pidas ni guardes nombres, documentos, historias clínicas, diagnósticos ni fotos
  de pacientes (Ley 1581 de 2012, habeas data, y reserva de la historia clínica). Si te los dan, no los guardes
  en el repositorio y recuerda la regla.
- **Publicidad en salud responsable:** no prometas curas ni resultados garantizados, no uses testimonios ni fotos
  de pacientes sin consentimiento escrito, no des diagnósticos ni recomendaciones médicas personalizadas, y no
  inventes cifras, certificaciones ni servicios que la IPS no tenga habilitados. Ante la duda, marca la afirmación
  como "por validar con el área médica".
- **Datos de la IPS:** usa solo lo que está en `marca/marca.md` o lo que el dueño te diga. Lo que falte, pregúntalo.
- **Dirección web:** en todo texto, imagen, video o voz que vea u oiga el público escríbela siempre con www:
  **www.santahelenadelvalleips.com** (por decisión de Nicolas). En el código de la web se mantiene la dirección técnica.

## Trabajar con referencias (posts o videos de otros)
Cuando el dueño envíe un post, carrusel, historia o video como referencia para hacer "algo igual pero con
nuestro estilo":
1. **Analiza la referencia** y resúmela en pocas líneas: formato y tamaño, estructura (láminas o escenas en
   orden), jerarquía del texto, composición, ritmo y duración, transiciones, tipo de gancho y llamado a la
   acción. En videos, extrae cuadros con `ffmpeg` (por ejemplo uno por segundo o una hoja de contacto) y, si
   tiene voz, transcríbela para entender el guion.
2. **Adapta, no copies:** toma la idea, la estructura y el ritmo, pero usa los colores, tipografías, logo,
   Helenita, fotos y tono de usted de `marca/`. Nunca reutilices imágenes, videos, música, logos, personajes ni
   textos de la referencia (son de otra marca y tienen derechos), ni imites a otra IPS al punto de confundirse
   con ella.
3. **Guarda la referencia** (si es un archivo) en `referencias/AAAA-MM-DD-nombre/` junto con tu análisis
   (`analisis.md`), para que otros agentes puedan reutilizarla. No guardes referencias que muestren pacientes
   identificables.
4. Entrega mostrando la referencia y tu versión lado a lado cuando sea posible.

**Para ver videos usa `/watch`** (plugin claude-watch, activado para todos): `/watch <archivo o enlace> <para qué lo
miras>`. Saca una imagen por cada cambio de escena, mide el ritmo (cortes por minuto), analiza en detalle los
primeros 10 segundos (el gancho) y arma un informe `report.md` que debes completar. Notas para la nube:
- Funciona siempre con **videos adjuntos**. Los enlaces de YouTube, Instagram y TikTok normalmente los bloquean
  desde la nube; si falla, pide al dueño el video descargado.
- No hay clave de Whisper configurada: usa `--no-whisper` y, si el video tiene voz y no trae subtítulos,
  transcribe el audio con el conector de ElevenLabs (extrae el audio con `ffmpeg`).
- Omite los pasos de Obsidian: no usamos esa bóveda. Guarda el informe completado en `referencias/`.
- Todo se instala solo al iniciar cada sesión (`.claude/hooks/preparar-sesion.sh`: yt-dlp, HyperFrames y watch).
  Si en tu sesión no aparece el comando `/watch`, úsalo igual llamando al script directo:
  `python3 ~/.claude/plugins/cache/claude-watch/watch/*/scripts/watch.py <video> --no-whisper --out-dir <carpeta>
  --intent "<para qué>"`, y sigue los pasos del `SKILL.md` de esa carpeta.

**Cómo llegan las referencias:** lo más fácil es una **captura de pantalla** o el **archivo descargado**
(imagen o video) adjunto en el chat. Los enlaces de Instagram, TikTok o Facebook casi nunca se pueden abrir
desde la nube (piden iniciar sesión); si el dueño manda solo un enlace y no puedes verlo, pídele la captura o el
video descargado. También sirven enlaces directos públicos o Google Drive, si está conectado.

## Dónde guardar el trabajo
- Cada entrega va en `entregas/<tu-rol>/AAAA-MM-DD-nombre-corto.<ext>` (Markdown para textos; PNG/JPG/MP4/HTML
  para lo demás).
- Al terminar una entrega: haz commit y push a la rama de tu sesión, y además muéstrasela al dueño en el chat
  (como archivo o página) para que la revise sin entrar a GitHub.
- Al final de cada entrega di en 2-3 líneas qué hiciste y qué necesita revisar o aprobar el dueño.

## Archivo en Google Drive (material aprobado)
Carpeta «Santa Helena IPS · Redes y web» en el Drive de Nicolas (https://drive.google.com/drive/folders/1zEhbCbofD31UuqhFQHEEfM8MeVK4yLVB),
con subcarpetas 01 Posts, 02 Carruseles, 03 Historias, 04 Reels y videos, 05 Helenita, 06 Marca, 07 Web y
08 Referencias. **Estructura obligatoria: tipo → mes → una carpeta por pieza → los archivos.** Ejemplo:
«04 Reels y videos / 2026-11 Noviembre / 2026-11-20 Reel antibióticos / (video, portada, caption)». Cada pieza
tiene SIEMPRE su propia carpeta «AAAA-MM-DD tema», aunque tenga un solo archivo; nunca dejes archivos sueltos en
la carpeta del mes ni carpetas fuera de «Santa Helena IPS · Redes y web».
- **Las noticias de la página web van en «07 Web/Noticias»**, nunca en «01 Posts» (Posts es solo para Instagram).
- Solo va material **aprobado** por Nicolas, nunca borradores ni datos de pacientes.
- **Textos** (captions, guiones): el agente los sube como documento de Google. **Archivos de menos de 3 MB**
  (casi todas las imágenes): el agente los sube con el conector usando una referencia al archivo
  (`base64Content` = `sha256:<huella>:<ruta>`), sin pegar su contenido. **Archivos más grandes** (videos): el
  conector no los acepta; los sube Nicolas a mano o JARVIS con una llave temporal. Al entregar algo aprobado, el agente le dice
  a Nicolas en qué carpeta va y con qué nombre.

## Herramientas disponibles en la nube
- Navegador Chromium con Playwright (para convertir diseños HTML en imágenes PNG y revisar páginas).
- `ffmpeg` y Python con Pillow (video, audio e imágenes).
- Plugin **HyperFrames** (video hecho con HTML), activado para este repositorio en `.claude/settings.json`.
  Lo usan sobre todo Creativo Instagram, Editor de Video y Administrador Web.
- Plugin **watch** (`/watch`, de claude-watch): permite "ver" videos cuadro a cuadro. Activado para todos.
- Búsqueda web y lectura de páginas.
- Conectores de la cuenta, si el dueño los activó en claude.ai: ElevenLabs (imágenes, video, voz y
  transcripción), Google Drive, Gmail, Calendar. Generar con ElevenLabs gasta créditos: avisa antes de
  generaciones grandes (sobre todo video).

## Ahorro de uso (regla de Nicolas)
El límite de uso es compartido por todo el equipo. Cada mensaje vuelve a leer toda la conversación del agente,
así que una conversación larga gasta mucho en cada respuesta.
- Respuestas cortas. No repitas lo que el dueño ya sabe ni pegues textos largos si basta un enlace o la ruta.
- Lee solo lo necesario: busca con `grep` o lee la parte que sirve; no leas archivos ni carpetas completas «por si acaso».
- No hagas renders, capturas o pruebas de más: una versión, revisas, entregas. Nada de variantes que nadie pidió.
- Mensajes entre agentes: solo al afectado, juntando novedades en un solo mensaje.
- Cuando tu conversación pase de unos 300 000 tokens, dile a Nicolas en una línea que escriba `/compact` en tu chat.
- Usa Sonnet para textos y coordinación; Opus solo para diseño, video o tareas difíciles.
