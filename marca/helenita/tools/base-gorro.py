# Imagen base verde de Helenita con el gorro (misma colocación que gorro.py), para generar clips en ElevenLabs.
# Uso: python3 base-gorro.py <carpeta de gorro.py> <helenita-base-verde.png> <gorro.png> <salida.png>
import sys, numpy as np, cv2
sys.path.insert(0, sys.argv[1]); import gorro as gm
base_path, hat_path, out = sys.argv[2], sys.argv[3], sys.argv[4]
img = cv2.cvtColor(cv2.imread(base_path), cv2.COLOR_BGR2RGB).astype(np.float32); N = img.shape[0]
r, g, b = img[..., 0], img[..., 1], img[..., 2]
# alfa suave a partir del verde (cuanto más domina el verde, más transparente)
d = g - np.maximum(r, b); alpha = np.clip(1 - (d - 60) / 120, 0, 1)
GREEN = np.float32([8, 248, 5])
# despill: quitar verde sobrante en el borde
img[..., 1] = np.minimum(g, np.maximum(r, b) + 30 * (alpha < 0.98) + 255 * (alpha >= 0.98))
E = gm.ESCALA; sh = np.float32([[E, 0, N * (1 - E) / 2], [0, E, N * (1 - E)]])
a = cv2.warpAffine(alpha, sh, (N, N), flags=cv2.INTER_AREA)
c = cv2.warpAffine(img * alpha[..., None], sh, (N, N), flags=cv2.INTER_AREA)
hat = gm.preparar(hat_path); hrgb, ha0 = hat[..., :3], hat[..., 3] / 255; hh, hw = ha0.shape
ax0, ax1, ay = 0.245 * hw, 0.995 * hw, 0.80 * hh
k = gm.ALA_ANCHO / (ax1 - ax0); t = np.deg2rad(gm.ALA_GIRO)
R = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]]) * k
B = np.hstack([R, (np.array(gm.ALA_CENTRO) - R @ np.array([(ax0 + ax1) / 2, ay]))[:, None]])
s = N / gm.S
to3 = lambda m: np.vstack([m, [0, 0, 1]])
M = (np.diag([s, s, 1]) @ to3(np.float32([[E, 0, gm.S * (1 - E) / 2], [0, E, gm.S * (1 - E)]])) @ to3(B))[:2].astype(np.float32)
ha = cv2.warpAffine(ha0.astype(np.float32), M, (N, N), flags=cv2.INTER_LINEAR)
hc = cv2.warpAffine((hrgb * ha0[..., None]).astype(np.float32), M, (N, N), flags=cv2.INTER_LINEAR)
f = s * E
shd = cv2.warpAffine(ha, np.float32([[1, 0, 0], [0, 1, 9 * f]]), (N, N))
shd = cv2.GaussianBlur(shd, (0, 0), 7 * f * 0.6)
shd = np.clip(shd - cv2.dilate(ha, np.ones((3, 3), np.uint8)), 0, 1) * a * 0.42
c = c * (1 - shd[..., None]) + np.float32([60, 25, 15]) * shd[..., None]
c = hc + c * (1 - ha[..., None]); a = ha + a * (1 - ha)
res = c + GREEN * (1 - a[..., None])
cv2.imwrite(out, cv2.cvtColor(np.clip(res, 0, 255).astype(np.uint8), cv2.COLOR_RGB2BGR))
rgba = np.dstack([np.where(a[..., None] > 1e-3, c / np.maximum(a[..., None], 1e-3), 0), a * 255])
cv2.imwrite(out.replace('.png', '-transparente.png'), cv2.cvtColor(np.clip(rgba, 0, 255).astype(np.uint8), cv2.COLOR_RGBA2BGRA))
