# Post ¡Feliz Navidad! (24 dic 2026) · BORRADOR

Pedido de JARVIS para Nicolas: 1080 × 1350, colores del manual, todo en Eras Bold. «¡Feliz Navidad!»,
«Gracias por dejarnos cuidar de su familia durante 20 años» (dato de `marca/marca.md`) y logo con «¡La Salud, nuestro compromiso!». Sin horarios.
- Imagen principal: Helenita poniendo la margarita con la S en la punta del árbol (Agente Helenita, `marca/helenita/imagenes/navidad/arbol-margarita.png` en main; copia en `fuente/img/`).
- Diseño: `fuente/post.html?img=...&modo=libre|marco` (libre = PNG transparente; marco = imagen con fondo, en recuadro blanco).
  `node fuente/capturar.js <img> <modo>` genera `post.png`.
- `post.png` / `post.jpg` y `caption.md`.
- 24 dic, v2 (Nicolas: «muy simple» y no le gustó la letra del título): título en Lobster (la letra navideña de la Vacunatón aprobada),
  frase «Santa Helena del Valle IPS le desea una», guirnalda de luces, esferas colgantes, resplandor detrás del árbol,
  copos, suelo de nieve y la frase de los 20 años en una tarjeta blanca. La v1 queda en `post-v1.jpg` y `fuente/post-v1.html`.
- 24 dic, v3 (Nicolas: «diseño nuevo, idea nueva»): «ventana navideña». Arco con borde dorado, cuentas de luces y moño;
  dentro, cielo de invierno con nieve y Helenita con el árbol. Título «Feliz» en Great Vibes (blanco) + «Navidad» en
  Playfair Display cursiva (amarillo); ambas letras son libres (OFL), van en `fuente/img/`. v2 en `post-v2.jpg` / `fuente/post-v2.html`.
- v3 «ventana» no le gustó. Nicolas eligió la idea «tarjeta elegante» y pidió varias versiones (`fuente/tarjeta.html?v=A|B|C`,
  `node fuente/capturar-tarjeta.js`): A asimétrica (título Playfair a la izquierda), B centrada con marco doble y letra
  manuscrita (Great Vibes), C título en Eras espaciado y franja azul abajo. Fondo blanco, detalles dorados finos.
- Nicolas eligió la A. Mejoras: sin la etiqueta «Santa Helena del Valle IPS…» arriba, 4 letras de título y 4 mensajes
  (`fuente/tarjeta-a.html?f=1..4&m=1..4`; `node fuente/capturar-tarjeta-a.js` → `tarjeta-A1..A4`):
  A1 Dancing Script · «Gracias por dejarnos cuidar de su familia durante 20 años.»
  A2 Cormorant Garamond · «Que esta Navidad llegue a su hogar con salud, paz y unión.»
  A3 Parisienne · «20 años cuidando a las familias del Cesar y La Guajira. Gracias por su confianza.»
  A4 Cinzel · «Gracias por confiarnos la salud de su familia. Le deseamos una Navidad llena de bendiciones.»
  Letras libres (OFL) en `fuente/img/`. Se puede combinar cualquier letra con cualquier mensaje.
- 24 dic, v4: Nicolas volvió a la v2 con otro mensaje: «20 años cuidando a las familias del Cesar y La Guajira. ¡Gracias por su confianza!»
  (`fuente/post-v4.html`; `node fuente/capturar-v4.js`). Dos opciones: `post-v4.jpg` (con «Santa Helena del Valle IPS le desea una»)
  y `post-v4-sin-linea.jpg`. Caption actualizado.
