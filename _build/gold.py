"""Gold "#1" emblem and laurel for the charts news: a height field from the letter shapes, lit with a small
gold environment map. No 3D package needed.

    python _build/gold.py          # writes the transparent pieces into BB_SITE_WORK (F:/BB_site/_numberone)
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi

WORK = os.environ.get("BB_SITE_WORK", "F:/BB_site/_numberone")
FONT = "E:/BB_store_media/store_v3/assets/TitanOne-Regular.ttf"

# gold environment, looked up by the reflected ray's height (-1 ground .. +1 sky)
ENV = [(-1.0, (44, 18, 3)), (-0.62, (112, 58, 9)), (-0.30, (205, 128, 24)), (-0.10, (120, 66, 10)),
       (0.00, (214, 146, 36)), (0.10, (255, 206, 84)), (0.34, (247, 182, 54)), (0.62, (255, 232, 148)), (1.0, (255, 252, 228))]


def env(y):
    xs = np.array([p[0] for p in ENV])
    cs = np.array([p[1] for p in ENV], float)
    return np.stack([np.interp(y, xs, cs[:, i]) for i in range(3)], -1)


def shade(height, top_tint=1.06, bottom_tint=0.86, key=(-0.45, -0.75, 0.62), smooth=1.6, gain=1.0):
    """height (px) -> RGB float, lit from the upper left, with a warm rim from below."""
    h = ndi.gaussian_filter(height.astype(np.float32), smooth) * gain
    gy, gx = np.gradient(h)
    n = np.stack([-gx, -gy, np.ones_like(h)], -1)
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    nx, ny, nz = n[..., 0], n[..., 1], n[..., 2]
    up = -ny  # +1 = the surface faces up the picture
    refl = np.clip(2 * nz * up + 0.12 * nx * -1, -1, 1)
    col = env(refl)
    k = np.array(key, float)
    k /= np.linalg.norm(k)
    half = k + np.array([0, 0, 1.0])
    half /= np.linalg.norm(half)
    spec = np.clip(nx * half[0] + ny * half[1] + nz * half[2], 0, 1) ** 46
    col += spec[..., None] * np.array([255, 244, 205]) * 0.55
    rim = np.clip(ny, 0, 1) ** 2.2 * (1 - nz)
    col += rim[..., None] * np.array([255, 120, 30]) * 0.85
    H = height.shape[0]
    grad = np.linspace(top_tint, bottom_tint, H)[:, None, None]
    return np.clip(col * grad, 0, 255)


def round_bevel(mask, w):
    d = ndi.distance_transform_edt(mask)
    t = np.clip(d / w, 0, 1)
    return np.sqrt(1 - (1 - t) ** 2) * w


def rgba(rgb, a):
    return Image.fromarray(np.dstack([np.clip(rgb, 0, 255), np.clip(a, 0, 1) * 255]).astype(np.uint8), "RGBA")


def text_mask(text, size, pad, spacing=0):
    f = ImageFont.truetype(FONT, size)
    xs, x = [], 0
    for ch in text:
        xs.append(x)
        x += f.getlength(ch) + spacing
    box = f.getbbox(text)
    w, h = int(x - spacing) + pad * 2, box[3] - box[1] + pad * 2
    im = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(im)
    for ch, cx in zip(text, xs):
        d.text((pad + cx, pad - box[1]), ch, font=f, fill=255)
    return np.asarray(im, float) / 255


def emblem(text="#1", size=1500, spacing=-10, pad=220):
    """Chunky gold letters: dark outline, extruded side, bevelled face."""
    m = text_mask(text, size, pad, spacing)
    H, W = m.shape
    solid = m > 0.5
    s = size / 1500
    dist_out = ndi.distance_transform_edt(~solid)
    out = np.zeros((H, W, 3), float)
    alpha = np.zeros((H, W), float)

    def over(rgb, a):
        nonlocal out, alpha
        na = a + alpha * (1 - a)
        out = np.where(na[..., None] > 0, (rgb * a[..., None] + out * (alpha * (1 - a))[..., None]) / np.maximum(na, 1e-6)[..., None], 0)
        alpha = na

    # extruded side: the outline shape swept downwards
    edge = 34 * s
    depth = int(78 * s)
    ring = np.clip(edge + 0.5 - dist_out, 0, 1)
    side = np.zeros((H, W))
    for dy in range(depth, 0, -max(1, int(2 * s))):
        side = np.maximum(side, ndi.shift(ring, (dy, 0), order=0))
    yy = np.linspace(0, 1, H)[:, None]
    over(np.stack([70 - 26 * yy + 0 * m, 32 - 14 * yy + 0 * m, 8 + 0 * m], -1), side)
    # outline plate with its own small bevel
    plate = dist_out < edge
    pl = shade(round_bevel(plate, 15 * s), smooth=1.4 * s) * 0.50
    over(pl, ring)
    # dark groove between the plate and the face
    groove = np.clip(9 * s + 0.5 - dist_out, 0, 1)
    over(np.full((H, W, 3), (52, 22, 4), float), groove)
    # face
    face_h = round_bevel(solid, 58 * s)
    face = shade(face_h, top_tint=1.07, bottom_tint=0.90, smooth=2.4 * s)
    # flat top: light falls off from the upper left, a soft diagonal sheen crosses it
    flat = np.clip((face_h / (58 * s) - 0.985) / 0.015, 0, 1)
    gx = np.linspace(0, 1, W)[None, :]
    base = np.stack([np.interp(yy + 0.12 * gx, [0.1, 0.5, 0.95], c) for c in ([255, 250, 224], [222, 187, 128], [124, 62, 24])], -1)
    sheen = np.exp(-(((gx * W * 0.55 + yy * H) - H * 0.62) / (H * 0.10)) ** 2)
    base = base + sheen[..., None] * np.array([26, 34, 60])
    face = face * (1 - flat[..., None]) + base * flat[..., None]
    aa = np.clip(m, 0, 1)
    over(face, aa)
    return rgba(out, alpha)


def leaf(draw, x, y, ang, length, width, scale):
    """One pointed leaf as a polygon."""
    pts = []
    n = 26
    for i in range(n + 1):
        t = i / n
        pts.append((t * length, width * np.sin(np.pi * t ** 0.82) ** 1.15))
    for i in range(n, -1, -1):
        t = i / n
        pts.append((t * length, -width * np.sin(np.pi * t ** 0.82) ** 1.15))
    ca, sa = np.cos(ang), np.sin(ang)
    draw.polygon([(scale * (x + px * ca - py * sa), scale * (y + px * sa + py * ca)) for px, py in pts], fill=255)


def laurel(h=1500, pairs=9, side=-1):
    """One laurel branch (side -1 = the left one), bevelled leaf by leaf."""
    w = int(h * 0.56)
    out = np.zeros((h, w, 3), float)
    alpha = np.zeros((h, w), float)
    ss = 2
    cx, cy, R = w * 1.06, h * 0.515, h * 0.415
    a0, a1 = np.radians(112), np.radians(236)  # from the bottom, up the left side
    items = []
    for i in range(pairs):
        t = i / (pairs - 1)
        a = a0 + (a1 - a0) * t
        x, y = cx + R * np.cos(a), cy + R * np.sin(a)
        tan = a + np.pi / 2
        k = 1.0 - 0.30 * t
        L, Wd = h * 0.168 * k, h * 0.030 * k
        items.append((x, y, tan + 0.62, L * 0.92, Wd))
        items.append((x, y, tan - 0.56, L, Wd))
    a = a1 + 0.05
    items.append((cx + R * np.cos(a), cy + R * np.sin(a), a + np.pi / 2 + 0.02, h * 0.125, h * 0.022))
    # stem
    st = Image.new("L", (w * ss, h * ss), 0)
    d = ImageDraw.Draw(st)
    pts = [((cx + R * np.cos(q)) * ss, (cy + R * np.sin(q)) * ss) for q in np.linspace(a0 - 0.16, a1 + 0.04, 80)]
    for i in range(len(pts) - 1):
        wd = int(h * 0.012 * ss * (1 - 0.55 * i / len(pts)))
        d.line([pts[i], pts[i + 1]], fill=255, width=max(2, wd))
        d.ellipse((pts[i][0] - wd / 2, pts[i][1] - wd / 2, pts[i][0] + wd / 2, pts[i][1] + wd / 2), fill=255)

    def put(mask_im, bevel_w, kind):
        nonlocal out, alpha
        m = np.asarray(mask_im.resize((w, h), Image.LANCZOS), float) / 255
        solid = m > 0.5
        if not solid.any():
            return
        ys, xs = np.where(m > 0.01)
        pad = int(h * 0.02)
        y0, y1, x0, x1 = max(ys.min() - pad, 0), min(ys.max() + pad, h), max(xs.min() - pad, 0), min(xs.max() + pad, w)
        mm, sol = m[y0:y1, x0:x1], solid[y0:y1, x0:x1]
        dist = ndi.distance_transform_edt(sol)
        hh = dist * 0.62 if kind == "leaf" else np.sqrt(np.clip(1 - (1 - np.clip(dist / bevel_w, 0, 1)) ** 2, 0, 1)) * bevel_w
        col = shade(hh, smooth=h / 900, top_tint=1.04, bottom_tint=0.94)
        # contact shadow on what is underneath
        sh = ndi.gaussian_filter(ndi.shift(mm, (h * 0.006, h * 0.003), order=1), h * 0.006) * 0.75
        oa = alpha[y0:y1, x0:x1]
        out[y0:y1, x0:x1] *= (1 - sh * (oa > 0.02))[..., None]
        # thin dark edge keeps the leaves apart
        edge = np.clip(h * 0.0028 + 0.5 - ndi.distance_transform_edt(~sol), 0, 1)
        for rgb, a in ((np.full(col.shape, (48, 22, 4), float), edge), (col, mm)):
            na = a + oa * (1 - a)
            o = out[y0:y1, x0:x1]
            out[y0:y1, x0:x1] = np.where(na[..., None] > 0, (rgb * a[..., None] + o * (oa * (1 - a))[..., None]) / np.maximum(na, 1e-6)[..., None], 0)
            oa = na
        alpha[y0:y1, x0:x1] = oa

    put(st, h * 0.006, "stem")
    for x, y, ang, L, Wd in items:
        im = Image.new("L", (w * ss, h * ss), 0)
        leaf(ImageDraw.Draw(im), x, y, ang, L, Wd, ss)
        put(im, Wd, "leaf")
    im = rgba(out, alpha)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if side > 0 else im


def main():
    os.makedirs(WORK, exist_ok=True)
    e = emblem()
    e = e.crop(e.getbbox())
    e.save(os.path.join(WORK, "one.png"))
    l = laurel()
    b = l.getbbox()
    l = l.crop(b)
    l.save(os.path.join(WORK, "laurel_l.png"))
    l.transpose(Image.FLIP_LEFT_RIGHT).save(os.path.join(WORK, "laurel_r.png"))
    print("emblem", e.size, "laurel", l.size)


if __name__ == "__main__":
    main()
