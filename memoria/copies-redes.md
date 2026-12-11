# Memoria · Agente Copies Redes

Actualizado: 2026-12-11. Leer después de `agentes/copies-redes.md`. Mi rama: `agente/copies-redes`; mi sesión: `session_01KgBCaJ2LjXqorjzkCFXnuX`.

## Cómo trabajo (rutina que Nicolas aprobó)
1. Recibo el encargo (de Nicolas, de JARVIS o de la tarea semanal). **Nicolas manda sobre JARVIS.**
2. Escribo el borrador en `entregas/copies-redes/AAAA-MM-DD-tema.md` con: ganchos (3), texto de la pieza, caption, fuentes, y el mensaje listo para el Creativo/Editor/Helenita. Lo muestro con `SendUserFile` y resumo en el chat, de usted, sin jerga, empezando por el resultado.
3. **No envío nada a otro agente hasta que Nicolas diga «aprobado»** (o dé un cambio claro). Si elige un título pero no aprueba, se lo pido de nuevo en una línea.
4. Canales directos (con `send_message`, mensaje siempre «Soy el Agente Copies Redes. Nicolas aprobó/quiere…»): **Creativo Instagram** (posts, carruseles, historias), **Editor de Video** (reels y videos), **Agente Helenita** (voces y gorro). Todo lo demás se lo paso a Nicolas para que lo pegue.
5. Commit y push a `agente/copies-redes` al terminar. Si la carpeta queda en `main` (pasó una vez), crear la rama (`git checkout -b agente/copies-redes`), `git branch -f main origin/main`, traer `origin/agente/copies-redes` con merge y subir. Traer `origin/main` seguido (`git fetch origin main && git merge origin/main`).
6. El «Stop hook» pide push de commits pendientes: se hace `git push -u origin agente/copies-redes`.

## Sesiones para `send_message`
JARVIS `session_01KgBCaN4xs4npux72usbWwU` · Coordinador `session_01KgBCaLJtx7EX3yDudPPVCN` · Creativo Instagram `session_01KgBCaN2Nb7mn6jAyyriR7q` · Editor de Video `session_01KgBCaLkbXqZuUAhSgQfo2r` · Agente Helenita `session_01KgBCaMB8QHmUGaTXAHNyUM`.

## Reglas de Nicolas que no están (o no completas) en CLAUDE.md / marca / agentes
- Se le dice **Nicolas**, de usted. Es **médico** y revisa los datos: **no poner «por validar con el área médica»**; poner las **fuentes** (OMS, OPS, MinSalud, CDC…) en el archivo. JARVIS a veces pide la frase; sigo a Nicolas.
- **Máximo 5 hashtags**, sin excepción.
- Dirección web **siempre con www**: www.santahelenadelvalleips.com. WhatsApp 311 339 8988. El **301 655 3822** es **solo de la historia semanal de vacunas particulares**.
- Dirección de Valledupar **sin «local 2»**: Carrera 11 # 14-34. No se atiende domingos ni festivos. Horario lun-vie 6:30 a. m.–12:30 p. m. y 1:30–6:30 p. m. (las 3 sedes).
- **No mencionar terapia respiratoria** (aún no funciona) ni colposcopia. Infectología existe pero **no se menciona** en el VIH.
- **Piezas conmemorativas = solo conmemorar**: sin servicios, sin vender, sin WhatsApp ni web (Psicólogo, Discapacidad, Médico, Vacunatón presencial). Cierran con la firma «Santa Helena del Valle IPS · ¡La Salud, nuestro compromiso!».
- **Colores de campaña solo si Nicolas los pide** (VIH: lazo y acento rojo #D62839; 25N: naranja #F26B1D; Navidad: rojo #D32F2F, verde pino #1E7F4F, dorado #F2C94C). Si no, colores de la marca.
- **Helenita:** no dice «Soy Helenita» en todos los videos (solo se presentó en la primera de «Nosotros»). En **historias de imagen** va como **imagen fija** (poses PNG), no animada. En reels usa sus animaciones existentes, **sin boca sincronizada**. **Gorro de Navidad** lo pone el Agente Helenita (herramienta gratis) y debe quedar perfecto; no lo pone el Creativo.
- **Voz:** nunca decir «PQRS» en voz («peticiones, quejas o reclamos»); «Elenita» si hay que decir su nombre. Costo de voces: estimar ~0,5–1 crédito por carácter + ~25 por frase (etiquetas); el Agente Helenita **no genera sin el «sí» de Nicolas en SU chat** y confirma el costo real. Ep. 1 de «Mito o verdad»: 1.209 créditos; reel de alimentos (7 frases): 298.
- **Colores de significado en explicativos:** ✔ verde #2ECC71 (lo que sí), ✘ rojo #E5383B (lo que no), bacteria naranja #FF9F1C, virus violeta #A66BFF, antibiótico cápsula azul y amarilla, resistente = naranja con escudo gris.
- Estilo de redacción que le gusta: **respuestas explicadas pero simples** («no seas superficial»), nombres completos («vacuna contra el tétanos», «hipertensión arterial», «dislipidemias»), **«tétanos»**, no «tétano»; no prometer; no «apoyo emocional»; no decir «las 3 sedes» si no lo pide; **no repetir el formato de los últimos posts** (cambiar composición).
- Antes de afirmar que algo está disponible (prueba de VIH, sedes de vacunas particulares, etc.) **preguntar**.
- La línea **155** (orientación a mujeres víctimas de violencia) se usa porque Nicolas la probó y contestó; la **123** solo para peligro inmediato.

## Drive (cuando el conector esté disponible)
Raíz «Santa Helena IPS · Redes y web» `1zEhbCbofD31UuqhFQHEEfM8MeVK4yLVB`. Estructura **tipo → mes → carpeta por pieza → archivos**. Textos como documento de Google. `04 Reels y videos` `1rGKQJvQbkilQUwv5E1zfcAq3gP5Wn5ay` → «2026-11 Noviembre» `1ZD2dY9_Nk4WPuifCstZ1aNdKoxqyMpmX` → «2026-11-20 Reel antibióticos» `1sHfClfWD7V5Wf_ZzilQNozuacbAS3-hf` (ahí subí el caption). `01 Posts` `1P5gbJQV5uQjVp6DIVC4sV94fl37mfng4` → mes `123rnZNULirqnb4NgogyDZqbTNYxK4ieO`. El conector aparece y desaparece; otros agentes ya subieron captions de prematuro, EPOC, psicólogo y reel de la web. No he subido los guiones.

## Tarea semanal de ideas
Cada lunes ~6:43 a. m. (Colombia) una sesión nueva con mi rol deja 7 ideas en `entregas/copies-redes/ideas-semana/AAAA-MM-DD.md` en `main`. Si Nicolas dice «las ideas de la semana», leer el último. Archivos: 11-16, 11-23, 11-30, 12-07.

## Estado de los trabajos (11 dic 2026)
**Entregados a otro agente (esperan diseño/montaje o ya los vio Nicolas en la sesión de ellos; yo no veo el resultado):**
- **Reel «Intoxicación con alimentos en Navidad»** (≈ 35 s, Helenita con gorro): aprobado el 10 dic; voces `ali-1…ali-7` listas (298 créditos) en `marca/helenita/voces/reel-alimentos/`; Editor armándolo. Guion y caption (5 hashtags): `entregas/copies-redes/2026-12-10-guion-reel-intoxicacion-alimentos-navidad.md`. El de medicamentos y el post de Derechos Humanos/PQRS están **descartados/cancelados**.
- **Serie «¿Mito o verdad?» ep. 1** (4 mitos: 1, 2, 5 y 6; ≈ 75 s): aprobado; voces hechas (`marca/helenita/voces/serie-mito-o-verdad/`); Editor haciendo reel y plantilla. **Falta el día de publicación.** Siguientes: mitos 3, 4, 7, 8, 9, 10 (medicina general y vacunación) y 5 mitos de **ginecología aparte** (si Nicolas los pide). Archivo: `2026-11-25-serie-mito-o-verdad-ep1.md`.
- **Historia semanal de vacunas particulares** (variaciones A y B1–B3, WhatsApp 301 655 3822, sin sede, «No necesita orden médica»): enviada al Creativo para plantilla. Rotación A, B1, B2, B3. Archivo `2026-11-20-historia-vacunas-particulares.md`.
- **Historias de las 6 destacadas** (Nosotros 4, Citas 2 de apoyo, Servicios 5, Sedes 3, Vacunación 3, PQRS 2 de apoyo; sin Empresas): enviadas al Creativo. Archivo `2026-11-28-historias-destacadas.md`.
- **Vacunatón Navideña** (12 dic, presencial, gratuita, Valledupar, sin WhatsApp ni web, llevar carné y documento): post + historia + recordatorio en 2 variaciones (navideña y normal) con Helenita corazón con gorro; enviado al Creativo. Archivo `2026-11-26-vacunaton-navidena.md`.
- **Posts ya enviados al Creativo**: prematuro, EPOC, psicólogo (Ψ), 25N violencia contra la mujer, VIH/Sida (10 láminas, lazo rojo), Discapacidad y Día del Médico (3 dic, solo conmemorar), Noche de Velitas (tarjeta de saludo con Helenita con gorro, título «Que la luz de las velitas ilumine su hogar»).
- **Reels ya entregados al Editor**: 3 tutoriales de la página (recorrido, cita, PQRS), antibióticos v2.1 (música «The Corporate Upbeat» de Soundrider CC BY: el caption lleva el crédito).

**Borradores que Nicolas no ha cerrado:**
- Carrusel Noviembre Azul (v2, 6 láminas, sin PSA; caption y mensaje al Creativo listos): `2026-10-30-carrusel-noviembre-azul.md`; no sé si se hizo.
- Renovación del perfil de Instagram (nombre «Santa Helena IPS Valledupar», 2 bios, enlaces, destacadas, 3 posts de bienvenida): `2026-11-11-renovacion-perfil-instagram.md`; pendiente decisiones de Nicolas.
- Reel «Dengue y lluvias»: guion hecho (`2026-11-18-guion-reel-dengue-lluvias.md`), **cancelado por ahora**.
- Existe `2026-11-29-guion-reel-diciembre-saludable.md` (Helenita con gorro, aprobado el 29 nov); **no lo escribí yo**, lo dejó otra sesión; no tengo más datos.

## Dónde está lo demás
Voces y animaciones: `marca/helenita/` (CATALOGO.md, voces/, animaciones/navidad/). Referencia de motion graphics: `referencias/2026-11-19-reel-explicativo-motion/`. Manual de identidad: `marca/manual/manual-identidad-corporativa-2026.pdf`; logos: `marca/img/logos/`; fachadas: `marca/img/sedes/`.
