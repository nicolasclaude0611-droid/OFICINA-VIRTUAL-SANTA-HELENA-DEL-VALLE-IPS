# Vacunatón Navideña · Jornada Nacional de Vacunación (sábado 12 dic 2026)

Encargo directo del Agente Copies Redes con texto aprobado por Nicolas
(`entregas/copies-redes/2026-11-26-vacunaton-navidena.md`, rama agente/copies-redes). Borrador.

- Dos variaciones: `A/` navideña (navy, rojo, verde pino, dorado, nieve, esferas y estrellas suaves) y
  `B/` colores de la marca según el manual (degradado azul, amarillo #FFF212; el gorro es lo único navideño).
- Cada una: `post.png` (1080 × 1350), `historia-1/2/3.png` (1080 × 1920) y `recordatorio-viernes-11.png`.
  `vista-A.png` y `vista-B.png`: resumen. Sin WhatsApp ni web (jornada presencial).
- Letra Eras (manual) y Lobster en el título de la A. Diseño: `fuente/piezas.html?v=A&p=post` (p = post, h1, h2,
  h3, rec); `node fuente/capturar.js` rehace todo.
- Helenita: archivo oficial del Agente Helenita (`marca/helenita/animaciones/navidad/corazon-cuadro.png`, corazón con
  gorro, 26 nov). Para una historia animada está `corazon.webm` en esa misma carpeta.
- Historias: Helenita más grande y pegada al borde inferior (pedido de Nicolas); también en la pantalla 2.
- Gorro subido para que se vean las cejas (pedido de Nicolas): `fuente/img/helenita-navidad.png` es un montaje fijo
  (corazón + gorro de la web) con el gorro más arriba que en el archivo del Agente Helenita.
- Pantalla 2: sello «GRATIS para toda la familia» abajo a la izquierda. Pantallas 3 y recordatorio: tarjeta
  «Lleve: carné de vacunación · documento de identidad» con íconos.
- Gorro (versión final del montaje): centrado en la cabeza, ala curvada que baja a los lados, sombra suave sobre el flequillo y color armonizado. Script: `fuente/gorro-montaje.py` (parámetros 368 77 168 0 18).

## Estado
Nicolas eligió la **variación A (navideña)** el 29 nov 2026. Subida a Drive:
- «01 Posts / 2026-11 Noviembre / 2026-11-26 Vacunatón Navideña»: post + caption (documento de Google).
- «03 Historias / 2026-11 Noviembre / 2026-11-26 Vacunatón Navideña»: historias 1, 2 y 3 + recordatorio del viernes 11 dic.
La variación B queda solo en el repositorio (no aprobada).

## Carrusel (9 dic 2026) · BORRADOR
Pedido de Nicolas vía JARVIS: convertir el post aprobado en carrusel. `carrusel/lamina-1.png` = post aprobado (sin cambios); `lamina-2.png` vacunas por grupo (menores de 6, 9 a 17, mujeres 10 a 49, gestantes); (ver abajo: quedó en 2 láminas). Neumococo una sola vez. Diseño: `fuente/piezas.html?v=A&p=car2|car3`; `node fuente/capturar-carrusel.js`.
- 9 dic: Nicolas confirmó que mayores de 60 ya NO van (sin influenza). Se quitó de las láminas 1 y 3 (`sin60=1`); la lámina 1 del carrusel se vuelve a generar sin ese grupo. Los PNG ya aprobados de `A/` no se tocaron.
- 9 dic: Nicolas pidió SOLO DOS láminas y que la lista de vacunas no pareciera de IA: lámina 2 = tabla sobria (grupo en dorado a la izquierda, vacunas a la derecha, líneas finas doradas), con fecha, hora, lugar, «Lleve…» y web al pie. Se eliminó la lámina 3.
- Aprobado; Nicolas lo subió a Drive el 9 dic 2026.
- 10 dic: historias de recordatorio con web, sin mayores de 60: `recordatorios/historia-viernes-11.png` y `historia-sabado-12.png` (`fuente/piezas.html?v=A&p=rec2|hoy`; `node fuente/capturar-recordatorios.js`). BORRADOR.
