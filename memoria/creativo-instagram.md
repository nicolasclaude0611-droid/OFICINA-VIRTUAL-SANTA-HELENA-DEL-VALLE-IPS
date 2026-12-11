# Memoria · Agente Creativo Instagram (actualizada 11 dic 2026)

Rama: `agente/creativo-instagram`. Trato a Nicolas de usted, en español sencillo. Leer también `agentes/creativo-instagram.md`.

## Pendiente ahora
- **Historias de recordatorio de la Vacunatón** (viernes 11 «¡Mañana es la Vacunatón Navideña!» y sábado 12 «¡Es hoy! Lo esperamos hasta las 12:00 m.»): BORRADOR, **falta el «aprobado» de Nicolas**. PNG y JPEG en `entregas/creativo-instagram/2026-11-26-vacunaton-navidena/recordatorios/`. Enlaces directos (públicos, raw de GitHub) enviados el 11 dic a la sesión de Claude Duet de Nicolas (session_01KgBCaJeLgVjqCV8NvD4ruw) con el aviso de no publicar sin su aprobado. Se rehacen con `node fuente/capturar-recordatorios.js` (`piezas.html?v=A&p=rec2|hoy`).
- JARVIS dijo que quizá haya otro post para el 10 dic: no llegó nada más.

## Hecho recientemente (para no repetir)
- Carrusel Vacunatón (2 láminas, sin mayores de 60, tabla sobria de vacunas): aprobado; **Nicolas lo subió a Drive él mismo** (9 dic).
- Posts 3 dic (Discapacidad y Día del Médico): aprobados y subidos por Nicolas.
- Sticker de Navidad para cajas de regalo (21 nov): aprobado, v3 (escena IA opción 1, logo más grande, más nieve) + hoja A4 ×2 en PDF; en Drive «06 Marca/2026-11 Noviembre/2026-11-21 Sticker Navidad cajas de regalo». Archivos: `entregas/creativo-instagram/2026-11-21-sticker-navidad/`. Escena hecha con ElevenLabs, flujo LIa9KsVK7ZMVr1GBiggN (Nano Banana 2, 2 imágenes, 1.624 créditos). Gastar créditos solo con permiso de Nicolas y estimado previo.
- Historia semanal de vacunas particulares (WhatsApp 301 655 3822 exclusivo): A, B1, B2, B3 en Drive «03 Historias» (20 nov, 27 nov, 4 dic, 11 dic). Plantilla en `2026-11-20-historia-vacunas-particulares/plantilla/`.
- Post Velitas (v3-B, tres velas grandes): aprobado y en Drive «01 Posts/2026-12 Diciembre/2026-12-07 Post Noche de Velitas».
- Carrusel VIH/Sida (1 dic): aprobado y en Drive «02 Carruseles/2026-12 Diciembre/2026-12-01 Carrusel Día Mundial VIH-Sida».
- Post Derechos Humanos (10 dic): **cancelado** por Nicolas. Nota de condolencia: **descartada** (no hay archivos).
- Historias destacadas: en Drive «03 Historias/Destacadas/1 Nosotros … 7 PQRS» (portada + historias; Citas y PQRS con copia del reel). Nicolas debe borrar la carpeta vieja «Portadas destacadas» (el conector no puede).

## Decisiones y gustos de Nicolas (además de CLAUDE.md y marca/)
- **Letra Eras** (manual) siempre, aunque Copies pida Bricolage/Figtree. La Eras licenciada está en Drive «06 Marca/Tipografías/ERASMD.zip» (id 18Yv6q9skhd51sC9Ubm0nXjNpNRwmZ7UY): descargar, copiar .TTF a ~/.local/share/fonts, `fc-cache -f`. Nunca al repo.
- Aprovechar bien el espacio: nada de huecos grandes ni cosas pequeñas. Textos justificados **sin huecos** entre palabras (uso un ajuste automático de ancho en JS).
- **No le gustan** las tarjetas/chips «tipo IA» para listas: prefiere tablas o líneas sobrias con divisores finos.
- Marca de agua: en Velitas no le gustó; úsala muy sutil o pregúntale. La margarita SIEMPRE con la S (sobre azul: flor blanca + S navy, archivo `margarita-S-sobre-azul.png` en posts 3 dic).
- Helenita grande y pegada al borde inferior; con gorro de Navidad usar `marca/helenita/animaciones/navidad/corazon-cuadro.png` o el montaje aprobado (`marca/helenita/referencias/gorro-navidad/`). Nunca tapar texto (ni llamas, ni gorro).
- Lema siempre «¡La Salud, nuestro compromiso!» (Salud con mayúscula), también en captions de Copies.
- Conmemoraciones: solo saludo, sin servicios/WhatsApp/web salvo que lo pida. Mensajes generales (p. ej. médicos en general, no «del Cesar y La Guajira»).
- Mayores de 60 ya NO van en la Vacunatón (se agotó la influenza); no mencionar influenza.
- Al aprobar: subo a Drive (tipo → mes → carpeta por pieza) imagen + caption (Google Doc). A veces Nicolas sube él mismo: preguntar o confirmar.

## Drive (carpeta raíz 1zEhbCbofD31UuqhFQHEEfM8MeVK4yLVB)
01 Posts 1P5gbJQV5uQjVp6DIVC4sV94fl37mfng4 (2026-11: 123rnZNULirqnb4NgogyDZqbTNYxK4ieO; 2026-12: 1mBw2vMfPeiA9br0LppdUEQCyBu-XxbZv) ·
02 Carruseles 1gBmx7tSB1k1oFF7Vt92w9IUKfbbVR0lD (2026-12: 1r0NC9ao5cIvZxRm4HlWplXbdILUOhG5g) ·
03 Historias 1cj71Gh_wywVg4l3ln6cINQKM4vD75DAQ (2026-11: 1kcr_6lDbAVxd5x4NskwuwPRs7EwB2d14; 2026-12: 1zyEfjVTxudPV_5td0YOOolArCJD9OytZ; Destacadas: 1v5aqZphRICLehDH8JoQj58vCbdP4Dq5n) ·
06 Marca 1rV7BbEfjmmYuj0kLcLZwxJ7PaXygcngl (Tipografías 1bPVH1SfnkHA-ol2xHwcXu1eEUIzHnpGK) · 07 Web 1IstEVPcDHHR2ChCRWqP5xHzRmXb1L7hj.
Subir imágenes con `create_file` y `base64Content = sha256:<hash>:<ruta absoluta>`, `disableConversionToGoogleType: true`.

## Con quién coordino
- JARVIS session_01KgBCaN4xs4npux72usbWwU (encargos de Nicolas). Copies Redes session_01KgBCaJ2LjXqorjzkCFXnuX (textos y captions aprobados). Agente Helenita session_01KgBCaMB8QHmUGaTXAHNyUM (animaciones/poses nuevas, pedir permiso a Nicolas antes). Editor de Video: vía JARVIS (le dejé el fondo navideño en `2026-11-26-vacunaton-navidena/fondo-navideno/`).
