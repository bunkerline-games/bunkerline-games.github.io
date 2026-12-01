"""Key visual of the "#1 trending" news: the commanders celebrate under a gold #1, in English and Arabic.

    python _build/gold.py                 # the gold #1 and the laurel (once)
    python _build/flags.py <TwemojiMozilla.ttf>   # the flags (once)
    python _build/numberone.py            # the scene + type -> assets/img (hero, card, share image, laurels)

The scene is composed from the approved commander art; the words are set by Chrome (Playwright) so that
Arabic is shaped properly and both languages use the site's own fonts.
"""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageChops
from scipy import ndimage as ndi

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, "assets", "img")
WORK = os.environ.get("BB_SITE_WORK", "F:/BB_site/_numberone")
ASSETS = "E:/BB_store_media/store_v3/assets"
KEYART = "E:/BB_store_media/zombie_1201/event/keyart_1201/v1b_4k.png"
LOGO = "D:/beach game/art-src/ui/logo/final/bunkerline_logo_cutout.png"


def fit_h(im, h):
    return im.resize((max(1, round(im.width * h / im.height)), int(h)), Image.LANCZOS)


def noise(w, h, seed, base=7):
    """Soft cloudy noise, 0..1."""
    rng = np.random.default_rng(seed)
    out = np.zeros((h, w))
    amp, tot = 1.0, 0
    for o in range(5):
        gw, gh = base * 2 ** o, max(2, int(base * 2 ** o * h / w))
        g = Image.fromarray((rng.random((gh, gw)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
        out += amp * np.asarray(g, float) / 255
        tot += amp
        amp *= 0.55
    out /= tot
    return np.clip((out - 0.28) / 0.44, 0, 1)


def backdrop(w, h, cx, cy, seed=11):
    """A dawn glow with god rays and drifting smoke, over a soft memory of the battle."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    dx, dy = (xx - cx) / w, (yy - cy) / w
    r = np.sqrt(dx ** 2 + (dy * 1.12) ** 2)
    stops = [0.0, 0.08, 0.20, 0.36, 0.58, 0.95]
    cols = [(255, 236, 168), (255, 190, 78), (222, 122, 30), (122, 66, 20), (44, 34, 16), (12, 14, 9)]
    base = np.stack([np.interp(r, stops, [c[i] for c in cols]) for i in range(3)], -1)
    # battle art, far out of focus, for real texture in the light
    ka = Image.open(KEYART).convert("RGB")
    k = max(w / ka.width, h / ka.height)
    ka = ka.resize((round(ka.width * k), round(ka.height * k)), Image.LANCZOS)
    ka = ka.crop(((ka.width - w) // 2, (ka.height - h) // 2, (ka.width - w) // 2 + w, (ka.height - h) // 2 + h))
    ka = np.asarray(ka.filter(ImageFilter.GaussianBlur(w * 0.010)), float)
    lum = (ka @ np.array([0.3, 0.59, 0.11]))[..., None]
    warm = lum / 255 * np.array([255, 176, 88])
    base = base * 0.92 + (warm * 0.26) * np.clip(1.05 - r * 1.1, 0.12, 1)[..., None]
    # rays
    ang = np.arctan2(dy, dx)
    rng = np.random.default_rng(seed)
    ray = np.zeros_like(r)
    for i in range(34):
        a, wd, p = rng.uniform(-math.pi, math.pi), rng.uniform(0.016, 0.062), rng.uniform(0.40, 1.0)
        d = np.abs((ang - a + math.pi) % (2 * math.pi) - math.pi)
        ray += p * np.exp(-(d / wd) ** 2)
    fall = np.exp(-r * 1.9) * np.clip(r / 0.05, 0, 1)
    sm = noise(w, h, seed + 1)
    base += (np.clip(ray, 0, 1.6) * fall * (0.55 + 0.65 * sm))[..., None] * np.array([255, 178, 78]) * 0.72
    # smoke: dark low clouds at the edges, lit ones near the light
    sm2 = noise(w, h, seed + 2, base=4)
    base *= (1 - 0.42 * sm2 * np.clip(r * 2.2, 0, 1))[..., None]
    base += (sm2 ** 2 * np.exp(-((r - 0.22) / 0.16) ** 2))[..., None] * np.array([150, 86, 34]) * 0.38
    # vignette
    v = np.clip(1.16 - 0.75 * (((xx / w - 0.5) / 0.62) ** 2 + ((yy / h - 0.5) / 0.60) ** 2) ** 1.25, 0.16, 1)
    base *= v[..., None]
    peak = base.max(-1, keepdims=True)
    k = np.minimum(1, 255 / np.maximum(peak, 1))
    base = base * k + np.maximum(peak - 255, 0) * 0.30  # a blown light goes towards white, never green
    warmth = np.array([1.0, 0.94, 0.86])
    return Image.fromarray(np.clip(base * warmth, 0, 255).astype(np.uint8), "RGB")


def rim(im, color=(255, 190, 90), width=9, gain=0.95, direction=(0.0, -1.0)):
    """Extra back light along the silhouette edge that faces the glow."""
    a = np.asarray(im.split()[3], float) / 255
    blur = ndi.gaussian_filter(a, width)
    gy, gx = np.gradient(blur)
    m = np.hypot(gx, gy)
    m = m / (m.max() + 1e-6)
    inner = np.clip(m * 1.5, 0, 1) * a
    rgb = np.asarray(im.convert("RGB"), float)
    rgb = 255 - (255 - rgb) * (1 - inner[..., None] * np.array(color) / 255 * gain * 0.55)
    out = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), "RGB")
    out.putalpha(im.split()[3])
    return out


def put(canvas, im, x, y, shadow=34, strength=0.62, dim=1.0, tint=None):
    if dim != 1.0 or tint:
        rgb = np.asarray(im.convert("RGB"), float) * dim
        if tint:
            rgb = rgb * np.array(tint)
        o = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), "RGB")
        o.putalpha(im.split()[3])
        im = o
    if shadow:
        pad = shadow * 3
        al = Image.new("L", (im.width + pad * 2, im.height + pad * 2), 0)
        al.paste(im.split()[3], (pad, pad))
        al = al.filter(ImageFilter.GaussianBlur(shadow)).point(lambda v: int(v * strength))
        canvas.paste(Image.new("RGB", al.size, (6, 4, 0)), (x - pad, y - pad + shadow // 3), al)
    canvas.paste(im, (x, y), im)


def feather_side(im, side, frac=0.12):
    """Fade a picture's hard cut edge (a scarf that leaves the frame)."""
    a = np.asarray(im.split()[3], float)
    w = im.width
    n = int(w * frac)
    ramp = np.ones(w)
    t = np.linspace(0, 1, n) ** 1.4
    if side == "r":
        ramp[-n:] = t[::-1]
    else:
        ramp[:n] = t
    im = im.copy()
    im.putalpha(Image.fromarray((a * ramp[None, :]).astype(np.uint8)))
    return im


def confetti(w, h, cx, cy, n, seed, big=1.0, blur=0.0, keep_out=0.0):
    """Gold foil on a transparent layer; keep_out = half width of the middle band left free (0..0.5)."""
    rng = np.random.default_rng(seed)
    ss = 2
    lay = Image.new("RGBA", (w * ss, h * ss), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    pal = [(255, 206, 84), (255, 182, 54), (255, 232, 150), (226, 150, 34), (255, 160, 46)]
    if big > 2:
        pal = [(236, 160, 40), (214, 132, 28), (255, 186, 62)]
    for _ in range(n):
        x, y = rng.uniform(0, w), rng.uniform(-0.04 * h, h * 0.96)
        if abs(x / w - 0.5) < keep_out:
            continue
        s = big * rng.uniform(5, 15) * w / 1920
        a = rng.uniform(0, math.pi)
        sq = rng.uniform(0.22, 0.95)
        c = pal[rng.integers(len(pal))]
        k = rng.uniform(0.62, 1.0)
        pts = []
        for qx, qy in ((-1, -0.55), (1, -0.55), (1, 0.55), (-1, 0.55)):
            px, py = qx * s, qy * s * sq
            pts.append(((x + px * math.cos(a) - py * math.sin(a)) * ss, (y + px * math.sin(a) + py * math.cos(a)) * ss))
        d.polygon(pts, fill=(int(c[0] * k), int(c[1] * k), int(c[2] * k), 255))
        # a lit half, so a piece reads as folded foil
        d.polygon([pts[0], pts[1], ((pts[1][0] + pts[2][0]) / 2, (pts[1][1] + pts[2][1]) / 2), ((pts[0][0] + pts[3][0]) / 2, (pts[0][1] + pts[3][1]) / 2)],
                  fill=(min(255, int(c[0] * 1.12)), min(255, int(c[1] * 1.12)), min(255, int(c[2] * 1.2)), 255))
    lay = lay.resize((w, h), Image.LANCZOS)
    return lay.filter(ImageFilter.GaussianBlur(blur)) if blur else lay


def embers(w, h, cx, cy, n, seed):
    rng = np.random.default_rng(seed)
    add = np.zeros((h, w), np.float32)
    im = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(im)
    for _ in range(n):
        a, rr = rng.uniform(0, 2 * math.pi), abs(rng.normal(0, 0.33)) * w
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a) * 0.75
        s = rng.uniform(0.8, 2.6) * w / 1920
        d.ellipse((x - s, y - s, x + s, y + s), fill=int(rng.uniform(120, 255)))
    core = np.asarray(im, float)
    glow = np.asarray(im.filter(ImageFilter.GaussianBlur(5 * w / 1920)), float) * 2.2
    return np.clip(core + glow, 0, 255)


def load(n):
    return Image.open(os.path.join(ASSETS, n + ".png")).convert("RGBA")


def scene(w, h, seed=11):
    """The picture without any words: BULLDOG roars in the middle, DUKE and HAWK beside him."""
    s = h / 1080
    cx, cy = w // 2, int(h * 0.335)
    c = backdrop(w, h, cx, cy, seed)
    bull = fit_h(load("pose_bulldog_roar"), 1130 * s)
    duke = fit_h(load("pose_duke_thumb"), 800 * s)
    hawk = feather_side(fit_h(load("pose_hawk_salute"), 780 * s), "r", 0.10)
    c.paste(Image.new("RGB", (w, h), (255, 196, 92)), (0, 0),
            Image.fromarray(np.clip(embers(w, h, cx, cy, 260, seed + 5) * 0.8, 0, 255).astype(np.uint8)))
    back = confetti(w, h, cx, cy, 110, seed + 7, 0.75, 1.2 * s)
    c.paste(back, (0, 0), back)
    at = lambda im, x, y: (int(cx + x * s - im.width / 2), int(y * s))
    put(c, rim(duke, width=7 * s), *at(duke, -548, 296), int(30 * s), 0.62, 0.97)
    put(c, rim(hawk, width=7 * s), *at(hawk, 590, 292), int(30 * s), 0.62, 0.98)
    put(c, rim(bull, width=9 * s), *at(bull, 0, 22), int(42 * s), 0.74, 1.05)
    return c


def finish(c, w, h, seed=11):
    """Foreground foil and the floor fade that carries the words."""
    s = h / 1080
    near = confetti(w, h, 0, 0, 22, seed + 33, 2.6, 6 * s, 0.40)
    c.paste(near, (0, 0), near)
    a = np.asarray(c, float)
    yy = np.linspace(0, 1, h)[:, None]
    floor = np.clip((yy - 0.52) / 0.30, 0, 1) ** 1.15 * 0.93
    a = a * (1 - floor[..., None]) + np.array([11, 13, 8]) * floor[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGB")


WORDS = {
    "en": {"title": "<b>Trending</b> strategy game", "flags": [("iq", "Iraq"), ("ly", "Libya"), ("ye", "Yemen")],
           "src": "Google Play, Trending chart, Strategy · 1 December 2026 · Source: AppsXray"},
    "ar": {"title": "بين ألعاب الاستراتيجية <b>الرائجة</b>", "flags": [("iq", "العراق"), ("ly", "ليبيا"), ("ye", "اليمن")],
           "src": "Google Play، قائمة «الرائجة»، استراتيجية · 1 كانون الأول 2026 · المصدر: AppsXray"},
}
# all sizes in 1080ths of the picture's height
LAYOUT = {
    "hero": dict(one_y=506, one_h=322, lau_y=452, lau_h=408, lau_gap=12, title_y=(846, 830), title=(100, 86), flags_y=966, flag=46, name=(50, 42), gap=64, src_y=1036, src=21, logo=196),
    "og": dict(one_y=456, one_h=352, lau_y=396, lau_h=444, lau_gap=10, title_y=(818, 802), title=(128, 108), flags_y=968, flag=66, name=(70, 60), gap=76, src_y=0, src=0, logo=232),
    "card": dict(one_y=416, one_h=388, lau_y=350, lau_h=492, lau_gap=10, title_y=(816, 800), title=(140, 118), flags_y=980, flag=66, name=(0, 0), gap=52, src_y=0, src=0, logo=250),
}


def overlay_html(w, h, lang, variant):
    s = h / 1080
    L, t = LAYOUT[variant], WORDS[lang]
    i = 1 if lang == "ar" else 0
    one = Image.open(os.path.join(WORK, "one.png"))
    lau = Image.open(os.path.join(WORK, "laurel_l.png"))
    ow, lw = L["one_h"] * one.width / one.height, L["lau_h"] * lau.width / lau.height
    u = lambda v: f"{v * s:.2f}px"
    up = lambda n: "file:///" + os.path.join(WORK, n).replace(os.sep, "/")
    fl = lambda c: "file:///" + os.path.join(IMG, "flags", c + ".svg").replace(os.sep, "/")
    half = ow / 2 + L["lau_gap"]
    body = (f'<div class="stage" lang="{lang}" dir="{"rtl" if i else "ltr"}">'
            f'<img class="laurel" src="{up("laurel_l.png")}" style="height:{u(L["lau_h"])};top:{u(L["lau_y"])};left:calc(50% - {u(half + lw * 0.86)})">'
            f'<img class="laurel" src="{up("laurel_r.png")}" style="height:{u(L["lau_h"])};top:{u(L["lau_y"])};left:calc(50% + {u(half - lw * 0.14)})">'
            f'<img class="one" src="{up("one.png")}" style="height:{u(L["one_h"])};top:{u(L["one_y"])}">'
            f'<div class="title" style="top:{u(L["title_y"][i])};font-size:{u(L["title"][i])}">{t["title"]}</div>'
            f'<div class="flags" style="top:{u(L["flags_y"])};gap:{u(L["gap"])};height:{u(L["flag"])}">')
    for code, name in t["flags"]:
        nm = f'<span style="font-size:{u(L["name"][i])}">{name}</span>' if L["name"][i] else ""
        body += f'<div class="flag" style="gap:{u(L["flag"] * 0.36)}"><img src="{fl(code)}" style="height:{u(L["flag"])}">{nm}</div>'
    body += "</div>"
    side = "right" if i else "left"
    body += f'<img class="logo" src="file:///{LOGO.replace(" ", "%20")}" style="height:{u(L["logo"])};top:{u(34)};{side}:{u(44)}">'
    if L["src"]:
        body += f'<div class="src" style="top:{u(L["src_y"])};font-size:{u(L["src"])}">{t["src"]}</div>'
    body += "</div>"
    with open(os.path.join(ROOT, "_build", "numberone.html"), encoding="utf-8") as f:
        return f.read().replace("<body></body>", "<body>" + body + "</body>")


def capture(jobs):
    """jobs: (html, w, h, out_png). Transparent captures by the installed Chrome."""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        for html, w, h, out in jobs:
            path = os.path.join(WORK, "_overlay.html")
            with open(path, "w", encoding="utf-8") as f:
                f.write(html)
            pg = b.new_page(viewport={"width": w, "height": h})
            pg.goto("file:///" + path.replace(os.sep, "/"), wait_until="networkidle")
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(250)
            pg.screenshot(path=out, omit_background=True)
            pg.close()
        b.close()


SIZES = {"hero": (1920, 1080), "og": (1200, 630), "card": (960, 540)}


def main():
    os.makedirs(WORK, exist_ok=True)
    jobs = []
    for v, (w, h) in SIZES.items():
        k = 2 if v != "hero" else 1  # the small ones are composed at twice the size, then reduced
        for lang in WORDS:
            jobs.append((overlay_html(w * k, h * k, lang, v), w * k, h * k, os.path.join(WORK, f"over_{v}_{lang}.png")))
    capture(jobs)
    for v, (w, h) in SIZES.items():
        k = 2 if v != "hero" else 1
        base = finish(scene(w * k, h * k), w * k, h * k)
        for lang in WORDS:
            im = base.copy()
            ov = Image.open(os.path.join(WORK, f"over_{v}_{lang}.png")).convert("RGBA")
            im.paste(ov, (0, 0), ov)
            full = os.path.join(WORK, f"num1_{v}_{lang}.png")
            im.save(full)
            small = im if k == 1 else im.resize((w, h), Image.LANCZOS)
            if v == "hero":
                small.save(os.path.join(IMG, f"hero-number-one-{lang}-1920.webp"), "WEBP", quality=84, method=6)
                small.resize((960, 540), Image.LANCZOS).save(os.path.join(IMG, f"hero-number-one-{lang}-960.webp"), "WEBP", quality=82, method=6)
            elif v == "card":
                small.save(os.path.join(IMG, f"hero-number-one-{lang}-card-960.webp"), "WEBP", quality=82, method=6)
            else:
                small.save(os.path.join(IMG, "og", f"og-number-one-{lang}.jpg"), "JPEG", quality=88, optimize=True, progressive=True)
    # laurels + emblem for the page itself
    for n, hh in (("laurel_l", 360), ("one", 300)):
        fit_h(Image.open(os.path.join(WORK, n + ".png")), hh).save(os.path.join(IMG, {"laurel_l": "laurel-gold", "one": "number-one-gold"}[n] + ".webp"), "WEBP", quality=88, method=6)
    print("number one pictures done")


if __name__ == "__main__":
    main()
