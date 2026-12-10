#!/usr/bin/env python3
"""Reel «Prevenga la intoxicación con medicamentos» (Navidad) (9:16, 1080×1920, HyperFrames). Escribe fuentes/reel.html.
Guion aprobado por Nicolas (29-nov-2026): entregas/copies-redes/2026-11-29-guion-reel-diciembre-saludable.md.
Helenita con el gorro navideño, solo en el gancho y el cierre (voz en off en los consejos); teléfono y web solo en pantalla.
Fondo de la campaña de la Vacunatón (Creativo Instagram). Música: «Jingle Bells» – Kevin MacLeod (CC BY 4.0). Paleta del manual de marca; ilustraciones
en colores naturales. Fuentes Eras con licencia en assets/fonts/*.TTF (ignoradas por git).
Uso: python3 gen.py → cp fuentes/reel.html index.html → hyperframes check / render.
"""
import os, re, subprocess

AQUI = os.path.dirname(os.path.abspath(__file__))
AUD, TL, PISTAS = [], [], {}

# ---------- utilidades de audio y tiempos ----------
def dur(path):
    p = os.path.join(AQUI, path)
    if not os.path.exists(p):
        return None
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p],
                                capture_output=True, text=True).stdout)


def tramos_voz(path, d):
    r = subprocess.run(['ffmpeg', '-i', os.path.join(AQUI, path), '-af', 'silencedetect=noise=-38dB:d=0.16', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    ini = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r)]
    fin = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r)]
    tr, t = [], 0.0
    for a, b in zip(ini, fin + [d] * (len(ini) - len(fin))):
        if a - t > 0.08:
            tr.append((t, a))
        t = b
    if d - t > 0.08:
        tr.append((t, d))
    return tr


def tiempos_palabras(texto, d, audio):
    pal = texto.split()
    peso = [len(p) + 1.5 for p in pal]
    frases, cur = [], []
    for i, p in enumerate(pal):
        cur.append(i)
        if p[-1] in ',.:?!;':
            frases.append(cur); cur = []
    if cur:
        frases.append(cur)
    tr = tramos_voz(audio, d) if audio else []
    while tr and len(tr) > len(frases):
        k = min(range(len(tr) - 1), key=lambda j: tr[j + 1][0] - tr[j][1])
        tr[k:k + 2] = [(tr[k][0], tr[k + 1][1])]
    grupos = list(zip(frases, tr)) if tr and len(tr) == len(frases) else \
        [(list(range(len(pal))), (tr[0][0], tr[-1][1]) if tr else (0.05, d - 0.1))]
    out = [0.0] * len(pal)
    for idx, (a, b) in grupos:
        tot, t = sum(peso[i] for i in idx), a
        for i in idx:
            out[i] = t
            t += (b - a) * peso[i] / tot
    return list(zip(pal, out))


def pista_libre(ini, fin, base, n):
    for k in range(base, base + n):
        if PISTAS.get(k, -1) <= ini - 0.02:
            PISTAS[k] = fin
            return k
    PISTAS[base] = fin
    return base


def sfx(nombre, t, d=0.6, vol=0.3):
    k = pista_libre(t, t + d, 20, 8)
    AUD.append(f'<audio id="sfx{len(AUD)}" class="clip" src="assets/sfx/{nombre}.mp3" data-start="{t:.2f}" data-duration="{d:.2f}" data-track-index="{k}" data-volume="{vol}"></audio>')


def pop(sel, t, d=0.45, sonido=True, desde='{opacity:0,scale:0.4}', hasta='opacity:1,scale:1,x:0,y:0,rotation:0', ease='back.out(1.8)'):
    TL.append(f'tl.fromTo("{sel}", {desde}, {{{hasta},duration:{d},ease:"{ease}",immediateRender:false}}, {t:.2f});')
    if sonido:
        sfx('pop', t, 0.5, 0.22)


class Voz:
    """Una voz colocada en el tiempo, con sus palabras para subtítulos y anclas."""
    def __init__(self, nombre, texto, t, claves=()):
        ruta = f'assets/voz/{nombre}.mp3'
        d = dur(ruta)
        self.falta = d is None
        self.d = d if d else max(0.8, len(texto) / 14.0)
        self.t, self.texto, self.claves = t, texto, list(claves)
        self.pal = tiempos_palabras(texto, self.d, None if self.falta else ruta)
        if not self.falta:
            k = pista_libre(t, t + self.d, 2, 3)
            AUD.append(f'<audio id="v-{nombre}-{len(AUD)}" class="clip" src="{ruta}" data-start="{t:.2f}" data-duration="{self.d - 0.03:.2f}" data-track-index="{k}" data-volume="1"></audio>')
        self.nombre = nombre

    @property
    def fin(self):
        return self.t + self.d

    def W(self, palabra, k=0):
        hits = [tt for p, tt in self.pal if p.lower().strip('¿?¡!,.:;').startswith(palabra.lower())]
        return self.t + (hits[k] if len(hits) > k else hits[-1] if hits else 0)


# ---------- subtítulos palabra por palabra ----------
SUB = []


def subtitulos(v, hasta):
    pal = v.pal
    bloques, cur, largo = [], [], 0
    for j, (p, _) in enumerate(pal):
        if cur and largo + len(p) > 40:
            bloques.append(cur); cur, largo = [], 0
        cur.append(j); largo += len(p) + 1
        if p[-1] in '.?:' and largo > 14:
            bloques.append(cur); cur, largo = [], 0
    if cur:
        bloques.append(cur)

    def palabra(p, clave):
        if not clave:
            return p
        m = re.match(r'^([¿¡]*)(.*?)([,.:;?!]*)$', p)
        return f'{m.group(1)}<b class="k">{m.group(2)}</b>{m.group(3)}'
    for b, idx in enumerate(bloques):
        bid = f's{len(SUB)}'
        SUB.append(f'<div id="{bid}" class="sub">' + ''.join(
            f'<span id="{bid}-{j}" class="w">{palabra(pal[j][0], pal[j][0] in v.claves)}</span> ' for j in idx) + '</div>')
        t0 = v.t + pal[idx[0]][1]
        t1 = v.t + pal[bloques[b + 1][0]][1] if b + 1 < len(bloques) else hasta
        TL.append(f'tl.set("#{bid}", {{opacity:1}}, {t0 - 0.02:.2f});')
        TL.append(f'tl.set("#{bid}", {{opacity:0}}, {t1 - 0.02:.2f});')
        for j in idx:
            TL.append(f'tl.fromTo("#{bid}-{j}", {{opacity:0,y:14}}, {{opacity:1,y:0,duration:0.16,ease:"power2.out",immediateRender:false}}, {v.t + pal[j][1] - 0.04:.2f});')



# ---------- ilustraciones (SVG, colores naturales) ----------
PIEL, MADERA, VERDURA, ARROZ, POLLO = '#F2D3B3', '#9C6B3F', '#5BAA4A', '#F7F1E1', '#C9803C'


def svg(vb, inner):
    return f'<svg viewBox="{vb}">{inner}</svg>'


def estrella(cx, cy, r, color):
    import math
    pts = []
    for k in range(10):
        rr = r if k % 2 == 0 else r * 0.45
        a = -math.pi / 2 + k * math.pi / 5
        pts.append(f'{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}')
    return f'<polygon points="{" ".join(pts)}" fill="{color}"/>'


PLATO = svg('0 0 300 300',
            '<ellipse cx="150" cy="160" rx="140" ry="130" fill="#DDE6EC"/><ellipse cx="150" cy="150" rx="140" ry="130" fill="#FFFFFF"/>'
            '<ellipse cx="150" cy="150" rx="100" ry="92" fill="none" stroke="#E3EBF0" stroke-width="6"/>'
            f'<g fill="{ARROZ}" stroke="#E4D9BF" stroke-width="3">' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="16" ry="9" transform="rotate({r} {x} {y})"/>' for x, y, r in
                                                                       [(95, 120, 20), (120, 105, -15), (110, 135, 5), (135, 125, 35), (90, 150, -25), (125, 152, 10)]) + '</g>'
            f'<g fill="{VERDURA}">' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="24" ry="14" transform="rotate({r} {x} {y})"/>' for x, y, r in
                                              [(190, 110, -30), (210, 135, 20), (180, 140, 60)]) + '</g>'
            '<circle cx="200" cy="112" r="9" fill="#E5544B"/><circle cx="178" cy="132" r="8" fill="#E5544B"/>'
            f'<path d="M120 190 Q150 165 190 185 Q205 215 170 225 Q130 228 120 190 Z" fill="{POLLO}"/>'
            '<path d="M135 195 Q155 185 175 195" stroke="#A8652B" stroke-width="5" fill="none" stroke-linecap="round"/>')

SALERO = svg('0 0 100 140', '<path d="M24 40 H76 L84 128 Q84 136 76 136 H24 Q16 136 16 128 Z" fill="#FFFFFF" stroke="#C7D2DA" stroke-width="4"/>'
             '<path d="M22 40 Q22 10 50 10 Q78 10 78 40 Z" fill="#9AA7B1"/><circle cx="40" cy="24" r="3" fill="#5D6A73"/><circle cx="50" cy="20" r="3" fill="#5D6A73"/><circle cx="60" cy="24" r="3" fill="#5D6A73"/>'
             '<text x="50" y="100" text-anchor="middle" font-family="Eras Bold, sans-serif" font-size="26" fill="#0A2233">SAL</text>')
GOTA_GRASA = svg('0 0 100 140', '<path d="M50 10 C70 50 88 72 88 96 A38 38 0 0 1 12 96 C12 72 30 50 50 10 Z" fill="#F2C14E" stroke="#D9A32F" stroke-width="4"/>'
                 '<ellipse cx="36" cy="90" rx="8" ry="12" fill="#FFF3C4"/>')
AZUCAR = svg('0 0 140 120', '<g stroke="#D6DDE3" stroke-width="4" fill="#FFFFFF"><rect x="10" y="50" width="56" height="56" rx="6"/><rect x="74" y="50" width="56" height="56" rx="6"/><rect x="42" y="4" width="56" height="56" rx="6"/></g>'
             '<g fill="#E9EEF2"><circle cx="30" cy="70" r="3"/><circle cx="48" cy="88" r="3"/><circle cx="96" cy="72" r="3"/><circle cx="110" cy="90" r="3"/><circle cx="64" cy="24" r="3"/><circle cx="80" cy="40" r="3"/></g>')
FLECHA_ARRIBA = svg('0 0 80 100', '<path d="M40 6 L74 46 H52 V94 H28 V46 H6 Z" fill="#E5383B" stroke="#FFFFFF" stroke-width="5" stroke-linejoin="round"/>')
TENSIOMETRO = svg('0 0 120 120', '<circle cx="60" cy="60" r="52" fill="#FFFFFF" stroke="#1894D1" stroke-width="8"/>'
                  '<path d="M24 74 A40 40 0 0 1 96 74" fill="none" stroke="#E3EBF0" stroke-width="10"/>'
                  '<path d="M60 64 L88 40" stroke="#E5383B" stroke-width="7" stroke-linecap="round"/><circle cx="60" cy="64" r="8" fill="#0A2233"/>'
                  '')
GLUCOMETRO = svg('0 0 100 140', '<rect x="10" y="6" width="80" height="128" rx="18" fill="#FFFFFF" stroke="#1894D1" stroke-width="7"/>'
                 '<rect x="22" y="22" width="56" height="40" rx="6" fill="#DFF1FA"/>'
                 '<text x="50" y="50" text-anchor="middle" font-family="Eras Bold, sans-serif" font-size="20" fill="#E5383B">↑</text>'
                 '')

SOL = svg('0 0 200 200', ''.join(f'<rect x="96" y="6" width="8" height="34" rx="4" fill="#FFCC29" transform="rotate({k * 30} 100 100)"/>' for k in range(12))
          + '<circle cx="100" cy="100" r="54" fill="#FFCC29"/><circle cx="100" cy="100" r="44" fill="#FFE07A"/>')
VASO = svg('0 0 160 220', '<defs><clipPath id="cv"><path d="M22 20 L138 20 L122 206 Q121 214 112 214 H48 Q39 214 38 206 Z"/></clipPath></defs>'
           '<g clip-path="url(#cv)"><rect id="agua" x="0" y="214" width="160" height="200" fill="#7CC8EE"/></g>'
           '<path d="M22 20 L138 20 L122 206 Q121 214 112 214 H48 Q39 214 38 206 Z" fill="rgba(255,255,255,0.18)" stroke="#FFFFFF" stroke-width="7" stroke-linejoin="round"/>'
           '<path d="M44 40 L54 190" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" opacity="0.6"/>')
GOTA = svg('0 0 60 80', '<path d="M30 4 C42 26 54 40 54 54 A24 24 0 0 1 6 54 C6 40 18 26 30 4 Z" fill="#7CC8EE" stroke="#FFFFFF" stroke-width="4"/>')


def personita(x, y, s, cuerpo, pelo='#4A3426', canas=False):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<rect x="8" y="44" width="44" height="60" rx="18" fill="{cuerpo}"/>'
            f'<circle cx="30" cy="26" r="20" fill="{PIEL}"/>'
            f'<path d="M10 24 Q12 4 30 4 Q48 4 50 24 Q40 14 30 14 Q20 14 10 24 Z" fill="{"#D9D9D9" if canas else pelo}"/></g>')


FAMILIA_EDADES = svg('0 0 240 150', personita(10, 40, 1.0, '#5DB8E6') + personita(80, 70, 0.7, '#FFCC29', '#6B4A2E') + personita(150, 30, 1.1, '#1894D1', canas=True))

COPA = svg('0 0 120 200', '<path d="M20 14 H100 Q104 70 60 92 Q16 70 20 14 Z" fill="rgba(255,255,255,0.15)" stroke="#FFFFFF" stroke-width="6"/>'
           '<path d="M26 40 H94 Q92 70 60 84 Q28 70 26 40 Z" fill="#8E2B3B"/>'
           '<path d="M60 92 V170" stroke="#FFFFFF" stroke-width="7"/><path d="M30 178 H90" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round"/>')
PASTILLAS = svg('0 0 160 160', '<rect x="30" y="40" width="100" height="110" rx="14" fill="#C9822E" stroke="#FFFFFF" stroke-width="5"/>'
                '<rect x="24" y="14" width="112" height="34" rx="8" fill="#FFFFFF"/>'
                '<rect x="46" y="76" width="68" height="44" rx="6" fill="#FFFFFF"/><path d="M80 84 V112 M66 98 H94" stroke="#1894D1" stroke-width="7" stroke-linecap="round"/>')
CAPSULAS = svg('0 0 140 80', '<g transform="rotate(-20 40 40)"><rect x="10" y="26" width="60" height="28" rx="14" fill="#FFFFFF"/><rect x="40" y="26" width="30" height="28" rx="0" fill="#1894D1"/><path d="M56 26 H56 A14 14 0 0 1 56 54 H40 V26 Z" fill="#1894D1"/></g>'
               '<circle cx="104" cy="44" r="22" fill="#FFFFFF" stroke="#D6DDE3" stroke-width="3"/><path d="M90 44 H118" stroke="#D6DDE3" stroke-width="4"/>')
ALERTA = svg('0 0 100 90', '<path d="M50 6 L94 84 H6 Z" fill="#FFCC29" stroke="#FFFFFF" stroke-width="5" stroke-linejoin="round"/>'
             '<rect x="45" y="30" width="10" height="30" rx="4" fill="#0A2233"/><circle cx="50" cy="70" r="6" fill="#0A2233"/>')
CARRO = svg('0 0 200 120', '<path d="M20 76 L36 40 Q42 28 56 28 H136 Q150 28 158 40 L178 76 Z" fill="#1894D1"/>'
            '<rect x="10" y="70" width="180" height="32" rx="12" fill="#1894D1"/>'
            '<path d="M52 40 H96 V70 H40 Z M104 40 H140 L156 70 H104 Z" fill="#DFF1FA"/>'
            '<circle cx="54" cy="104" r="16" fill="#0A2233"/><circle cx="148" cy="104" r="16" fill="#0A2233"/>'
            '<circle cx="54" cy="104" r="6" fill="#B8C2CC"/><circle cx="148" cy="104" r="6" fill="#B8C2CC"/>')
EQUIS = svg('0 0 100 100', '<path d="M18 18 L82 82 M82 18 L18 82" stroke="#E5383B" stroke-width="15" stroke-linecap="round"/>')

PASTILLERO = svg('0 0 260 110', '<rect x="4" y="20" width="252" height="86" rx="16" fill="#1894D1"/>'
                 + ''.join(f'<rect x="{14 + k * 35}" y="32" width="29" height="62" rx="8" fill="#FFFFFF"/>' for k in range(7))
                 + ''.join(f'<circle cx="{28.5 + k * 35}" cy="70" r="8" fill="{["#FFCC29", "#E5544B", "#5BAA4A"][k % 3]}"/>' for k in range(7))
                 + ''.join(f'<text x="{28.5 + k * 35}" y="50" text-anchor="middle" font-family="Eras Bold, sans-serif" font-size="14" fill="#0A2233">{d}</text>' for k, d in enumerate('LMMJVSD')))
MALETA = svg('0 0 180 200', '<rect x="62" y="10" width="56" height="34" rx="12" fill="none" stroke="#6B4A2E" stroke-width="10"/>'
             f'<rect x="14" y="40" width="152" height="148" rx="22" fill="{MADERA}"/>'
             '<rect x="14" y="96" width="152" height="14" fill="#7E5530"/><rect x="40" y="40" width="12" height="148" fill="#7E5530"/><rect x="128" y="40" width="12" height="148" fill="#7E5530"/>')
FORMULA = svg('0 0 150 190', '<rect x="10" y="6" width="130" height="176" rx="12" fill="#FFFFFF" stroke="#D6DDE3" stroke-width="4"/>'
              '<text x="30" y="56" font-family="Eras Bold, sans-serif" font-size="38" fill="#1894D1">Rx</text>'
              + ''.join(f'<rect x="30" y="{78 + k * 22}" width="{90 - (k % 2) * 30}" height="9" rx="4" fill="#C7D2DA"/>' for k in range(4)))

AVION = svg('0 0 220 140', '<path d="M10 76 L200 40 Q216 38 214 52 Q212 62 196 66 L40 96 Z" fill="#FFFFFF"/>'
            '<path d="M96 60 L60 10 H84 L140 52 Z M70 88 L56 126 H76 L110 82 Z" fill="#DDE6EC"/>'
            '<path d="M24 74 L14 46 H28 L46 72 Z" fill="#1894D1"/>' + ''.join(f'<circle cx="{120 + k * 18}" cy="{56 - k * 3.4:.1f}" r="4" fill="#1894D1"/>' for k in range(4)))
JERINGA = svg('0 0 200 80', '<rect x="40" y="24" width="110" height="34" rx="6" fill="#FFFFFF" stroke="#C7D2DA" stroke-width="4"/>'
              '<rect x="44" y="28" width="60" height="26" rx="4" fill="#7CC8EE"/><rect x="150" y="34" width="40" height="14" rx="4" fill="#9AA7B1"/>'
              '<rect x="20" y="18" width="20" height="46" rx="5" fill="#9AA7B1"/><rect x="4" y="36" width="16" height="10" fill="#9AA7B1"/>'
              '<path d="M190 41 H200" stroke="#5D6A73" stroke-width="3"/>')
CARNET = svg('0 0 180 130', '<rect x="6" y="6" width="168" height="118" rx="14" fill="#FFFFFF" stroke="#1894D1" stroke-width="6"/>'
             '<rect x="6" y="6" width="168" height="32" rx="12" fill="#1894D1"/>'
             '<text x="90" y="30" text-anchor="middle" font-family="Eras Bold, sans-serif" font-size="17" fill="#FFFFFF">VACUNAS</text>'
             + ''.join(f'<path d="M24 {58 + k * 22} l8 8 l14 -14" fill="none" stroke="#2ECC71" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
                       f'<rect x="56" y="{56 + k * 22}" width="{96 - k * 20}" height="9" rx="4" fill="#C7D2DA"/>' for k in range(3)))
ESFERA = lambda c: svg('0 0 100 120', f'<rect x="40" y="4" width="20" height="16" rx="3" fill="#B8C2CC"/><circle cx="50" cy="66" r="44" fill="{c}"/>'
                                      '<ellipse cx="34" cy="50" rx="12" ry="8" fill="#FFFFFF" opacity="0.6"/>')


# ---------- reel «Diciembre saludable con Helenita» ----------
GANCHO = 'Diciembre es para disfrutar… pero su salud no se va de vacaciones. Le cuento 5 cosas que sí o sí debe tener en cuenta.'
CIERRE = 'Antes de las fiestas, agende su control. Santa Helena del Valle IPS: ¡La Salud, nuestro compromiso!'
WHATSAPP, WEB = '311 339 8988', 'www.santahelenadelvalleips.com'

# Cada objeto: (id, svg, x, y, ancho, alto, palabra en que aparece, entrada)
CONSEJOS = [
    dict(n=1, titulo='Alimentación', voz='dic-1', anim='hablar',
         texto='Las comidas de temporada suelen ser altas en sal, grasa y azúcar. Si usted tiene hipertensión arterial o diabetes, estos excesos pueden elevar su presión y su glucosa. Modere las porciones y no se salte comidas.',
         claves=['sal,', 'grasa', 'azúcar.', 'presión', 'glucosa.', 'Modere', 'porciones'],
         chips=[('Modere las porciones', 'Modere'), ('No se salte comidas', 'salte')]),
    dict(n=2, titulo='Hidratación', voz='dic-2', anim='hablar',
         texto='Con el calor de la región, la deshidratación aparece rápido, sobre todo en niños y adultos mayores. Beba agua con frecuencia, aunque no sienta sed.',
         claves=['calor', 'deshidratación', 'niños', 'adultos', 'mayores.', 'agua'],
         chips=[('Beba agua con frecuencia', 'Beba'), ('Aunque no sienta sed', 'sed')]),
    dict(n=3, titulo='Alcohol y medicamentos', voz='dic-3', anim='hablar',
         texto='El alcohol puede interactuar con medicamentos como analgésicos, antibióticos, antihipertensivos y los que controlan la glucosa, y reducir su efecto o causar reacciones. Consulte a su médico antes de combinarlos y, si toma, no conduzca.',
         claves=['alcohol', 'medicamentos', 'reacciones.', 'médico', 'conduzca.'],
         chips=[('Consulte a su médico antes de combinarlos', 'Consulte'), ('Si toma, no conduzca', 'conduzca')]),
    dict(n=4, titulo='Tratamientos crónicos', voz='dic-4', anim='hablar',
         texto='Si está en tratamiento, no lo suspenda ni cambie la dosis durante las fiestas o los viajes. Lleve sus medicamentos en el equipaje de mano, con su fórmula médica.',
         claves=['suspenda', 'dosis', 'equipaje', 'mano,', 'fórmula'],
         chips=[('No lo suspenda ni cambie la dosis', 'suspenda'), ('Medicamentos y fórmula en el equipaje de mano', 'equipaje')]),
    dict(n=5, titulo='Vacunas antes de viajar', voz='dic-5', anim='hablar',
         texto='Si va a viajar, revise que su esquema de vacunación esté al día, en especial influenza y, según el destino, fiebre amarilla.',
         claves=['viajar,', 'esquema', 'día,', 'influenza', 'fiebre', 'amarilla.'],
         chips=[('Esquema de vacunación al día', 'esquema')]),
]


def obj(id_, contenido, x, y, w, h=None, cls=''):
    alto = f'height:{h}px;' if h else ''
    return f'<div id="{id_}" class="obj {cls}" style="left:{x}px;top:{y}px;width:{w}px;{alto}">{contenido}</div>'


def tag(id_, x, y, texto, color='#FFF212'):
    return f'<div id="{id_}" class="obj tag" style="left:{x}px;top:{y}px;border-color:{color};color:{color}">{texto}</div>'


def ilustracion(n, v, sid):
    """HTML y animaciones de la ilustración de cada consejo, al ritmo de su voz v."""
    p = lambda s: f'#{sid}-{s}'
    if n == 1:
        h = (obj(f'{sid}-plato', PLATO, 330, 700, 420, 420) + obj(f'{sid}-sal', SALERO, 90, 740, 130, 182)
             + obj(f'{sid}-gra', GOTA_GRASA, 860, 720, 120, 168) + obj(f'{sid}-azu', AZUCAR, 800, 940, 190, 163)
             + tag(f'{sid}-t1', 80, 940, 'SAL') + tag(f'{sid}-t2', 850, 900, 'GRASA') + tag(f'{sid}-t3', 790, 1110, 'AZÚCAR')
             + obj(f'{sid}-ten', TENSIOMETRO, 70, 760, 230, 230) + obj(f'{sid}-f1', FLECHA_ARRIBA, 240, 720, 80, 100)
             + obj(f'{sid}-glu', GLUCOMETRO, 820, 740, 150, 210) + obj(f'{sid}-f2', FLECHA_ARRIBA, 890, 690, 80, 100)
             + tag(f'{sid}-t4', 60, 1010, 'PRESIÓN', '#FFFFFF') + tag(f'{sid}-t5', 790, 970, 'GLUCOSA', '#FFFFFF'))
        pop(p('plato'), v.t - 0.3, 0.55)
        for a, b, w in [('sal', 't1', 'sal'), ('gra', 't2', 'grasa'), ('azu', 't3', 'azúcar')]:
            pop(p(a), v.W(w) - 0.15, 0.4)
            pop(p(b), v.W(w) + 0.05, 0.3, sonido=False)
        th = v.W('hipertensión') - 0.2
        TL.append(f'tl.to(["{p("sal")}","{p("gra")}","{p("azu")}","{p("t1")}","{p("t2")}","{p("t3")}"], {{opacity:0,scale:0.6,duration:0.3}}, {th:.2f});')
        pop(p('ten'), th + 0.2, 0.45)
        pop(p('t4'), th + 0.4, 0.3, sonido=False)
        pop(p('glu'), v.W('diabetes') - 0.1, 0.45)
        pop(p('t5'), v.W('diabetes') + 0.1, 0.3, sonido=False)
        pop(p('f1'), v.W('presión') - 0.1, 0.4, desde='{opacity:0,y:60}', ease='back.out(2)')
        pop(p('f2'), v.W('glucosa') - 0.1, 0.4, desde='{opacity:0,y:60}', ease='back.out(2)')
        tm = v.W('Modere') - 0.2
        TL.append(f'tl.to(["{p("ten")}","{p("glu")}","{p("f1")}","{p("f2")}","{p("t4")}","{p("t5")}"], {{opacity:0,scale:0.6,duration:0.3}}, {tm:.2f});')
        TL.append(f'tl.to("{p("plato")}", {{scale:0.72,duration:0.6,ease:"power2.inOut"}}, {tm + 0.2:.2f});')
    elif n == 2:
        h = (obj(f'{sid}-sol', SOL, 720, 620, 240, 240) + obj(f'{sid}-vaso', VASO, 420, 720, 260, 357)
             + ''.join(obj(f'{sid}-g{k}', GOTA, x, y, 60, 80) for k, (x, y) in enumerate([(720, 900), (780, 1000), (700, 1050)]))
             + obj(f'{sid}-fam', FAMILIA_EDADES, 60, 860, 330, 206)
             + tag(f'{sid}-t1', 90, 1080, 'NIÑOS Y ADULTOS MAYORES', '#FFFFFF'))
        pop(p('sol'), v.t - 0.2, 0.6)
        TL.append(f'tl.fromTo("{p("sol")}", {{rotation:0}}, {{rotation:60,duration:{v.d + 1:.2f},ease:"none",immediateRender:false}}, {v.t:.2f});')
        pop(p('vaso'), v.W('deshidratación') - 0.3, 0.45)
        for k in range(3):
            pop(p(f'g{k}'), v.W('rápido') - 0.2 + k * 0.15, 0.35, sonido=(k == 0))
        pop(p('fam'), v.W('niños') - 0.2, 0.45)
        pop(p('t1'), v.W('mayores') - 0.1, 0.3, sonido=False)
        tb = v.W('Beba')
        TL.append(f'tl.fromTo("{p("vaso")} #agua", {{attr:{{y:214}}}}, {{attr:{{y:60}},duration:1.6,ease:"power1.inOut",immediateRender:false}}, {tb - 0.1:.2f});')
        sfx('sparkle', tb, 1.5, 0.25)
    elif n == 3:
        h = (obj(f'{sid}-copa', COPA, 200, 710, 170, 283) + f'<div id="{sid}-mas" class="obj signo" style="left:415px;top:780px">+</div>'
             + obj(f'{sid}-pas', PASTILLAS, 530, 720, 220, 220) + obj(f'{sid}-cap', CAPSULAS, 790, 820, 190, 109)
             + obj(f'{sid}-ale', ALERTA, 370, 1010, 170, 153) + tag(f'{sid}-t1', 560, 1060, 'REACCIONES', '#FFCC29')
             + obj(f'{sid}-car', CARRO, 330, 760, 420, 252) + obj(f'{sid}-x', EQUIS, 420, 720, 260, 260))
        pop(p('copa'), v.W('alcohol') - 0.2, 0.45, desde='{opacity:0,scale:0.4,x:300}', hasta='opacity:1,scale:1,x:300')
        TL.append(f'tl.to("{p("copa")}", {{x:0,duration:0.5,ease:"power3.inOut"}}, {v.W("interactuar") - 0.35:.2f});')
        pop(p('mas'), v.W('interactuar') - 0.1, 0.3, sonido=False)
        pop(p('pas'), v.W('medicamentos') - 0.15, 0.45)
        pop(p('cap'), v.W('analgésicos') - 0.1, 0.4)
        pop(p('ale'), v.W('reacciones') - 0.15, 0.45)
        pop(p('t1'), v.W('reacciones') + 0.1, 0.3, sonido=False)
        tc = v.W('toma') - 0.3
        TL.append(f'tl.to(["{p("copa")}","{p("mas")}","{p("pas")}","{p("cap")}","{p("ale")}","{p("t1")}"], {{opacity:0,scale:0.6,duration:0.3}}, {tc:.2f});')
        pop(p('car'), tc + 0.2, 0.45, desde='{opacity:0,x:-300}', ease='power3.out')
        pop(p('x'), v.W('conduzca') - 0.05, 0.35)
    elif n == 4:
        h = (obj(f'{sid}-pst', PASTILLERO, 80, 730, 520, 220) + tag(f'{sid}-t1', 110, 975, 'SIN SUSPENDER', '#FFFFFF')
             + obj(f'{sid}-mal', MALETA, 640, 740, 230, 256) + obj(f'{sid}-for', FORMULA, 780, 860, 150, 190)
             + tag(f'{sid}-t2', 590, 1060, 'EQUIPAJE DE MANO', '#FFFFFF'))
        pop(p('pst'), v.W('tratamiento') - 0.2, 0.5, desde='{opacity:0,scale:0.4,x:200}', hasta='opacity:1,scale:1,x:200')
        pop(p('t1'), v.W('suspenda'), 0.3, sonido=False, desde='{opacity:0,scale:0.4,x:200}', hasta='opacity:1,scale:1,x:200')
        TL.append(f'tl.to(["{p("pst")}","{p("t1")}"], {{x:0,duration:0.5,ease:"power3.inOut"}}, {v.W("viajes") - 0.45:.2f});')
        pop(p('mal'), v.W('viajes') - 0.2, 0.45)
        pop(p('t2'), v.W('equipaje') - 0.05, 0.3, sonido=False)
        pop(p('for'), v.W('fórmula') - 0.15, 0.45, desde='{opacity:0,y:60,rotation:-20}', hasta='opacity:1,y:0,rotation:8,scale:1', ease='back.out(1.6)')
    else:
        h = (obj(f'{sid}-avi', AVION, 80, 720, 360, 229) + obj(f'{sid}-car', CARNET, 560, 720, 360, 260)
             + obj(f'{sid}-jer', JERINGA, 110, 990, 330, 132)
             + tag(f'{sid}-t1', 500, 1000, 'INFLUENZA', '#FFFFFF') + tag(f'{sid}-t2', 500, 1065, 'FIEBRE AMARILLA', '#FFCC29')
             + f'<div id="{sid}-t3" class="obj nota-p" style="left:500px;top:1130px">según el destino</div>')
        pop(p('avi'), v.t - 0.2, 0.8, desde='{opacity:0,x:-200,y:160,rotation:12}', hasta='opacity:1,x:240,y:0,rotation:-6,scale:1.1', ease='power3.out')
        TL.append(f'tl.to("{p("avi")}", {{x:0,rotation:0,scale:1,duration:0.55,ease:"power3.inOut"}}, {v.W("esquema") - 0.6:.2f});')
        sfx('whoosh', v.t - 0.2, 0.6, 0.25)
        pop(p('car'), v.W('esquema') - 0.15, 0.45)
        pop(p('jer'), v.W('influenza') - 0.3, 0.45, desde='{opacity:0,x:-120}', ease='power3.out')
        pop(p('t1'), v.W('influenza') - 0.05, 0.35, sonido=False)
        pop(p('t2'), v.W('fiebre') - 0.05, 0.35)
        pop(p('t3'), v.W('fiebre') + 0.3, 0.3, sonido=False)
    return h


CAJAS = {1: (60, 1000, 700, 1150), 2: (60, 1010, 610, 1110), 3: (190, 990, 700, 1170), 4: (80, 970, 730, 1070), 5: (80, 920, 720, 1130)}


def construir():
    H, tramos_h, faltan = [], [], []
    # Gancho
    vg = Voz('dic-gancho-boca-audio', GANCHO, 0.15, ['Diciembre', 'salud', 'vacaciones.', '5', 'cosas'])
    BOCA_G, BOCA_C = 8.36, 7.08  # duración de los clips con boca sincronizada
    fin = vg.t + BOCA_G + 0.3
    subtitulos(vg, fin - 0.1)
    H.append(f'<div class="esc" id="e0"><div id="g-tit" class="obj gtit">Diciembre<br><span>saludable</span></div>'
             f'<div id="g-five" class="obj gfive"><b>5</b> cosas que debe tener en cuenta</div></div>')
    TL.append('tl.set("#e0", {opacity:1}, 0);')
    pop('#g-tit', 0.2, 0.7, desde='{opacity:0,scale:0.3,rotation:-8}', hasta='opacity:1,scale:1,rotation:-3', ease='back.out(1.5)')
    sfx('sparkle', 0.2, 1.5, 0.35)
    pop('#g-five', vg.W('cuento') - 0.1, 0.5)
    tramos_h.append((vg.t, vg.t + BOCA_G, 'dic-gancho-boca'))
    TL.append(f'tl.to("#e0", {{opacity:0,x:-160,duration:0.3,ease:"power2.in"}}, {fin - 0.3:.2f});')
    if vg.falta:
        faltan.append('dic-gancho-boca-audio')
    t = fin

    for c in CONSEJOS:
        sid = f'e{c["n"]}'
        ini = t
        v = Voz(c['voz'] + '-r', c['texto'], ini + 0.35, c['claves'])  # voz en off un 8 % más rápida
        if v.falta:
            faltan.append(c['voz'])
        fin = v.fin + 0.75
        subtitulos(v, fin - 0.15)
        chips = ''.join(f'<div id="{sid}-c{k}" class="obj chip" style="top:{1290 + k * 140}px"><i>✓</i><span>{txt}</span></div>' for k, (txt, _) in enumerate(c['chips']))
        x0, x1, y0, y1 = CAJAS[c['n']]
        sc = min(1000 / (x1 - x0), 560 / (y1 - y0), 1.4)
        tx, ty = 540 - sc * (x0 + x1) / 2, 975 - sc * (y0 + y1) / 2
        H.append(f'<div class="esc" id="{sid}"><div id="{sid}-tit" class="obj ctit"><b>{c["n"]}</b><span>{c["titulo"]}</span></div>'
                 f'<div class="zoom" id="{sid}-z"><div class="lienzo" style="transform:translate({tx:.0f}px,{ty:.0f}px) scale({sc:.3f})">' + ilustracion(c['n'], v, sid) + '</div></div>' + chips + '</div>')
        TL.append(f'tl.fromTo("#{sid}", {{opacity:0,x:220}}, {{opacity:1,x:0,duration:0.35,ease:"power3.out",immediateRender:false}}, {ini - 0.05:.2f});')
        TL.append(f'tl.fromTo("#{sid}-z", {{scale:0.96}}, {{scale:1.07,duration:{fin - ini:.2f},ease:"none",immediateRender:false}}, {ini:.2f});')
        sfx('whoosh-short', ini - 0.05, 0.5, 0.2)
        TL.append(f'tl.to("#{sid}", {{opacity:0,x:-160,duration:0.32,ease:"power2.in"}}, {fin - 0.3:.2f});')
        pop(f'#{sid}-tit', ini + 0.1, 0.5, desde='{opacity:0,scale:0.5,y:-40}', ease='back.out(1.7)')
        TL.append(f'tl.set("#cnt{c["n"]}", {{opacity:1}}, {ini + 0.05:.2f});')
        TL.append(f'tl.fromTo("#cnt{c["n"]}", {{scale:1.5}}, {{scale:1,duration:0.35,ease:"back.out(2)",immediateRender:false}}, {ini + 0.05:.2f});')
        if c['n'] > 1:
            TL.append(f'tl.set("#cnt{c["n"] - 1}", {{opacity:0}}, {ini + 0.05:.2f});')
        for k, (_, ancla) in enumerate(c['chips']):
            pop(f'#{sid}-c{k}', v.W(ancla) - 0.2, 0.4, sonido=False, desde='{opacity:0,x:80}', ease='power3.out')
            sfx('chime', v.W(ancla) - 0.2, 1.0, 0.2)
        t = fin

    # Cierre
    ini = t
    vc = Voz('dic-cierre-boca-audio', CIERRE, ini + 0.5, ['control.', 'Salud,', 'compromiso!'])
    if vc.falta:
        faltan.append('dic-cierre')
    fin = vc.fin + 1.9
    subtitulos(vc, fin - 0.1)
    H.append('<div class="esc" id="ec"><img id="c-logo" class="obj" src="assets/img/logo-lema.png" alt="Santa Helena del Valle IPS" />'
             '<div id="c-txt" class="obj ctxt">Antes de las fiestas, <b>agende su control</b></div>'
             f'<div id="c-web" class="obj cweb">{WEB}</div><div id="c-wa" class="obj wa">WhatsApp {WHATSAPP}</div></div>')
    TL.append(f'tl.fromTo("#ec", {{opacity:0,x:160}}, {{opacity:1,x:0,duration:0.45,ease:"power3.out",immediateRender:false}}, {ini - 0.05:.2f});')
    TL.append(f'tl.to("#progreso", {{opacity:0,duration:0.3}}, {ini - 0.1:.2f});')
    pop('#c-logo', ini + 0.15, 0.6)
    pop('#c-txt', vc.W('agende') - 0.2, 0.4, sonido=False, desde='{opacity:0,y:30}', ease='power3.out')
    pop('#c-web', vc.W('control') - 0.1, 0.5)
    pop('#c-wa', vc.W('control') + 0.35, 0.45, sonido=False, desde='{opacity:0,y:20}', ease='power3.out')
    TL.append(f'tl.to("#c-logo", {{scale:1.06,yoyo:true,repeat:1,duration:0.35}}, {vc.W("Santa"):.2f});')
    sfx('sparkle', vc.W('compromiso'), 1.5, 0.3)
    t_cor = vc.W('Santa') - 0.2
    tramos_h.append((vc.t, vc.t + BOCA_C, 'dic-cierre-boca'))
    tramos_h.append((vc.t + BOCA_C, fin, 'corazon'))
    total = fin

    HEL = []
    for a, b, anim in tramos_h:
        n = 0
        trozo = 99.0 if anim.endswith('-boca') else 5.0  # el clip con boca va entero, sin cortes
        while (b - a) - n * trozo > 0.05:
            seg = min(trozo, (b - a) - n * trozo)
            HEL.append(f'<video id="h{len(HEL)}" class="anim clip" src="assets/helenita/{anim}.webm" data-start="{a + n * trozo:.2f}" data-duration="{seg:.2f}" data-track-index="5" muted playsinline></video>')
            n += 1
    TL.insert(0, 'tl.fromTo("#guia", {opacity:0,y:120}, {opacity:1,y:0,duration:0.6,ease:"power3.out",immediateRender:false}, 0.1);')
    TL.append(f'tl.fromTo("#nieve", {{y:-1920}}, {{y:0,duration:18,ease:"none",repeat:{int(total / 18) + 1},immediateRender:false}}, 0);')
    TL.append(f'tl.fromTo("#esferas", {{rotation:-0.6}}, {{rotation:0.6,duration:2.2,yoyo:true,repeat:{int(total / 2.2)},ease:"sine.inOut",immediateRender:false}}, 0);')
    # Helenita solo en el gancho y el cierre: sale durante los consejos
    TL.append(f'tl.to("#guia", {{opacity:0,y:260,duration:0.4,ease:"power2.in"}}, {tramos_h[0][1] - 0.45:.2f});')
    TL.append(f'tl.to("#guia", {{opacity:1,y:0,duration:0.5,ease:"power3.out"}}, {tramos_h[1][0] - 0.1:.2f});')
    AUD.append(f'<audio id="musica" class="clip" src="assets/bgm/jingle-bells.mp3" data-start="0" data-duration="{total:.2f}" data-track-index="12" data-volume="0.06" data-fade-in="0.5" data-fade-out="2.5"></audio>')
    escenas_ini = vg.fin + 0.4
    dots = ''.join(f'<b id="cnt{k + 1}">{k + 1}/{len(CONSEJOS)}</b>' for k in range(len(CONSEJOS)))
    css = open(os.path.join(AQUI, 'estilo.css'), encoding='utf-8').read()
    doc = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>{css}</style>
</head>
<body>
<!-- Diciembre saludable con Helenita · generado con gen.py -->
<div id="root" data-composition-id="reel" data-start="0" data-duration="{total:.2f}" data-width="1080" data-height="1920" data-layout-allow-overflow>
<img id="fondo" src="assets/img/capa-1-degradado.png" alt="" />
<div id="nieve"><img src="assets/img/capa-2-nieve.png" alt="" /><img src="assets/img/capa-2-nieve.png" alt="" /></div>
<img id="esferas" src="assets/img/capa-3-esferas-estrellas.png" alt="" />
{''.join(H)}
<div id="progreso"><span>DICIEMBRE SALUDABLE</span><em>{dots}</em></div>
{chr(10).join(SUB)}
<div id="guia">{''.join(HEL)}</div>
{chr(10).join(AUD)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
tl.fromTo("#progreso", {{opacity:0}}, {{opacity:1,duration:0.4,immediateRender:false}}, {escenas_ini:.2f});
{chr(10).join(TL)}
window.__timelines["reel"] = tl;
</script>
</body>
</html>
'''
    open(os.path.join(AQUI, 'fuentes/reel.html'), 'w', encoding='utf-8').write(doc)
    print(f'reel.html · {total:.1f} s · voces que faltan: {faltan}')


construir()
