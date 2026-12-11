# Memoria · Agente Administrador Web

Actualizado: 2026-12-11. Leer después de `agentes/admin-web.md`. Las reglas técnicas de la web están en el
`CLAUDE.md` del repo `santa-helena` (rama `web-hostinger`); aquí va lo que hace falta para seguir sin perder nada.

## Estado de la web (hoy)
- **En vivo:** https://santahelenadelvalleips.com/ (Hostinger). Rama `produccion` = commit `f935e65`
  (armado desde `web-hostinger` `641ea9e`, 30 nov 2026). Hostinger despliega solo en ~30-45 s tras cada push a
  `produccion` (app de GitHub de Hostinger, conectada el 12 nov; comprobado que despliega solo).
- **Versión de caché actual:** `?v=20261130a` (subirla en `index.html`, `politica-de-datos.html`, `terminos.html` y
  `404.html` cada vez que cambie CSS/JS).
- El sitio viejo (WordPress y sistemas: mesadeayuda, citas, control, nube, 2018, Backup2018…) quedó fuera de lo
  público en Hostinger, en la carpeta `web-antigua-2026-11`. `public_html` = solo la web nueva.
- Copia antigua en GitHub Pages (https://nicolasclaude0611-droid.github.io/santa-helena/) sigue en línea, desde la
  rama `main` del repo `santa-helena`, **desactualizada** (versión del 8 nov). Ver pendientes.

## Repo `nicolasclaude0611-droid/santa-helena` (público)
- **`web-hostinger`**: rama fuente de trabajo (todo lo publicado sale de aquí). Clon local en `/home/user/santa-helena`
  (si la sesión es nueva: `add_repo` owner nicolasclaude0611-droid, repo santa-helena, access push; clonar; agregar
  refspecs `git config --add remote.origin.fetch "+refs/heads/<rama>:refs/remotes/origin/<rama>"` para
  `web-hostinger` y `produccion`, porque el clon superficial solo trae `main`).
- **`produccion`**: solo lo publicable (lista en `herramientas/publicar.txt`). Se arma SOLO con
  `herramientas/publicar-produccion.sh web-hostinger` (vista previa) y `... --confirmar` (publica), y solo tras el
  «publica» de Nicolas **escrito en mi chat**: el permiso de mi sesión bloquea publicar si el «publica» no es
  explícito o viene de otro agente.
- `main`: versión vieja (GitHub Pages). `manual-identidad` y `propuesta-ajustes`: ramas de propuestas ya fusionadas.
- `respaldos` y `respaldo-2026-11-08` (iguales, commit `a609f1b`, la web antes de los legales). Nicolas decidió
  conservarlos; no pude borrar `respaldo-2026-11-08` (mi sesión no permite borrar ramas; Nicolas dijo que se quede).
- Vista previa para Nicolas: artefacto https://claude.ai/artifact/CU8oPqJ7px3kVUS5Uen8ki (publicarlo con la
  herramienta Artifact, `file_path` index.html, `root` el repo, y en `files` los CSS/JS/HTML/imágenes que cambien).
- Cómo pruebo: `python3 -m http.server 8770` en el repo + scripts de Playwright (celular Pixel 7 y PC 1280). Para el
  `.htaccess`, Apache local (`apt-get install apache2`) con carpetas de ejemplo.

## Lo que se hizo (resumen, todo publicado)
- 8 nov: notas internas fuera de lo público (`_config.yml`), Helenita liviana (2,9 MB → ~1 MB en celular), mapa
  diferido, páginas legales (textos aprobados del Agente Textos Web y SEO, sin notas del abogado), aviso de cookies,
  casillas nuevas, responsable del menor en citas, frase de aceptación en WhatsApp.
- 11-12 nov: paso a Hostinger (ZIP v2 + `.htaccess` que no afecta subcarpetas; luego despliegue por Git).
  `.htaccess`: https y sin www, CSP y caché solo en la web nueva, 301 de las direcciones del WordPress viejo
  (/solicitud-de-citas/ → /#agendar, etc.), 404 propia (responde 200 con noindex).
- 12-14 nov: noticias reales en ventana flotante: tamizaje cuello uterino EPS Sanitas (portada del Creativo
  Instagram), Noviembre Azul (galería de 6 láminas + caption de IG), estreno de la web, guía de citas y guía de PQRS
  (portadas = capturas de la web). Instagram @santahelenadelvalleips en pie y preguntas frecuentes.
- Ortografía según la RAE (sin «y/o», «publicación» en vez de «post», usted en vez de tú). Dirección visible con www.
- 18 nov: terapia respiratoria oculta (lista `OCULTOS` en script.js). Manual de identidad aplicado (colores
  #1894D1 / #FFF212 / #FFCC29 / azul institucional #004BAD con degradado, eslogan «¡La Salud, …!», logos oficiales,
  favicon margarita con S). Marcas de agua quitadas (pedido de Nicolas).
- 20 nov: Valledupar sin «local 2» (Carrera 11 # 14-34) en todo; capturas de noticias rehechas.
- 30 nov: móviles 314 535 6846 y 318 768 9174 como «Atención administrativa» (pie y términos).

## Decisiones de Nicolas (que no están en otros archivos)
- Tipografía: sigue Bricolage/Figtree. Los archivos Eras ITC que mandó (ZIP ERASMD) son de Microsoft Office: **no se
  pueden publicar en la web** ni los guardé en ningún repo. Se cambia cuando haya licencia web de Eras.
- Noticias: en «Consejos de Helenita» va la nota «Información general de salud…». Al publicar una noticia nueva:
  categoría, fecha del día, botón «Ver detalles»/«Ver publicación»; textos del Agente Textos Web y SEO sin cambiarlos;
  quitar notas internas entre corchetes. Portadas cuadradas del Creativo Instagram (se recortan en la tarjeta y se
  muestran completas arriba en la ventana).
- Material aprobado de noticias web → Drive «07 Web/Noticias» (nunca «01 Posts»), estructura mes → carpeta por pieza.
- El mensaje de WhatsApp cita «www.santahelenadelvalleips.com» (constante `SITE_URL` en script.js).

## Pendientes / preguntas abiertas a Nicolas
1. **Facebook** (facebook.com/santahelenadelvalleips, del sitio viejo): ¿se agrega a la web? Sin respuesta.
2. **Visión 2028** dice «región nororiental de Colombia» (Cesar/La Guajira son norte/Caribe): ¿se cambia? Sin respuesta.
3. **Copia en GitHub Pages**: propuse redirigirla al dominio (los WhatsApp del 8-11 nov citan github.io). Sin decisión.
4. **«Información al usuario»** (derechos y deberes de pacientes, participación social, actas, etc. del sitio viejo):
   espera que el área de calidad confirme cuáles y entregue versiones vigentes (lista enviada al Coordinador).
5. Revisión del abogado de los textos legales: pendiente; si cambia algo, actualizar páginas.
6. Partes médicas de la noticia de tamizaje (procedimiento, preparación) se publicaron sin validación del área
   médica (Nicolas dijo «publica»); actualizar si el área médica corrige.
7. Gorro de Navidad de Helenita (prueba en `helenita/tools/gorro.py`): Nicolas avisará si se aplica en diciembre.
8. Domingos y festivos: horario por definir.

## Oficina
- Mi rama en la oficina era `agente/admin-web`; `main` de la oficina se reescribió (historias sin base común), así que
  esta memoria y mi rol al día van en **`agente/admin-web-v2`** (sale de `main`). El ZIP v2 para Hostinger quedó solo
  en la rama vieja `agente/admin-web` (`entregas/admin-web/2026-11-11-hostinger/`).
- JARVIS: `session_01KgBCaN4xs4npux72usbWwU`. Coordinador: `session_01KgBCaLJtx7EX3yDudPPVCN`. Directorio en `sesiones.md`.
