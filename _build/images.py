"""Image pipeline for the BUNKER LINE site.

Reads the approved store media on this PC and writes web-sized copies into
assets/img/ and the full-resolution press kit into assets/press/.
Run:  python _build/images.py      (from the repo root)
Sources are the files the owner approved (store v3, DEAD TIDE shots, 1.0.8 key art).
"""
import os, shutil, zipfile
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, "assets", "img")
PRESS = os.path.join(ROOT, "assets", "press")
STAGE = os.path.join(os.environ.get("BB_SITE_STAGE", "F:/BB_site/_press_stage"))

STORE_V3 = "E:/BB_store_media/store_v3/review"
ZOMBIE = "E:/BB_store_media/zombie_1201/review"
KEYART = "E:/BB_store_media/zombie_1201/event/keyart_1201"
ASSETS = "E:/BB_store_media/store_v3/assets"
LOGO = "D:/beach game/art-src/ui/logo/final/bunkerline_logo_cutout.png"
ICON = "D:/beach game/art-src/ui/app-icon/final/bunkerline_icon_master_2048.png"

SHOTS = [  # key, folder, file stem
    ("defend", STORE_V3, "01_defend"),
    ("upgrade", STORE_V3, "02_upgrade"),
    ("lab", STORE_V3, "03_secret_lab"),
    ("tactics", STORE_V3, "04_tactics"),
    ("boss", STORE_V3, "05_boss"),
    ("endless", STORE_V3, "06_endless"),
    ("kamikaze", STORE_V3, "07_kamikaze"),
    ("harbour", STORE_V3, "08_harbour"),
    ("zombie-strike", ZOMBIE, "01_zombie_airstrike"),
    ("zombie-giant-strike", ZOMBIE, "02_zombie_giant_strike"),
    ("zombie-giant", ZOMBIE, "03_zombie_giant"),
    ("zombie-wire", ZOMBIE, "04_zombie_wire"),
]
COMMANDERS = ["bulldog", "ada", "duke", "hawk"]


def out(*p):
    path = os.path.join(*p)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    return path


def fit_w(im, w):
    if im.width == w:
        return im.copy()
    h = round(im.height * w / im.width)
    return im.resize((w, h), Image.LANCZOS)


def fit_h(im, h):
    w = round(im.width * h / im.height)
    return im.resize((w, h), Image.LANCZOS)


def cover(im, w, h):
    r = max(w / im.width, h / im.height)
    im2 = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x = (im2.width - w) // 2
    y = (im2.height - h) // 2
    return im2.crop((x, y, x + w, y + h))


def webp(im, path, q=80):
    im.save(out(path), "WEBP", quality=q, method=6)


def jpg(im, path, q=86):
    im.convert("RGB").save(out(path), "JPEG", quality=q, optimize=True, progressive=True)


def backdrop(w, h, glow=(242, 193, 78), seed_dark=(14, 18, 11)):
    """Dark olive backdrop with a soft warm glow in the middle."""
    base = Image.new("RGB", (w, h), seed_dark)
    g = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(g)
    d.ellipse((w * 0.18, h * 0.05, w * 0.82, h * 1.1), fill=120)
    g = g.filter(ImageFilter.GaussianBlur(w * 0.09))
    warm = Image.new("RGB", (w, h), tuple(int(c * 0.35) for c in glow))
    base = Image.composite(warm, base, g)
    # vignette
    v = Image.new("L", (w, h), 0)
    dv = ImageDraw.Draw(v)
    dv.rectangle((0, 0, w, h), fill=255)
    dv.ellipse((-w * 0.15, -h * 0.25, w * 1.15, h * 1.25), fill=0)
    v = v.filter(ImageFilter.GaussianBlur(w * 0.08))
    base = Image.composite(Image.new("RGB", (w, h), (6, 8, 5)), base, v)
    return base


def card(im, radius):
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, im.width - 1, im.height - 1), radius=radius, fill=255)
    return mask


def paste_card(canvas, im, x, y, radius=18, shadow=36):
    mask = card(im, radius)
    sh = Image.new("L", (im.width + shadow * 4, im.height + shadow * 4), 0)
    sh.paste(mask, (shadow * 2, shadow * 2))
    sh = sh.filter(ImageFilter.GaussianBlur(shadow))
    black = Image.new("RGB", sh.size, (0, 0, 0))
    canvas.paste(black, (x - shadow * 2, y - shadow * 2 + shadow // 2), sh.point(lambda a: int(a * 0.75)))
    canvas.paste(im.convert("RGB"), (x, y), mask)
    # thin brass edge
    edge = Image.new("L", im.size, 0)
    ImageDraw.Draw(edge).rounded_rectangle((0, 0, im.width - 1, im.height - 1), radius=radius, outline=255, width=2)
    canvas.paste(Image.new("RGB", im.size, (120, 98, 52)), (x, y), edge.point(lambda a: int(a * 0.55)))


def collage(shots, w=1920, h=1080, center_scale=1.0):
    """Portrait shots in a row; the middle one a little bigger and in front."""
    c = backdrop(w, h)
    n = len(shots)
    base_h = int(h * (0.80 if n >= 5 else 0.86))
    big_h = int(base_h * (1.08 if n >= 3 else 1.0))
    sizes = []
    for i, im in enumerate(shots):
        hh = big_h if i == n // 2 else base_h
        sizes.append(fit_h(im, hh))
    gap = int(w * (0.012 if n >= 5 else 0.03))
    total = sum(s.width for s in sizes) + gap * (n - 1)
    if total > w * 0.96:
        k = (w * 0.96) / total
        sizes = [fit_h(s, int(s.height * k)) for s in sizes]
        total = sum(s.width for s in sizes) + gap * (n - 1)
    x = (w - total) // 2
    order = sorted(range(n), key=lambda i: -abs(i - n // 2))  # outer first, centre last (on top)
    xs = []
    for s in sizes:
        xs.append(x)
        x += s.width + gap
    for i in order:
        s = sizes[i]
        y = (h - s.height) // 2
        paste_card(c, s, xs[i], y)
    return c


def card_img(lang, shots):
    """News-card thumbnail for the press release: three big shots read better than five small ones."""
    col = collage([shots[(lang, k)] for k in ("defend", "boss", "lab")])
    webp(fit_w(col, 960), os.path.join(IMG, f"hero-launch-{lang}-card-960.webp"), q=80)


def commanders_hero(w=1920, h=1080):
    c = backdrop(w, h, glow=(255, 150, 60))
    names = ["ada", "bulldog", "duke", "hawk"]
    ims = [Image.open(os.path.join(ASSETS, f"cmdr_{n}.png")).convert("RGBA") for n in names]
    target_h = int(h * 0.92)
    ims = [fit_h(im, target_h) for im in ims]
    # HAWK's scarf is cut by his picture's right edge: feather that edge so it fades out
    hk = ims[3]
    a = hk.split()[3]
    ramp = Image.new("L", hk.size, 255)
    dr = ImageDraw.Draw(ramp)
    fw = int(hk.width * 0.12)
    for i in range(fw):
        dr.line((hk.width - fw + i, 0, hk.width - fw + i, hk.height), fill=int(255 * (1 - i / fw) ** 1.4))
    from PIL import ImageChops
    hk.putalpha(ImageChops.multiply(a, ramp))
    step = int(w * 0.215)
    total = step * (len(ims) - 1) + ims[-1].width
    x0 = (w - total) // 2
    order = [0, 3, 2, 1]  # outer pair first, BULLDOG in front
    pad = 80
    for i in order:
        im = ims[i]
        x = x0 + step * i
        y = h - im.height + int(h * 0.04)
        alpha = Image.new("L", (im.width + pad * 2, im.height + pad * 2), 0)
        alpha.paste(im.split()[3], (pad, pad))
        sh = alpha.filter(ImageFilter.GaussianBlur(26)).point(lambda a: int(a * 0.55))
        c.paste(Image.new("RGB", sh.size, (0, 0, 0)), (x + 18 - pad, y + 10 - pad), sh)
        c.paste(im, (x, y), im)
    # floor fade
    fade = Image.new("L", (w, h), 0)
    df = ImageDraw.Draw(fade)
    for i in range(int(h * 0.22)):
        a = int(255 * (i / (h * 0.22)) ** 1.6)
        df.line((0, h - int(h * 0.22) + i, w, h - int(h * 0.22) + i), fill=a)
    c = Image.composite(Image.new("RGB", (w, h), (12, 15, 10)), c, fade)
    return c


def main():
    os.makedirs(IMG, exist_ok=True)
    made = []

    # 1. Key art (1.0.8 event): web sizes + OG + press copies
    ka = Image.open(os.path.join(KEYART, "v1b_4k.png")).convert("RGB")
    ka169 = cover(ka, 3840, 2160)
    for wdt in (2400, 1600, 960):
        webp(fit_w(ka169, wdt), os.path.join(IMG, f"keyart-108-{wdt}.webp"), q=82)
    jpg(cover(ka, 1200, 630), os.path.join(IMG, "og", "og-108.jpg"), q=86)
    made.append("keyart")

    # 2. Screenshots, both languages
    shots = {}
    for lang in ("en", "ar"):
        for key, folder, stem in SHOTS:
            src = os.path.join(folder, lang, f"{stem}_{lang}.png")
            im = Image.open(src).convert("RGB")
            shots[(lang, key)] = im
            webp(fit_w(im, 540), os.path.join(IMG, "shots", f"{key}-{lang}-540.webp"), q=80)
            jpg(im, os.path.join(IMG, "shots", f"{key}-{lang}-1080.jpg"), q=88)  # lightbox + download
    made.append("shots")

    # 3. Collages (article heroes) per language
    sets = {
        "launch": ["defend", "lab", "boss", "endless", "harbour"],
        "updates": ["boss", "zombie-strike", "upgrade"],
        "next": ["lab", "tactics", "kamikaze"],
    }
    for lang in ("en", "ar"):
        for name, keys in sets.items():
            col = collage([shots[(lang, k)] for k in keys])
            webp(fit_w(col, 1920), os.path.join(IMG, f"hero-{name}-{lang}-1920.webp"), q=82)
            webp(fit_w(col, 960), os.path.join(IMG, f"hero-{name}-{lang}-960.webp"), q=80)
            jpg(cover(col, 1200, 630), os.path.join(IMG, "og", f"og-{name}-{lang}.jpg"))
        card_img(lang, shots)
    made.append("collages")

    # 4. Commanders hero (founder story, studio page)
    ch = commanders_hero()
    webp(ch, os.path.join(IMG, "hero-studio-1920.webp"), q=82)
    webp(fit_w(ch, 960), os.path.join(IMG, "hero-studio-960.webp"), q=80)
    jpg(cover(ch, 1200, 630), os.path.join(IMG, "og", "og-studio.jpg"))
    for n in COMMANDERS:
        im = Image.open(os.path.join(ASSETS, f"cmdr_{n}.png")).convert("RGBA")
        webp(fit_h(im, 720), os.path.join(IMG, "cmdr", f"{n}-720.webp"), q=84)
    made.append("commanders")

    # 5. Logo + icon + favicons
    logo = Image.open(LOGO).convert("RGBA")
    webp(fit_w(logo, 900), os.path.join(IMG, "logo-900.webp"), q=88)
    webp(fit_w(logo, 480), os.path.join(IMG, "logo-480.webp"), q=88)
    fit_w(logo, 480).save(out(os.path.join(IMG, "logo-480.png")), optimize=True)
    icon = Image.open(ICON).convert("RGB")
    fit_w(icon, 512).save(out(os.path.join(IMG, "icon-512.png")), optimize=True)
    fit_w(icon, 180).save(out(os.path.join(ROOT, "apple-touch-icon.png")), optimize=True)
    fit_w(icon, 192).save(out(os.path.join(IMG, "icon-192.png")), optimize=True)
    fit_w(icon, 48).save(out(os.path.join(ROOT, "favicon-48.png")), optimize=True)
    fit_w(icon, 32).save(out(os.path.join(ROOT, "favicon-32.png")), optimize=True)
    icon.resize((64, 64), Image.LANCZOS).save(out(os.path.join(ROOT, "favicon.ico")), sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
    # OG for home / press: key art with the logo centred low
    og = cover(ka, 1200, 630)
    lg = fit_w(logo, 430)
    og.paste(lg, ((1200 - lg.width) // 2, 630 - lg.height - 26), lg)
    jpg(og, os.path.join(IMG, "og", "og-home.jpg"), q=86)
    made.append("logo")

    # 6. Press kit: full-resolution files, zipped
    if os.path.isdir(STAGE):
        shutil.rmtree(STAGE)
    def st(*p):
        return out(STAGE, *p)
    jpg(ka169, st("key-art", "bunker-line-1.0.8-key-art-3840x2160.jpg"), q=90)
    shutil.copy(os.path.join(KEYART, "v1b_event_1920x1080.jpg"), st("key-art", "bunker-line-1.0.8-key-art-1920x1080.jpg"))
    shutil.copy(os.path.join(KEYART, "v1b_square_1080.jpg"), st("key-art", "bunker-line-1.0.8-key-art-square-1080.jpg"))
    shutil.copy(os.path.join(KEYART, "v1b_feature_graphic_1024x500.jpg"), st("key-art", "bunker-line-feature-graphic-1024x500.jpg"))
    for (lang, key), im in shots.items():
        sub = "dead-tide" if key.startswith("zombie") else "screenshots"
        jpg(im, st(sub, lang, f"bunker-line-{key}-{lang}.jpg"), q=92)
    logo.save(st("logo", "bunker-line-logo-transparent.png"), optimize=True)
    fit_w(logo, 800).save(st("logo", "bunker-line-logo-transparent-800.png"), optimize=True)
    fit_w(icon, 1024).save(st("logo", "bunker-line-app-icon-1024.png"), optimize=True)
    fit_w(icon, 512).save(st("logo", "bunker-line-app-icon-512.png"), optimize=True)
    for n in COMMANDERS:
        im = Image.open(os.path.join(ASSETS, f"cmdr_{n}.png")).convert("RGBA")
        fit_h(im, 1400).save(st("commanders", f"bunker-line-commander-{n}.png"), optimize=True)
    for f in ("fact-sheet-en.txt", "fact-sheet-ar.txt"):
        src = os.path.join(ROOT, "_build", f)
        if os.path.exists(src):
            shutil.copy(src, st(f))
    os.makedirs(PRESS, exist_ok=True)
    zpath = os.path.join(PRESS, "bunker-line-press-kit.zip")
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_STORED) as z:  # JPG/PNG are already compressed
        for dp, _, fs in os.walk(STAGE):
            for f in sorted(fs):
                full = os.path.join(dp, f)
                z.write(full, os.path.join("BUNKER-LINE-press-kit", os.path.relpath(full, STAGE)))
    # single downloads linked on the press page
    shutil.copy(st("key-art", "bunker-line-1.0.8-key-art-3840x2160.jpg"), out(PRESS, "bunker-line-1.0.8-key-art-3840x2160.jpg"))
    shutil.copy(st("logo", "bunker-line-logo-transparent.png"), out(PRESS, "bunker-line-logo-transparent.png"))
    shutil.copy(st("logo", "bunker-line-app-icon-1024.png"), out(PRESS, "bunker-line-app-icon-1024.png"))
    made.append("press")
    print("done:", ", ".join(made), "| zip MB:", round(os.path.getsize(zpath) / 1e6, 1))


if __name__ == "__main__":
    main()
