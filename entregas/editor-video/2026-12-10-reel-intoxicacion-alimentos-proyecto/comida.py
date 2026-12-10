# Ilustraciones de cocina y comida navideña (SVG, colores naturales) para el reel de intoxicación con alimentos.
# Se importan desde gen.py cuando llegue el guion.

def svg(vb, inner):
    return f'<svg viewBox="{vb}">{inner}</svg>'


NEVERA = svg('0 0 200 320',
             '<rect x="10" y="6" width="180" height="308" rx="22" fill="#F4F7F9" stroke="#C7D2DA" stroke-width="5"/>'
             '<path d="M10 120 H190" stroke="#C7D2DA" stroke-width="5"/>'
             '<rect x="160" y="40" width="10" height="56" rx="5" fill="#9AA7B1"/><rect x="160" y="150" width="10" height="90" rx="5" fill="#9AA7B1"/>'
             '<g transform="translate(36 26)"><rect width="74" height="74" rx="37" fill="#DFF1FA" stroke="#1894D1" stroke-width="5"/>'
             '<text x="37" y="48" text-anchor="middle" font-family="Eras Bold, sans-serif" font-size="26" fill="#1894D1">4°C</text></g>')

MANOS = svg('0 0 240 200',
            '<path d="M120 10 V40" stroke="#9AA7B1" stroke-width="14" stroke-linecap="round"/><path d="M90 10 H150" stroke="#9AA7B1" stroke-width="12" stroke-linecap="round"/>'
            + ''.join(f'<path d="M{x} {y} q5 9 0 14 q-5 -5 0 -14" fill="#7CC8EE"/>' for x, y in [(112, 52), (128, 64), (118, 80), (132, 92)])
            + '<path d="M40 190 Q30 140 70 120 L110 108 Q124 104 126 118 Q128 130 112 134 L96 138 L150 132 Q166 130 166 146 Q166 158 150 160 L120 164 Q130 176 118 186 Z" fill="#F2D3B3" stroke="#D9AE87" stroke-width="3"/>'
            + '<path d="M200 190 Q210 140 170 120 L130 112" fill="none" stroke="#D9AE87" stroke-width="3"/>'
            + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFFFFF" stroke="#C7E6F5" stroke-width="2"/>' for x, y, r in [(70, 120, 10), (90, 150, 8), (150, 140, 9), (60, 160, 7)]))

RELOJ = svg('0 0 160 160', '<circle cx="80" cy="80" r="70" fill="#FFFFFF" stroke="#1894D1" stroke-width="10"/>'
            + ''.join(f'<rect x="78" y="16" width="4" height="12" rx="2" fill="#9AA7B1" transform="rotate({k * 30} 80 80)"/>' for k in range(12))
            + '<path d="M80 80 V36" stroke="#0A2233" stroke-width="7" stroke-linecap="round"/><path d="M80 80 L110 98" stroke="#0A2233" stroke-width="7" stroke-linecap="round"/>'
            '<circle cx="80" cy="80" r="7" fill="#E5383B"/>')

PERNIL = svg('0 0 260 180', '<ellipse cx="130" cy="150" rx="120" ry="24" fill="#FFFFFF" stroke="#DDE6EC" stroke-width="4"/>'
             '<path d="M40 130 Q30 60 110 46 Q190 34 220 90 Q236 124 200 140 Q130 160 40 130 Z" fill="#B5652B"/>'
             '<path d="M70 120 Q60 76 116 66 Q170 58 196 98" fill="none" stroke="#D88A4A" stroke-width="10" stroke-linecap="round"/>'
             '<rect x="208" y="56" width="40" height="18" rx="9" fill="#F4E6CF" transform="rotate(-30 228 65)"/>'
             '<circle cx="92" cy="140" r="9" fill="#5BAA4A"/><circle cx="170" cy="144" r="8" fill="#E5544B"/>')

TAMAL = svg('0 0 220 150', '<rect x="20" y="30" width="180" height="100" rx="26" fill="#3E8E41"/>'
            '<rect x="34" y="42" width="152" height="76" rx="20" fill="#5BAA4A"/><path d="M40 60 Q110 46 180 60 M40 100 Q110 114 180 100" stroke="#3E8E41" stroke-width="4" fill="none"/>'
            '<path d="M110 26 V134 M16 80 H204" stroke="#E8D7B0" stroke-width="7" stroke-linecap="round"/><circle cx="110" cy="80" r="9" fill="#E8D7B0"/>')

BUNUELOS = svg('0 0 200 140', ''.join(f'<circle cx="{x}" cy="{y}" r="34" fill="#D9A25A"/><circle cx="{x - 10}" cy="{y - 10}" r="8" fill="#ECC58A"/>'
                                      for x, y in [(60, 90), (140, 90), (100, 50)]))

NATILLA = svg('0 0 200 140', '<path d="M20 70 H180 L160 126 Q158 132 150 132 H50 Q42 132 40 126 Z" fill="#FFFFFF" stroke="#DDE6EC" stroke-width="4"/>'
              '<rect x="50" y="40" width="100" height="40" rx="8" fill="#B07A45"/><rect x="50" y="40" width="100" height="10" rx="5" fill="#C98F55"/>'
              '<path d="M60 60 H140" stroke="#9C6B3F" stroke-width="3"/>')

OLLA = svg('0 0 220 170', '<path d="M30 70 H190 V140 Q190 160 170 160 H50 Q30 160 30 140 Z" fill="#9AA7B1"/>'
           '<rect x="20" y="58" width="180" height="18" rx="9" fill="#7E8C96"/><rect x="90" y="40" width="40" height="18" rx="8" fill="#5D6A73"/>'
           '<path d="M10 90 H30 M190 90 H210" stroke="#5D6A73" stroke-width="10" stroke-linecap="round"/>'
           + ''.join(f'<path d="M{x} 30 q-10 -12 0 -24" fill="none" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" opacity="0.8"/>' for x in (80, 110, 140)))

TABLAS = svg('0 0 260 160', '<rect x="6" y="30" width="120" height="110" rx="14" fill="#C98F55"/><rect x="134" y="30" width="120" height="110" rx="14" fill="#5BAA4A"/>'
             '<text x="66" y="22" text-anchor="middle" font-family="Eras Bold, sans-serif" font-size="18" fill="#FFFFFF">CRUDO</text>'
             '<text x="194" y="22" text-anchor="middle" font-family="Eras Bold, sans-serif" font-size="18" fill="#FFFFFF">COCIDO</text>'
             '<path d="M40 90 Q66 60 92 90 Q66 120 40 90 Z" fill="#E98B8B"/><circle cx="194" cy="86" r="26" fill="#F2C14E"/>')

SOL_COMIDA = svg('0 0 200 200', ''.join(f'<rect x="96" y="6" width="8" height="34" rx="4" fill="#FFCC29" transform="rotate({k * 30} 100 100)"/>' for k in range(12))
                 + '<circle cx="100" cy="100" r="54" fill="#FFCC29"/>')

MESA = svg('0 0 420 200', '<rect x="10" y="80" width="400" height="22" rx="8" fill="#9C6B3F"/><rect x="30" y="100" width="16" height="96" fill="#7E5530"/><rect x="374" y="100" width="16" height="96" fill="#7E5530"/>'
           '<rect x="10" y="70" width="400" height="16" rx="6" fill="#FFFFFF"/><path d="M10 86 H410 V96 Q210 120 10 96 Z" fill="#D32F2F" opacity="0.85"/>'
           '<ellipse cx="120" cy="64" rx="50" ry="10" fill="#FFFFFF"/><ellipse cx="300" cy="64" rx="50" ry="10" fill="#FFFFFF"/>'
           '<rect x="200" y="20" width="16" height="46" rx="4" fill="#FFF3C4"/><path d="M208 8 q8 8 0 14 q-8 -6 0 -14" fill="#FFCC29"/>')
