#!/usr/bin/env python3
"""Reel «Prevención de la intoxicación con alimentos en Navidad» (9:16, 1080×1920, HyperFrames). Escribe fuentes/reel.html.
Guion aprobado por Nicolas (10-dic-2026): entregas/copies-redes/2026-12-10-guion-reel-intoxicacion-alimentos-navidad.md.
Helenita con el gorro navideño en todo el reel; teléfono y web solo en pantalla. Fondo navy con nieve, luces y esferas doradas
(sin colores de campaña). Música: «Jingle Bells» – Kevin MacLeod (CC BY 4.0). Ilustraciones en colores naturales. Fuentes Eras con licencia en assets/fonts/*.TTF (ignoradas por git).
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



# ---------- reel «Prevención de la intoxicación con alimentos en Navidad» ----------
from comida import NEVERA, MANOS, RELOJ, PERNIL, TAMAL, BUNUELOS, NATILLA, OLLA, MESA

WHATSAPP, WEB = '311 339 8988', 'www.santahelenadelvalleips.com'
DORADO = '#F2C94C'

ENSALADA = svg('0 0 200 130', '<path d="M10 50 H190 Q186 120 100 124 Q14 120 10 50 Z" fill="#FFFFFF" stroke="#DDE6EC" stroke-width="4"/>'
               '<ellipse cx="100" cy="50" rx="90" ry="22" fill="#F7F1E1"/>' + ''.join(
                   f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in
                   [(60, 46, 12, '#F2C14E'), (90, 40, 10, '#E5544B'), (120, 48, 12, '#5BAA4A'), (145, 42, 9, '#F2C14E'), (75, 56, 8, '#5BAA4A'), (110, 58, 9, '#FFFFFF')]))
TERMOMETRO = svg('0 0 80 240', '<rect x="26" y="10" width="28" height="180" rx="14" fill="#FFFFFF" stroke="#C7D2DA" stroke-width="5"/>'
                 '<circle cx="40" cy="200" r="30" fill="#E5383B" stroke="#FFFFFF" stroke-width="5"/>'
                 '<rect id="merc" x="33" y="150" width="14" height="52" rx="7" fill="#E5383B"/>'
                 + ''.join(f'<rect x="56" y="{40 + k * 28}" width="12" height="4" rx="2" fill="#C7D2DA"/>' for k in range(5)))
ONDAS = svg('0 0 300 120', ''.join(f'<path d="M{x} 110 q-16 -20 0 -40 q16 -20 0 -40" fill="none" stroke="#FFCC29" stroke-width="7" stroke-linecap="round" opacity="0.85"/>' for x in (60, 150, 240)))
SOBRAS = svg('0 0 140 100', '<rect x="10" y="30" width="120" height="64" rx="12" fill="#DFF1FA" stroke="#1894D1" stroke-width="5"/>'
             '<rect x="4" y="18" width="132" height="18" rx="8" fill="#1894D1"/><circle cx="50" cy="64" r="14" fill="#D9A25A"/><rect x="72" y="52" width="40" height="24" rx="6" fill="#B07A45"/>')
SARTEN = svg('0 0 280 140', '<ellipse cx="110" cy="80" rx="100" ry="46" fill="#3B4650"/><ellipse cx="110" cy="72" rx="88" ry="36" fill="#55636E"/>'
             '<rect x="200" y="64" width="76" height="16" rx="8" fill="#2B333A"/>'
             '<path d="M60 72 Q110 40 160 72 Q110 96 60 72 Z" fill="#8A4B22"/><path d="M80 68 Q110 54 140 68" stroke="#B5652B" stroke-width="6" fill="none" stroke-linecap="round"/>'
             + ''.join(f'<path d="M{x} 24 q-10 -10 0 -20" fill="none" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" opacity="0.8"/>' for x in (80, 110, 140)))
CARRITO = svg('0 0 260 220', '<path d="M30 60 H230 L210 20 H50 Z" fill="#F2C94C"/>' + ''.join(f'<path d="M{50 + k * 40} 20 L{40 + k * 40} 60 H{80 + k * 40} L{90 + k * 40} 20 Z" fill="#FFFFFF" opacity="0.7"/>' for k in range(4))
              + '<rect x="40" y="70" width="180" height="96" rx="10" fill="#1894D1"/><rect x="56" y="86" width="148" height="40" rx="6" fill="#DFF1FA"/>'
              '<circle cx="80" cy="186" r="22" fill="#0A2233"/><circle cx="180" cy="186" r="22" fill="#0A2233"/><circle cx="80" cy="186" r="8" fill="#B8C2CC"/><circle cx="180" cy="186" r="8" fill="#B8C2CC"/>'
              '<path d="M20 62 V170" stroke="#9AA7B1" stroke-width="6"/>')
BOTELLA = svg('0 0 100 220', '<rect x="36" y="6" width="28" height="22" rx="5" fill="#1894D1"/><path d="M30 28 H70 Q84 44 84 64 V198 Q84 214 68 214 H32 Q16 214 16 198 V64 Q16 44 30 28 Z" fill="#DFF1FA" stroke="#FFFFFF" stroke-width="5"/>'
              '<rect x="18" y="100" width="64" height="50" fill="#1894D1"/><path d="M40 118 q10 -16 20 0 a10 10 0 0 1 -20 0" fill="#FFFFFF"/>')
VISTO = svg('0 0 100 100', '<circle cx="50" cy="50" r="46" fill="#2ECC71" stroke="#FFFFFF" stroke-width="5"/><path d="M28 52 L44 68 L74 34" stroke="#FFFFFF" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
EQUIS_R = svg('0 0 100 100', '<circle cx="50" cy="50" r="46" fill="#E5383B" stroke="#FFFFFF" stroke-width="5"/><path d="M32 32 L68 68 M68 32 L32 68" stroke="#FFFFFF" stroke-width="11" stroke-linecap="round"/>')
CRUZ = svg('0 0 120 120', '<rect x="6" y="6" width="108" height="108" rx="26" fill="#FFFFFF"/><path d="M48 24 H72 V48 H96 V72 H72 V96 H48 V72 H24 V48 H48 Z" fill="#1894D1"/>')


def icono_sintoma(tipo):
    cara = '<circle cx="50" cy="50" r="40" fill="#FFE07A"/><circle cx="36" cy="44" r="5" fill="#0A2233"/><circle cx="64" cy="44" r="5" fill="#0A2233"/>'
    if tipo == 'vomito':
        return svg('0 0 100 100', cara + '<path d="M34 66 q8 -8 16 0 q8 8 16 0" fill="none" stroke="#0A2233" stroke-width="5" stroke-linecap="round"/>'
                   '<path d="M24 30 q6 -6 12 0 M64 30 q6 -6 12 0" stroke="#0A2233" stroke-width="4" fill="none" stroke-linecap="round"/>')
    if tipo == 'diarrea':
        return svg('0 0 100 100', '<circle cx="50" cy="50" r="40" fill="#FFE07A"/><path d="M50 26 a24 24 0 1 0 0.1 0 M50 36 a14 14 0 1 1 -0.1 0" fill="none" stroke="#B07A45" stroke-width="6"/>')
    return svg('0 0 100 100', cara + '<path d="M38 68 H62" stroke="#0A2233" stroke-width="5" stroke-linecap="round"/>'
               '<rect x="66" y="56" width="26" height="8" rx="4" fill="#FFFFFF" transform="rotate(-30 66 60)"/><circle cx="66" cy="66" r="6" fill="#E5383B"/>')


def obj(id_, contenido, x, y, w, h=None, cls=''):
    alto = f'height:{h}px;' if h else ''
    return f'<div id="{id_}" class="obj {cls}" style="left:{x}px;top:{y}px;width:{w}px;{alto}">{contenido}</div>'


def tag(id_, x, y, texto, color='#FFFFFF'):
    return f'<div id="{id_}" class="obj tag" style="left:{x}px;top:{y}px;border-color:{color};color:{color}">{texto}</div>'


def chip(id_, y, texto, si=True):
    return (f'<div id="{id_}" class="obj chip" style="top:{y}px"><i class="{"si" if si else "no"}">{"✓" if si else "✕"}</i><span>{texto}</span></div>')


ESC = [
    dict(n=1, voz='ali-1', anim='senalar', texto='¿Cuánto lleva esa natilla afuera?', claves=['natilla', 'afuera?']),
    dict(n=2, voz='ali-2', anim='pensar', texto='Con el calor de la región, la comida se daña más rápido.', claves=['calor', 'daña', 'rápido.']),
    dict(n=3, voz='ali-3', anim=None, texto='No deje la natilla, el pernil ni las ensaladas con mayonesa horas afuera. Refrigere las sobras.', claves=['horas', 'afuera.', 'Refrigere', 'sobras.']),
    dict(n=4, voz='ali-4', anim=None, texto='Lávese las manos antes de cocinar y de servir, y cocine bien las carnes.', claves=['manos', 'cocine', 'bien']),
    dict(n=5, voz='ali-5', anim=None, texto='Cuidado con la comida y las bebidas de la calle, y tome agua potable.', claves=['calle,', 'agua', 'potable.']),
    dict(n=6, voz='ali-6', anim=None, texto='Si el vómito, la diarrea o la fiebre no ceden, sobre todo en niños y adultos mayores, consulte.', claves=['vómito,', 'diarrea', 'fiebre', 'consulte.']),
    dict(n=7, voz='ali-7', anim='cierre', texto='Santa Helena del Valle IPS: ¡La Salud, nuestro compromiso!', claves=['Salud,', 'compromiso!']),
]


def escena(n, v, sid):
    p = lambda s: f'#{sid}-{s}'
    W = v.W
    if n == 1:
        h = (f'<div id="{sid}-tit" class="obj gancho">¿Cuánto lleva esa <b>natilla</b> afuera?</div>'
             + obj(f'{sid}-mesa', MESA, 140, 820, 800, 381) + obj(f'{sid}-nat', NATILLA, 200, 815, 200, 140) + obj(f'{sid}-bun', BUNUELOS, 420, 830, 170, 119)
             + obj(f'{sid}-per', PERNIL, 600, 795, 230, 159) + obj(f'{sid}-ens', ENSALADA, 790, 845, 160, 104)
             + obj(f'{sid}-sol', SOL, 820, 520, 190, 190)
             + obj(f'{sid}-rel', RELOJ, 625, 1573, 170, 170) + f'<div id="{sid}-q" class="obj preg" style="left:810px;top:1560px">?</div>')
        pop(p('tit'), 0.1, 0.45, desde='{opacity:0,scale:1.6}', ease='back.out(1.6)')
        sfx('whoosh', 0.05, 0.6, 0.3)
        pop(p('mesa'), 0.25, 0.4, sonido=False, desde='{opacity:0,y:80}', ease='power3.out')
        for k, s in enumerate(['nat', 'bun', 'per', 'ens']):
            pop(p(s), 0.4 + k * 0.1, 0.35, sonido=(k == 0))
        pop(p('sol'), 0.7, 0.5, sonido=False)
        TL.append(f'tl.fromTo("{p("sol")}", {{rotation:0}}, {{rotation:90,duration:4,ease:"none",immediateRender:false}}, 0.7);')
        pop(p('rel'), 1.3, 0.35)  # aparece cuando el dedo llega
        TL.append(f'tl.fromTo("{p("rel")} svg path:nth-of-type(1)", {{rotation:0,svgOrigin:"80 80"}}, {{rotation:1080,duration:3,ease:"none",immediateRender:false}}, 1.3);')
        TL.append(f'tl.fromTo("{p("rel")} svg path:nth-of-type(2)", {{rotation:0,svgOrigin:"80 80"}}, {{rotation:180,duration:3,ease:"none",immediateRender:false}}, 1.3);')
        pop(p('q'), max(W('afuera') - 0.1, 1.5), 0.35, sonido=False)
        TL.append(f'tl.to("{p("tit")} b", {{scale:1.12,yoyo:true,repeat:3,duration:0.25}}, {W("natilla"):.2f});')
        return h
    if n == 2:
        h = (obj(f'{sid}-sol', SOL, 380, 470, 300, 300) + obj(f'{sid}-ter', TERMOMETRO, 860, 500, 110, 330)
             + obj(f'{sid}-mesa', MESA, 140, 900, 800, 381) + obj(f'{sid}-nat', NATILLA, 200, 895, 200, 140) + obj(f'{sid}-per', PERNIL, 600, 875, 230, 159)
             + obj(f'{sid}-ond', ONDAS, 150, 700, 300, 120) + obj(f'{sid}-ond2', ONDAS, 560, 680, 300, 120)
             + chip(f'{sid}-c0', 1240, 'La comida se daña <b>más rápido</b>', si=False))
        pop(p('sol'), v.t - 0.2, 0.5)
        TL.append(f'tl.fromTo("{p("sol")}", {{rotation:0}}, {{rotation:90,duration:{v.d + 1:.2f},ease:"none",immediateRender:false}}, {v.t:.2f});')
        pop(p('mesa'), v.t - 0.1, 0.35, sonido=False)
        pop(p('nat'), v.t, 0.35, sonido=False)
        pop(p('per'), v.t + 0.1, 0.35, sonido=False)
        pop(p('ter'), W('calor') - 0.2, 0.4)
        TL.append(f'tl.fromTo("{p("ter")} #merc", {{attr:{{y:150,height:52}}}}, {{attr:{{y:30,height:172}},duration:1.6,ease:"power2.inOut",immediateRender:false}}, {W("calor"):.2f});')
        for s in ('ond', 'ond2'):
            pop(p(s), W('comida') - 0.2, 0.4, sonido=False, desde='{opacity:0,y:40}', ease='power2.out')
            TL.append(f'tl.to("{p(s)}", {{y:-30,opacity:0.4,yoyo:true,repeat:3,duration:0.6,ease:"sine.inOut"}}, {W("comida") + 0.3:.2f});')
        pop(p('c0'), W('daña') - 0.2, 0.4, desde='{opacity:0,x:80}', ease='power3.out')
        return h
    if n == 3:
        h = (obj(f'{sid}-nat', NATILLA, 90, 560, 230, 161) + obj(f'{sid}-per', PERNIL, 400, 540, 280, 194) + obj(f'{sid}-ens', ENSALADA, 760, 590, 230, 150)
             + ''.join(obj(f'{sid}-x{k}', EQUIS_R, x, 520, 90, 90) for k, x in enumerate([260, 630, 920]))
             + tag(f'{sid}-t1', 380, 790, 'HORAS AFUERA', '#E5383B')
             + obj(f'{sid}-nev', NEVERA, 430, 860, 220, 352) + obj(f'{sid}-sob', SOBRAS, 140, 960, 160, 114) + obj(f'{sid}-v', VISTO, 650, 880, 100, 100)
             + chip(f'{sid}-c0', 1250, '<b>Horas afuera</b>, no', si=False) + chip(f'{sid}-c1', 1390, 'Refrigere las sobras <b>pronto</b>'))
        for k, s in enumerate(['nat', 'per', 'ens']):
            pop(p(s), W(['natilla', 'pernil', 'ensaladas'][k]) - 0.2, 0.35, sonido=(k == 0))
        th = W('horas')
        for k in range(3):
            pop(p(f'x{k}'), th - 0.1 + k * 0.1, 0.3, sonido=(k == 0), desde='{opacity:0,scale:2.2}', ease='back.out(2)')
        pop(p('t1'), th + 0.2, 0.3, sonido=False)
        pop(p('c0'), th + 0.3, 0.35, sonido=False, desde='{opacity:0,x:80}', ease='power3.out')
        tr = W('Refrigere')
        pop(p('nev'), tr - 0.3, 0.45)
        pop(p('sob'), tr - 0.1, 0.3, sonido=False)
        TL.append(f'tl.to("{p("sob")}", {{x:330,y:-20,scale:0.6,opacity:0,duration:0.7,ease:"power2.in"}}, {tr + 0.3:.2f});')
        pop(p('v'), tr + 1.0, 0.4, desde='{opacity:0,scale:0}', ease='back.out(2.5)')
        sfx('chime', tr + 1.0, 1.0, 0.25)
        pop(p('c1'), tr + 0.2, 0.35, sonido=False, desde='{opacity:0,x:80}', ease='power3.out')
        return h
    if n == 4:
        h = (obj(f'{sid}-man', MANOS, 90, 600, 420, 350) + obj(f'{sid}-v1', VISTO, 420, 560, 100, 100)
             + obj(f'{sid}-sar', SARTEN, 560, 680, 430, 215) + obj(f'{sid}-v2', VISTO, 880, 580, 100, 100)
             + chip(f'{sid}-c0', 1250, 'Lávese las manos <b>antes de cocinar y de servir</b>') + chip(f'{sid}-c1', 1390, 'Cocine <b>bien</b> las carnes'))
        pop(p('man'), W('Lávese') - 0.2, 0.45)
        TL.append(f'tl.to("{p("man")}", {{x:10,yoyo:true,repeat:5,duration:0.18,ease:"sine.inOut"}}, {W("manos"):.2f});')
        pop(p('v1'), W('cocinar') - 0.1, 0.35, desde='{opacity:0,scale:0}', ease='back.out(2.5)')
        pop(p('c0'), W('manos') - 0.1, 0.35, sonido=False, desde='{opacity:0,x:80}', ease='power3.out')
        pop(p('sar'), W('cocine') - 0.3, 0.45)
        pop(p('v2'), W('carnes') - 0.1, 0.35, desde='{opacity:0,scale:0}', ease='back.out(2.5)')
        sfx('chime', W('carnes') - 0.1, 1.0, 0.25)
        pop(p('c1'), W('bien') - 0.1, 0.35, sonido=False, desde='{opacity:0,x:80}', ease='power3.out')
        return h
    if n == 5:
        h = (obj(f'{sid}-car', CARRITO, 80, 560, 380, 321) + obj(f'{sid}-ale', ALERTA, 380, 520, 130, 117)
             + obj(f'{sid}-bot', BOTELLA, 640, 560, 150, 330) + obj(f'{sid}-vas', VASO, 800, 660, 160, 220) + obj(f'{sid}-v', VISTO, 860, 540, 100, 100)
             + chip(f'{sid}-c0', 1250, '<b>Cuidado</b> con la comida y las bebidas de la calle', si=False) + chip(f'{sid}-c1', 1390, 'Tome <b>agua potable</b>'))
        pop(p('car'), W('comida') - 0.3, 0.45, desde='{opacity:0,y:80}', ease='power3.out')
        pop(p('ale'), W('calle') - 0.1, 0.35)
        pop(p('c0'), W('bebidas') - 0.2, 0.35, sonido=False, desde='{opacity:0,x:80}', ease='power3.out')
        pop(p('bot'), W('agua') - 0.3, 0.4)
        pop(p('vas'), W('agua') - 0.1, 0.4, sonido=False)
        TL.append(f'tl.fromTo("{p("vas")} #agua", {{attr:{{y:214}}}}, {{attr:{{y:70}},duration:1.0,ease:"power1.inOut",immediateRender:false}}, {W("agua"):.2f});')
        pop(p('v'), W('potable') - 0.1, 0.35, desde='{opacity:0,scale:0}', ease='back.out(2.5)')
        sfx('chime', W('potable') - 0.1, 1.0, 0.25)
        pop(p('c1'), W('potable') - 0.2, 0.35, sonido=False, desde='{opacity:0,x:80}', ease='power3.out')
        return h
    if n == 6:
        sint = ''.join(f'<div id="{sid}-s{k}" class="obj sint" style="left:340px;top:{1160 + k * 128}px">'
                       f'<span class="ico">{icono_sintoma(t)}</span>{nombre}</div>' for k, (t, nombre) in enumerate([('vomito', 'Vómito'), ('diarrea', 'Diarrea'), ('fiebre', 'Fiebre')]))
        h = (obj(f'{sid}-cruz', CRUZ, 140, 600, 220, 220) + obj(f'{sid}-fam', svg('0 0 240 150', personita(20, 60, 0.8, '#FFCC29', '#6B4A2E') + personita(120, 20, 1.1, '#1894D1', canas=True)), 460, 580, 380, 238)
             + tag(f'{sid}-t1', 470, 830, 'NIÑOS Y ADULTOS MAYORES')
             + f'<div id="{sid}-cons" class="obj consulte" style="left:140px;top:960px">CONSULTE</div>' + sint)
        for k, w in enumerate(['vómito', 'diarrea', 'fiebre']):
            pop(p(f's{k}'), W(w) - 0.15, 0.35, desde='{opacity:0,x:-60}', ease='power3.out')
        pop(p('fam'), W('niños') - 0.2, 0.45)
        pop(p('t1'), W('mayores') - 0.1, 0.3, sonido=False)
        pop(p('cruz'), W('consulte') - 0.4, 0.45)
        pop(p('cons'), W('consulte') - 0.1, 0.45, desde='{opacity:0,scale:0.5}', ease='back.out(2)')
        return h
    # 7 · cierre
    h = ('<img id="c-logo" class="obj" src="assets/img/logo-lema.png" alt="Santa Helena del Valle IPS" />'
         f'<div id="c-web" class="obj cweb">{WEB}</div><div id="c-wa" class="obj wa">WhatsApp {WHATSAPP}</div>')
    pop('#c-logo', v.t - 0.2, 0.6)
    pop('#c-web', W('Salud') - 0.2, 0.5)
    pop('#c-wa', W('compromiso') - 0.1, 0.45, sonido=False, desde='{opacity:0,y:20}', ease='power3.out')
    sfx('sparkle', W('compromiso'), 1.5, 0.3)
    return h


def construir():
    H, tramos_h, faltan = [], [], []
    t = 0.0
    for i, e in enumerate(ESC):
        n, sid = e['n'], f'e{e["n"]}'
        ini = t
        v = Voz(e['voz'], e['texto'], ini + (0.25 if n == 1 else 0.2), e['claves'])
        if v.falta:
            faltan.append(e['voz'])
        fin = v.fin + (1.7 if n == 7 else 0.45)
        if n != 1:  # en el gancho el texto grande ya es el subtítulo
            subtitulos(v, fin - 0.1)
        cuerpo = escena(n, v, sid)
        if e['anim'] is None:
            cuerpo = '<div class="vo">' + cuerpo.replace('class="obj chip"', 'class="obj chip centro"') + '</div>'
        H.append(f'<div class="esc" id="{sid}">' + cuerpo + '</div>')
        if n == 1:
            TL.append(f'tl.set("#{sid}", {{opacity:1}}, 0);')
        else:
            TL.append(f'tl.fromTo("#{sid}", {{opacity:0,x:220}}, {{opacity:1,x:0,duration:0.35,ease:"power3.out",immediateRender:false}}, {ini - 0.05:.2f});')
            sfx('whoosh-short', ini - 0.05, 0.5, 0.18)
        if n < len(ESC):
            TL.append(f'tl.to("#{sid}", {{opacity:0,x:-160,duration:0.3,ease:"power2.in"}}, {fin - 0.3:.2f});')
        if e['anim'] == 'cierre':
            tramos_h.append((ini, ini + 3.0, 'pulgar'))
            tramos_h.append((ini + 3.0, fin, 'corazon'))
        elif e['anim']:
            tramos_h.append((ini, fin, e['anim']))
        t = fin
    total = t

    HEL = []
    for a, b, anim in tramos_h:
        k = 0
        while (b - a) - k * 5.0 > 0.05:
            seg = min(5.0, (b - a) - k * 5.0)
            HEL.append(f'<video id="h{len(HEL)}" class="anim clip" src="assets/helenita/{anim}.webm" data-start="{a + k * 5.0:.2f}" data-duration="{seg:.2f}" data-track-index="5" muted playsinline></video>')
            k += 1
    TL.insert(0, 'tl.fromTo("#guia", {opacity:0,y:120}, {opacity:1,y:0,duration:0.5,ease:"power3.out",immediateRender:false}, 0.05);')
    previo = tramos_h[0][1]
    for a, b, _ in tramos_h[1:]:
        if a - previo > 0.3:  # sale mientras la voz va en off y vuelve en el cierre
            TL.append(f'tl.to("#guia", {{opacity:0,y:260,duration:0.4,ease:"power2.in"}}, {previo - 0.4:.2f});')
            TL.append(f'tl.to("#guia", {{opacity:1,y:0,duration:0.5,ease:"power3.out"}}, {a - 0.1:.2f});')
        previo = b
    TL.append(f'tl.fromTo("#nieve", {{y:-1920}}, {{y:0,duration:18,ease:"none",repeat:{int(total / 18) + 1},immediateRender:false}}, 0);')
    esferas = ''.join(f'<div class="esf" id="esf{k}" style="left:{x}px;top:0;height:{l + 70}px"><i style="height:{l}px"></i>{ESFERA(DORADO if k % 2 == 0 else "#FFF3C4")}</div>'
                      for k, (x, l) in enumerate([(40, 60), (150, 20), (880, 30), (980, 80)]))
    for k in range(4):
        TL.append(f'tl.fromTo("#esf{k}", {{rotation:-5}}, {{rotation:5,duration:{1.8 + k * 0.3:.1f},yoyo:true,repeat:{int(total / 1.8)},ease:"sine.inOut",immediateRender:false}}, 0);')
    luces = ''.join(f'<i id="luz{k}" style="left:{30 + k * 70}px;top:{18 + (k % 2) * 14}px"></i>' for k in range(15))
    TL.append(f'tl.fromTo("#luces i:nth-child(odd)", {{opacity:0.35}}, {{opacity:1,duration:0.6,yoyo:true,repeat:{int(total / 0.6)},ease:"sine.inOut",immediateRender:false}}, 0);')
    TL.append(f'tl.fromTo("#luces i:nth-child(even)", {{opacity:1}}, {{opacity:0.35,duration:0.6,yoyo:true,repeat:{int(total / 0.6)},ease:"sine.inOut",immediateRender:false}}, 0);')
    AUD.append(f'<audio id="musica" class="clip" src="assets/bgm/jingle-bells.mp3" data-start="0" data-duration="{total:.2f}" data-track-index="12" data-volume="0.06" data-fade-in="0.3" data-fade-out="2"></audio>')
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
<!-- Intoxicación con alimentos en Navidad · generado con gen.py -->
<div id="root" data-composition-id="reel" data-start="0" data-duration="{total:.2f}" data-width="1080" data-height="1920" data-layout-allow-overflow>
<img id="fondo" src="assets/img/capa-1-degradado.png" alt="" />
<div id="nieve"><img src="assets/img/capa-2-nieve.png" alt="" /><img src="assets/img/capa-2-nieve.png" alt="" /></div>
<div id="luces">{luces}</div>
{esferas}
{''.join(H)}
{chr(10).join(SUB)}
<div id="guia">{''.join(HEL)}</div>
{chr(10).join(AUD)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(TL)}
window.__timelines["reel"] = tl;
</script>
</body>
</html>
'''
    open(os.path.join(AQUI, 'fuentes/reel.html'), 'w', encoding='utf-8').write(doc)
    print(f'reel.html · {total:.1f} s · voces que faltan: {faltan}')


construir()
