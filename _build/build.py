# -*- coding: utf-8 -*-
"""Builds the BUNKER LINE / MS Studio Games site (English + Arabic) into the repo root.

    python _build/images.py   # once, or when the store art changes (needs the art on this PC)
    python _build/build.py    # every time the words change

All internal links are relative, so the pages work on GitHub Pages and in a local preview.
app-ads.txt at the root is NEVER written or touched by this script (AdMob reads it).
"""
import html, json, os, posixpath, re, sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import ARTICLES, ARTICLE_ORDER, UI, PRESS, STUDIO  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://bunkerline-games.github.io"
PLAY = "https://play.google.com/store/apps/details?id=com.bunkerline.game"
PRIVACY = "https://sites.google.com/view/bunkerlineprivacypolicy"
EMAIL = "support@msstudiogames.com"
FONTS = ("https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Inter:wght@400;500;600;700"
         "&family=Cairo:wght@700;800&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap")
VERSION = "20261204"  # cache-buster for css/js

MONTHS_EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
MONTHS_AR = ["كانون الثاني", "شباط", "آذار", "نيسان", "أيار", "حزيران", "تموز", "آب", "أيلول", "تشرين الأول", "تشرين الثاني", "كانون الأول"]

ICON = {
  "play": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M7 4.5v15a1 1 0 0 0 1.5.86l12.5-7.5a1 1 0 0 0 0-1.72L8.5 3.64A1 1 0 0 0 7 4.5z"/></svg>',
  "dl": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M12 4v11m0 0-4.5-4.5M12 15l4.5-4.5M5 19h14"/></svg>',
  "menu": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" d="M4 7h16M4 12h16M4 17h16"/></svg>',
  "share": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M12 3v12m0-12-4 4m4-4 4 4M5 13v6h14v-6"/></svg>',
  "x": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M17.8 3h3.1l-6.8 7.8L22 21h-6.2l-4.9-6.4L5.3 21H2.2l7.3-8.3L2 3h6.4l4.4 5.8L17.8 3zm-1.1 16.2h1.7L7.4 4.7H5.6l11.1 14.5z"/></svg>',
  "fb": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M14 8.5V6.8c0-.8.2-1.3 1.4-1.3H17V2.3C16.7 2.2 15.6 2 14.4 2 11.8 2 10 3.6 10 6.5v2H7.3v3.6H10V22h4v-9.9h2.7l.4-3.6H14z"/></svg>',
  "wa": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.1.7a2.7 2.7 0 0 0 1.7-1.2 2.1 2.1 0 0 0 .2-1.2c-.1-.1-.3-.2-.5-.3z"/></svg>',
  "in": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3V9.5zm6.5 0h3.8v1.6h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.2c0-1.2 0-2.9-1.8-2.9s-2 1.4-2 2.8V21h-4V9.5z"/></svg>',
  "link": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" d="M10 14a4 4 0 0 0 5.66 0l3-3a4 4 0 0 0-5.66-5.66l-1 1M14 10a4 4 0 0 0-5.66 0l-3 3a4 4 0 0 0 5.66 5.66l1-1"/></svg>',
}


def esc(s):
    return html.escape(s, quote=True)


def depth(cur):
    base = cur.strip("/")
    return 0 if base == "" else base.count("/") + 1


def rel(cur, target):
    if target.startswith(("http://", "https://", "mailto:", "#")):
        return target
    out = "../" * depth(cur) + target
    return out or "./"


def tokens(s, cur, lang="en"):
    s = s.replace("[[play]]", PLAY + ("&hl=ar" if lang == "ar" else "")).replace("[[privacy]]", PRIVACY).replace("[[email]]", EMAIL)
    s = re.sub(r"\[\[url:([^\]]*)\]\]", lambda m: rel(cur, m.group(1)), s)
    s = re.sub(r"\[\[img:([^\]]*)\]\]", lambda m: rel(cur, "assets/img/" + m.group(1)), s)
    s = re.sub(r"\[\[flag:([a-z]{2})\]\]", lambda m: flag(cur, m.group(1)), s)

    def shot(m):
        key, alt = m.group(1), m.group(2)
        thumb = rel(cur, f"assets/img/shots/{key}-{lang}-540.webp")
        full = rel(cur, f"assets/img/shots/{key}-{lang}-1080.jpg")
        return (f'<a href="{full}" data-lb="g"><img src="{thumb}" alt="{esc(alt)}" width="540" height="960" loading="lazy" decoding="async"></a>')
    s = re.sub(r"\[\[shot:([a-z0-9-]+):([^\]]*)\]\]", shot, s)
    return s


def flag(cur, code):
    """A small flag next to a country's name (the name itself is always written, so the picture has no alt)."""
    return f'<img class="fl" src="{rel(cur, f"assets/img/flags/{code}.svg")}" alt="" width="512" height="370" loading="lazy" decoding="async">'


LATIN_NAMES = ["BUNKER LINE: WW2 Tower Defense", "Google Play Console", "Great Panjandrum", "THE TIDE GIANT", "MS Studio Games",
               "MAJ. SCORCH", "THE BRUTE", "BUNKER LINE", "Google Play", "Google Ads", "PHANTOM WING", "Season Pass",
               "Whiteout Survival", "BUNKER PASS", "TIDE HUNTERS"]
_LATIN_RE = re.compile("|".join(re.escape(n) for n in LATIN_NAMES))


def bidi_wrap(markup):
    """Arabic pages: keep multi-word Latin names on one line and in LTR order (text nodes only, never inside tags)."""
    parts = re.split(r"(<[^>]+>)", markup)
    for i, part in enumerate(parts):
        if part and not part.startswith("<"):
            parts[i] = _LATIN_RE.sub(lambda m: f'<bdi class="nw">{m.group(0)}</bdi>', part)
    return "".join(parts)


def bw(lang, text):
    """Plain words, escaped; on Arabic pages the Latin names keep their own direction, so a digit after one stays in place."""
    return bidi_wrap(esc(text)) if lang == "ar" else esc(text)


def fmt_date(iso, lang):
    y, m, d = (int(x) for x in iso.split("-"))
    return f"{d} {MONTHS_AR[m-1]} {y}" if lang == "ar" else f"{d} {MONTHS_EN[m-1]} {y}"


def read_minutes(body, lang):
    words = len(re.sub(r"<[^>]+>", " ", body).split())
    return max(1, round(words / (170 if lang == "ar" else 220)))


def read_label(mins, lang):
    if lang != "ar":
        return f"{mins} min read"
    if mins == 1:
        return "دقيقة واحدة للقراءة"
    if mins == 2:
        return "دقيقتان للقراءة"
    return f"{mins} دقائق للقراءة" if mins <= 10 else f"{mins} دقيقة للقراءة"


def page_path(lang, p):
    """p is an English-relative page path ('' / 'news/' / 'news/slug/' / 'press/' / 'studio/')."""
    return ("ar/" + p) if lang == "ar" else p


def srcset(cur, base, widths):
    return ", ".join(f"{rel(cur, f'assets/img/{base}-{w}.webp')} {w}w" for w in widths)


def hero_img(cur, base, widths, alt, cls="", eager=False, sizes="100vw"):
    w = widths[-1]
    hgt = round(w * 9 / 16) if not base.startswith("keyart") else round(w * 2160 / 3840)
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    mid = widths[len(widths) // 2] if len(widths) > 2 else widths[0]
    return (f'<img src="{rel(cur, f"assets/img/{base}-{mid}.webp")}" srcset="{srcset(cur, base, widths)}" sizes="{sizes}" '
            f'width="{w}" height="{hgt}" alt="{esc(alt)}" {load} decoding="async"{(" class=" + chr(34) + cls + chr(34)) if cls else ""}>')


# ------------------------------------------------------------------------------------------------ layout
def head(lang, cur, title, desc, og, alt_cur, ld=None, og_type="website", extra=""):
    u = UI[lang]
    canon = SITE + "/" + cur
    alt_lang = "en" if lang == "ar" else "ar"
    en_url = SITE + "/" + (cur if lang == "en" else alt_cur)
    ar_url = SITE + "/" + (cur if lang == "ar" else alt_cur)
    lds = ""
    for block in (ld or []):
        lds += '<script type="application/ld+json">' + json.dumps(block, ensure_ascii=False, separators=(",", ":")) + "</script>\n"
    return f"""<!doctype html>
<html lang="{u['html_lang']}" dir="{u['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="en" href="{en_url}">
<link rel="alternate" hreflang="ar" href="{ar_url}">
<link rel="alternate" hreflang="x-default" href="{en_url}">
<meta name="theme-color" content="#0e120b">
<meta property="og:site_name" content="BUNKER LINE · MS Studio Games">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/assets/img/{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{u['og_locale']}">
<meta property="og:locale:alternate" content="{UI[alt_lang]['og_locale']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{SITE}/assets/img/{og}">
<link rel="icon" href="{rel(cur, 'favicon-32.png')}" sizes="32x32" type="image/png">
<link rel="icon" href="{rel(cur, 'favicon-48.png')}" sizes="48x48" type="image/png">
<link rel="apple-touch-icon" href="{rel(cur, 'apple-touch-icon.png')}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="{rel(cur, 'assets/css/site.css')}?v={VERSION}">
{extra}{lds}</head>
<body>
<a class="skip" href="#main">{u['skip']}</a>
"""


def header(lang, cur, alt_cur, active):
    u = UI[lang]
    links = []
    for p, label in u["nav"]:
        cur_attr = ' aria-current="page"' if p == active else ""
        links.append(f'<a href="{rel(cur, p)}"{cur_attr}>{esc(label)}</a>')
    home = "ar/" if lang == "ar" else ""
    alt_hreflang = "en" if lang == "ar" else "ar"
    return f"""<header class="site-head">
<div class="wrap head-in">
<a class="brand" href="{rel(cur, home)}"><img src="{rel(cur, 'assets/img/logo-480.webp')}" alt="BUNKER LINE" width="480" height="340"><span>MS Studio<br>Games</span></a>
<button class="menu-btn" type="button" aria-controls="nav" aria-expanded="false" aria-label="{esc(u['menu'])}">{ICON['menu']}</button>
<nav class="nav" id="nav" aria-label="{esc(u['menu'])}">
{''.join(links)}
<a class="lang" href="{rel(cur, alt_cur)}" hreflang="{alt_hreflang}" lang="{alt_hreflang}">{u['lang_label']}</a>
<a class="btn btn-gold" href="{PLAY}{'&amp;hl=ar' if lang == 'ar' else ''}" rel="noopener">{ICON['play']}<span>Google Play</span></a>
</nav>
</div>
</header>
<main id="main">
"""


def footer(lang, cur):
    u = UI[lang]

    def lst(items):
        out = []
        for href, label in items:
            h = tokens(href, cur, lang)
            if not h.startswith(("http", "mailto:")):
                h = rel(cur, h)
            ext = ' rel="noopener"' if h.startswith("http") else ""
            out.append(f'<li><a href="{h}"{ext}>{esc(label)}</a></li>')
        return "".join(out)
    return f"""</main>
<footer class="site-foot">
<div class="wrap">
<div class="foot-grid">
<div class="foot-brand"><img src="{rel(cur, 'assets/img/logo-480.webp')}" alt="BUNKER LINE" width="480" height="340" loading="lazy"><p>{esc(u['foot_about'])}</p></div>
<div><h4>{u['foot_game']}</h4><ul>{lst(u['foot_links_game'])}</ul></div>
<div><h4>{u['foot_studio']}</h4><ul>{lst(u['foot_links_studio'])}</ul></div>
<div><h4>{u['foot_contact']}</h4><ul>{lst(u['foot_links_contact'])}</ul></div>
</div>
<div class="foot-legal"><span>{u['legal']}</span><span>{u['legal2']}</span></div>
</div>
</footer>
<script src="{rel(cur, 'assets/js/site.js')}?v={VERSION}" defer></script>
</body>
</html>
"""


ORG = {"@type": "Organization", "name": "MS Studio Games", "url": SITE + "/studio/", "email": EMAIL,
       "logo": SITE + "/assets/img/icon-512.png",
       "address": {"@type": "PostalAddress", "addressLocality": "Baghdad", "addressCountry": "IQ"},
       "founder": {"@type": "Person", "name": "Mohammed Samir", "jobTitle": "Founder"}}


def card(lang, cur, slug, cls="", eager=False):
    a = ARTICLES[slug]
    t = a[lang]
    base, widths = a["hero"][lang]
    href = rel(cur, page_path(lang, f"news/{slug}/"))
    img_src = rel(cur, f"assets/img/{a['card'][lang]}.webp") if "card" in a else rel(cur, f"assets/img/{base}-{widths[0]}.webp")
    return f"""<a class="card {cls}" href="{href}">
<figure><img src="{img_src}" alt="{esc(t['hero_alt'])}" width="{widths[0]}" height="{round(widths[0]*9/16)}" {'fetchpriority="high"' if eager else 'loading="lazy"'} decoding="async"></figure>
<div class="body"><div class="meta"><span class="tag">{esc(t['kicker'])}</span><time datetime="{a['date']}">{fmt_date(a['date'], lang)}</time></div>
<h3>{bw(lang, t['title'])}</h3><p>{bw(lang, t['dek'])}</p></div>
</a>"""


def award(lang, cur):
    """The gold #1 seal of the hero: links to the news."""
    u = UI[lang]
    where = "".join(f"<span>{flag(cur, c)}{esc(n)}</span>" for p, c, n, _ in PRESS[lang]["charts"] if p == "1").replace(' loading="lazy"', "")
    lau = rel(cur, "assets/img/laurel-gold.webp")
    return f"""<a class="award" href="{rel(cur, page_path(lang, 'news/number-one-in-new-zealand/'))}" aria-label="{esc(u['award_label'])}">
<span class="aw-top"><img src="{lau}" alt="" width="173" height="360"><img class="aw-n" src="{rel(cur, 'assets/img/number-one-gold.webp')}" alt="#1" width="465" height="300"><img class="aw-r" src="{lau}" alt="" width="173" height="360"></span>
<span class="aw-t">{esc(u['award_title'])}</span>
<span class="aw-w">{where}</span>
<span class="aw-s">{bw(lang, u['award_src'])}</span>
</a>"""


def rank_strip(lang, cur):
    """Each country's best position in the first week, in one line under the numbers; the Arab countries are one line under it."""
    chips = ""
    for p, c, n, _ in PRESS[lang]["charts"]:
        cls = ' class="first"' if p == "1" else ""
        chips += f'<li{cls}>{flag(cur, c)}<span>{esc(n)}</span><b dir="ltr">#{p}</b></li>'
    return f"""<div class="strip"><p>{bw(lang, UI[lang]['strip_title'])}</p><ul tabindex="0" aria-label="{esc(UI[lang]['strip_title'])}">{chips}</ul><p class="strip-note">{bw(lang, UI[lang]['strip_note'])}</p></div>"""


# ------------------------------------------------------------------------------------------------ pages
def page_home(lang):
    u = UI[lang]
    cur = page_path(lang, "")
    alt = page_path("en" if lang == "ar" else "ar", "")
    ld = [{"@context": "https://schema.org", "@type": "VideoGame", "name": "BUNKER LINE: WW2 Tower Defense", "url": SITE + "/" + cur,
           "image": SITE + "/assets/img/og/og-home.jpg", "description": u["home_desc"], "genre": ["Tower defense", "Strategy"],
           "gamePlatform": "Android", "operatingSystem": "Android", "applicationCategory": "Game", "inLanguage": ["en", "ar", "fr", "de", "es", "it", "pt-BR", "ru", "tr", "id", "ja", "ko", "zh-Hans"],
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "author": ORG, "publisher": ORG, "sameAs": [PLAY]},
          dict(ORG, **{"@context": "https://schema.org"})]
    o = head(lang, cur, u["home_title"], u["home_desc"], "og/og-home.jpg", alt, ld)
    o += header(lang, cur, alt, page_path(lang, ""))
    play = PLAY + ("&amp;hl=ar" if lang == "ar" else "")
    o += f"""<section class="hero">
<div class="hero-bg">{hero_img(cur, 'keyart-108', (960, 1600, 2400), ARTICLES['update-1-0-8-dead-tide'][lang]['hero_alt'], eager=True)}</div>
<div class="wrap hero-in">
<a class="pill" href="{rel(cur, page_path(lang, 'news/update-1-0-8-dead-tide/'))}"><b>{u['hero_pill_tag']}</b>{esc(u['hero_pill'])}</a>
<h1 class="sr-only">BUNKER LINE</h1>
<img class="hero-logo" src="{rel(cur, 'assets/img/logo-900.webp')}" alt="BUNKER LINE" width="900" height="637" fetchpriority="high">
<p class="hero-tag">{u['hero_tag']}</p>
<div class="btn-row"><a class="btn btn-gold" href="{play}" rel="noopener">{ICON['play']}{esc(u['cta'])}</a><a class="btn btn-ghost" href="{rel(cur, page_path(lang, 'press/'))}">{esc(u['press_btn'])}</a></div>
{award(lang, cur)}
</div>
</section>
<section class="stats" aria-label="{'أرقام' if lang == 'ar' else 'Numbers'}">
<div class="wrap"><div class="stats-grid">
{''.join(f'<div class="stat"><span class="num" dir="ltr">{esc(n)}</span><span class="lbl">{esc(l)}</span></div>' for n, l in u['stats'])}
</div>
{rank_strip(lang, cur)}
<p class="stats-src">{bw(lang, u['stats_src'])}</p></div>
</section>
<section class="section" id="game">
<div class="wrap">
<div class="section-head"><span class="kicker">{esc(u['game_kicker'])}</span><h2>{esc(u['game_title'])}</h2><p>{esc(u['game_lead'])}</p></div>
<div class="features">
{''.join(f'<article class="feature"><figure><img src="{rel(cur, f"assets/img/shots/{k}-{lang}-540.webp")}" alt="{esc(t)}" width="540" height="960" loading="lazy" decoding="async"></figure><div class="body"><h3>{esc(t)}</h3><p>{esc(d)}</p></div></article>' for k, t, d in u['features'])}
</div>
</div>
</section>
<section class="section tide">
<div class="wrap tide-in">
<div><span class="kicker">{esc(u['tide_kicker'])}</span><h2>{esc(u['tide_title'])}</h2><p class="lead">{esc(u['tide_text'])}</p>
<a class="link-arrow" href="{rel(cur, page_path(lang, 'news/update-1-0-8-dead-tide/'))}">{esc(u['tide_link'])}</a></div>
<div class="tide-shots"><img src="{rel(cur, f'assets/img/shots/zombie-strike-{lang}-540.webp')}" alt="{esc(u['tide_alts'][0])}" width="540" height="960" loading="lazy"><img src="{rel(cur, f'assets/img/shots/zombie-giant-{lang}-540.webp')}" alt="{esc(u['tide_alts'][1])}" width="540" height="960" loading="lazy"></div>
</div>
</section>
<section class="section">
<div class="wrap">
<div class="section-head" style="display:flex;justify-content:space-between;align-items:end;gap:20px;max-width:none;flex-wrap:wrap"><div><span class="kicker">{esc(u['news_kicker'])}</span><h2 style="margin:0">{esc(u['news_title'])}</h2></div><a class="link-arrow" href="{rel(cur, page_path(lang, 'news/'))}">{esc(u['news_all'])}</a></div>
<div class="cards">{''.join(card(lang, cur, s) for s in ARTICLE_ORDER[:3])}</div>
</div>
</section>
<section class="section alt">
<div class="wrap split">
<div><span class="kicker">{esc(u['made_kicker'])}</span><h2>{esc(u['made_title'])}</h2><p class="lead">{esc(u['made_text'])}</p>
<div class="btn-row" style="margin-top:22px"><a class="btn btn-gold" href="{rel(cur, page_path(lang, 'news/the-developer/'))}">{esc(u['made_story'])}</a><a class="btn btn-ghost" href="{rel(cur, page_path(lang, 'studio/'))}">{esc(u['made_studio'])}</a></div></div>
<figure>{hero_img(cur, 'hero-studio', (960, 1920), STUDIO[lang]['hero_alt'], sizes="(max-width: 900px) 100vw, 560px")}</figure>
</div>
</section>
<section class="section tight">
<div class="wrap press-cta">
<div><span class="kicker">{'الملف الصحفي' if lang == 'ar' else 'Press kit'}</span><h2>{esc(u['presscta_title'])}</h2><p>{esc(u['presscta_text'])}</p></div>
<div class="btn-row"><a class="btn btn-gold" href="{rel(cur, page_path(lang, 'press/'))}">{esc(u['presscta_open'])}</a><a class="btn btn-ghost" href="{rel(cur, 'assets/press/bunker-line-press-kit.zip')}" download>{ICON['dl']}{esc(u['presscta_zip'])} <small>(ZIP, {ZIP_MB} MB)</small></a></div>
</div>
</section>
"""
    o += footer(lang, cur)
    return cur, o


def page_news(lang):
    u = UI[lang]
    cur = page_path(lang, "news/")
    alt = page_path("en" if lang == "ar" else "ar", "news/")
    o = head(lang, cur, f"{u['news_page_title']} | BUNKER LINE", u["news_page_desc"], "og/og-home.jpg", alt,
             [{"@context": "https://schema.org", "@type": "CollectionPage", "name": u["news_page_title"], "url": SITE + "/" + cur, "publisher": ORG}])
    o += header(lang, cur, alt, cur)
    o += f"""<section class="page-head"><div class="wrap"><span class="kicker">{esc(u['news_kicker'])}</span><h1>{esc(u['news_page_title'])}</h1><p class="lead">{esc(u['news_page_lead'])}</p></div></section>
<section class="section tight"><div class="wrap"><div class="cards list">
{''.join(card(lang, cur, s, 'featured' if i == 0 else '', eager=(i == 0)) for i, s in enumerate(ARTICLE_ORDER))}
</div></div></section>
"""
    o += footer(lang, cur)
    return cur, o


def page_article(lang, slug):
    u = UI[lang]
    a = ARTICLES[slug]
    t = a[lang]
    cur = page_path(lang, f"news/{slug}/")
    alt = page_path("en" if lang == "ar" else "ar", f"news/{slug}/")
    body = tokens(t["body"], cur, lang)
    if lang == "ar":
        body = bidi_wrap(body)
    mins = read_minutes(t["body"], lang)
    canon = SITE + "/" + cur
    published = f"{a['date']}T{a.get('time', '09:00')}:00+03:00"
    ld = [{"@context": "https://schema.org", "@type": "NewsArticle", "headline": t["short"][:110], "description": t["dek"],
           "image": [SITE + "/assets/img/" + a["og"][lang]], "datePublished": published,
           "dateModified": a.get("modified", published), "inLanguage": lang, "mainEntityOfPage": canon,
           "author": {"@type": "Organization", "name": "MS Studio Games", "url": SITE + "/studio/"}, "publisher": ORG}]
    o = head(lang, cur, f"{t['short']} | BUNKER LINE", t["dek"], a["og"][lang], alt, ld, og_type="article",
             extra=f'<meta property="article:published_time" content="{published}">\n<meta property="article:modified_time" content="{a.get("modified", published)}">\n')
    o += header(lang, cur, alt, page_path(lang, "news/"))
    base, widths = a["hero"][lang]
    share_url = canon
    st = esc(t["short"])
    from urllib.parse import quote
    q_url, q_txt = quote(share_url, safe=""), quote(t["short"], safe="")
    others = [s for s in ARTICLE_ORDER if s != slug][:3]
    o += f"""<article>
<header class="article-head"><div class="wrap">
<a class="kicker" href="{rel(cur, page_path(lang, 'news/'))}" style="text-decoration:none">{esc(t['kicker'])}</a>
<h1>{bw(lang, t['title'])}</h1>
<p class="dek">{bw(lang, t['dek'])}</p>
<div class="byline"><span class="who"><img src="{rel(cur, 'assets/img/icon-192.png')}" alt="" width="32" height="32">{esc(u['by'])}</span>
<span>{u['published']} <time datetime="{a['date']}">{fmt_date(a['date'], lang)}</time></span><span>{read_label(mins, lang)}</span></div>
</div></header>
<figure class="article-hero">{hero_img(cur, base, widths, t['hero_alt'], eager=True, sizes="(max-width: 1240px) 100vw, 1200px")}</figure>
<div class="read prose">
{body}
<div class="art-foot">
<a class="link-arrow" href="{rel(cur, page_path(lang, 'news/'))}">{esc(u['back_news'])}</a>
<div class="share"><span>{esc(u['share'])}</span>
<a href="https://x.com/intent/post?url={q_url}&amp;text={q_txt}" rel="noopener" target="_blank" aria-label="X">{ICON['x']}</a>
<a href="https://www.facebook.com/sharer/sharer.php?u={q_url}" rel="noopener" target="_blank" aria-label="Facebook">{ICON['fb']}</a>
<a href="https://wa.me/?text={q_txt}%20{q_url}" rel="noopener" target="_blank" aria-label="WhatsApp">{ICON['wa']}</a>
<a href="https://www.linkedin.com/sharing/share-offsite/?url={q_url}" rel="noopener" target="_blank" aria-label="LinkedIn">{ICON['in']}</a>
<button type="button" data-share aria-label="{esc(u['copy_link'])}" data-done="{esc(u['copied'])}">{ICON['link']}</button>
</div></div>
</div>
</article>
<section class="section alt"><div class="wrap"><div class="section-head"><span class="kicker">{esc(u['news_kicker'])}</span><h2>{esc(u['related'])}</h2></div>
<div class="cards">{''.join(card(lang, cur, s) for s in others)}</div></div></section>
"""
    o += footer(lang, cur)
    return cur, o


def page_press(lang):
    u, p = UI[lang], PRESS[lang]
    cur = page_path(lang, "press/")
    alt = page_path("en" if lang == "ar" else "ar", "press/")
    o = head(lang, cur, f"{p['title']} | BUNKER LINE", p["desc"], "og/og-home.jpg", alt, [dict(ORG, **{"@context": "https://schema.org"})])
    o += header(lang, cur, alt, cur)
    facts = "".join(f"<div><dt>{esc(k)}</dt><dd>{tokens(v, cur, lang)}</dd></div>" for k, v in p["facts"])
    zip_href = rel(cur, "assets/press/bunker-line-press-kit.zip")
    wrap = bidi_wrap if lang == "ar" else (lambda x: x)
    feats = "".join(f"<li>{esc(f)}</li>" for f in p["features"])
    cols = p["charts_cols"]
    rows = "".join(f'<tr><td class="n"><bdi dir="ltr">#{n}</bdi></td><td>{flag(cur, code)} {esc(c)}</td>' + (f'<td class="x"><bdi>{esc(x)}</bdi></td>' if len(cols) > 2 else "") + '</tr>'
                   for n, code, c, x in p["charts"])
    heads = "".join(f"<th>{h}</th>" for h in cols)
    more = "".join(f"<dt>{bw(lang, a)}</dt><dd>{bw(lang, b)}</dd>" for a, b in p["charts_more"])
    n1 = f"bunker-line-number-one-nz-{lang}-1920x1080.jpg"
    nums = "".join(f'<div><b dir="ltr">{esc(a)}</b><span>{esc(b)}</span><small>{bw(lang, c)}</small></div>' for a, b, c in p["numbers"])
    keys = ["defend", "upgrade", "lab", "tactics", "boss", "endless", "kamikaze", "harbour"]
    names = dict((k, t) for k, t, _ in UI[lang]["features"])
    alts_en = {"defend": "Hold the beach", "upgrade": "Upgrade mid-battle", "lab": "The Secret Lab", "tactics": "Orders from HQ", "boss": "Boss battle: THE BRUTE", "endless": "THE LAST LINE endless mode", "kamikaze": "The Pacific: stop the kamikaze", "harbour": "Defend the harbour"}
    alts_ar = {"defend": "اصمد على الشاطئ", "upgrade": "طوّر وسط المعركة", "lab": "المختبر السري", "tactics": "أوامر القيادة", "boss": "معركة الزعيم THE BRUTE", "endless": "الطور اللانهائي «الخط الأخير»", "kamikaze": "المحيط الهادئ: أوقف الكاميكازي", "harbour": "دافع عن الميناء"}
    alts = alts_ar if lang == "ar" else alts_en
    shots = "".join(tokens(f"[[shot:{k}:{alts[k]}]]", cur, lang).replace('data-lb="g"', 'data-lb="shots"') for k in keys)
    tide_alts = {"zombie-strike": ("Air strike on the horde", "غارة جوية على الحشد"), "zombie-giant-strike": ("Strike on THE TIDE GIANT", "ضربة على العملاق"), "zombie-giant": ("THE TIDE GIANT", "العملاق"), "zombie-wire": ("The horde at the wire", "الحشد عند الأسلاك")}
    tide = "".join(tokens(f"[[shot:{k}:{v[1] if lang == 'ar' else v[0]}]]", cur, lang).replace('data-lb="g"', 'data-lb="tide"') for k, v in tide_alts.items())
    dls = "".join(f'<a class="dl" href="{rel(cur, "assets/" + h)}" download>{ICON["dl"]}{esc(lbl)}</a>' for h, lbl in p["logo_dl"])
    cmdrs = "".join(f'<figure><img src="{rel(cur, f"assets/img/cmdr/{n}-720.webp")}" alt="{n.upper()}" width="520" height="720" loading="lazy"><figcaption>{n.upper()}</figcaption></figure>' for n in ("bulldog", "ada", "duke", "hawk"))
    o += f"""<section class="page-head"><div class="wrap"><span class="kicker">BUNKER LINE</span><h1>{esc(p['title'])}</h1><p class="lead">{esc(p['lead'])}</p>
<div class="btn-row" style="margin-top:22px"><a class="btn btn-gold" href="{zip_href}" download>{ICON['dl']}{esc(p['zip_btn'])} <small>(ZIP, {ZIP_MB} MB)</small></a></div></div></section>
<div class="wrap press-layout">
<aside class="factsheet"><h2>{esc(p['fs_title'])}</h2><dl>{facts}</dl><a class="btn btn-gold" href="{zip_href}" download>{ICON['dl']}{esc(p['zip_btn'])}</a></aside>
<div class="press-main">
<section><h2>{esc(p['s_desc'])}</h2>{wrap(p['description'])}</section>
<section><h2>{esc(p['s_history'])}</h2>{wrap(p['history'])}<p><a class="link-arrow" href="{rel(cur, page_path(lang, 'news/number-one-in-new-zealand/'))}">{esc(p['charts_link'])}</a></p></section>
<section><h2>{esc(p['s_features'])}</h2><ul>{feats}</ul></section>
<section><h2>{esc(p['s_charts'])}</h2><p class="muted">{bw(lang, p['charts_intro'])}</p>
<table class="chart-table"><thead><tr>{heads}</tr></thead><tbody>{rows}</tbody></table>
<dl class="chart-more">{more}</dl>
<p class="note">{bw(lang, p['charts_note'])}</p>
<a class="keyart" href="{rel(cur, 'assets/press/' + n1)}" data-lb="numberone" style="display:block">{hero_img(cur, f'hero-nz-{lang}', (960, 1920), ARTICLES['number-one-in-new-zealand'][lang]['hero_alt'], sizes="(max-width: 1000px) 100vw, 800px")}</a>
<div class="dl-row"><a class="dl" href="{rel(cur, 'assets/press/' + n1)}" download>{ICON["dl"]}{esc(p['charts_img'])}</a></div></section>
<section><h2>{esc(p['s_numbers'])}</h2><div class="numbers">{nums}</div></section>
<section><h2>{esc(p['s_images'])}</h2>
<h3>{esc(p['img_keyart'])}</h3>
<a class="keyart" href="{rel(cur, 'assets/press/bunker-line-1.0.8-key-art-3840x2160.jpg')}" data-lb="keyart" style="display:block">{hero_img(cur, 'keyart-108', (960, 1600, 2400), ARTICLES['update-1-0-8-dead-tide'][lang]['hero_alt'], sizes="(max-width: 1000px) 100vw, 800px")}</a>
<h3 style="margin-top:30px">{esc(p['img_shots'])}</h3><div class="gallery">{shots}</div>
<h3>{esc(p['img_tide'])}</h3><div class="gallery">{tide}</div>
<p class="muted small">{tokens(p['img_other'], cur, lang)}</p></section>
<section><h2>{esc(p['s_logo'])}</h2>
<div class="logos"><div class="on-dark"><img src="{rel(cur, 'assets/img/logo-480.webp')}" alt="BUNKER LINE logo" width="480" height="340" loading="lazy"></div><div class="on-light"><img src="{rel(cur, 'assets/img/logo-480.webp')}" alt="BUNKER LINE logo" width="480" height="340" loading="lazy"></div><div class="on-icon"><img src="{rel(cur, 'assets/img/icon-512.png')}" alt="BUNKER LINE app icon" width="512" height="512" loading="lazy"></div></div>
<div class="dl-row">{dls}</div><p class="muted small" style="margin-top:12px">{esc(p['logo_note'])}</p></section>
<section><h2>{esc(p['s_cmdrs'])}</h2><div class="cmdrs">{cmdrs}</div><p class="muted small" style="margin-top:12px">{esc(p['cmdrs_note'])}</p></section>
<section><h2>{esc(p['s_about'])}</h2><div class="copy-box"><p id="boiler">{esc(p['about'])}</p><button class="copy-btn" type="button" data-copy="#boiler" data-done="{esc(p['copied'])}">{esc(p['copy'])}</button></div></section>
<section><h2>{esc(p['s_team'])}</h2>{p['team']}</section>
<section><h2>{esc(p['s_contact'])}</h2>{tokens(p['contact'], cur, lang)}</section>
</div>
</div>
"""
    o += footer(lang, cur)
    return cur, o


def page_studio(lang):
    u, s = UI[lang], STUDIO[lang]
    cur = page_path(lang, "studio/")
    alt = page_path("en" if lang == "ar" else "ar", "studio/")
    o = head(lang, cur, f"{s['title']} | {'استوديو ألعاب من بغداد' if lang == 'ar' else 'Independent game studio, Baghdad'}", s["desc"], "og/og-studio.jpg", alt,
             [dict(ORG, **{"@context": "https://schema.org"})])
    o += header(lang, cur, alt, cur)
    values = "".join(f"<div><h3>{esc(a)}</h3><p>{esc(b)}</p></div>" for a, b in s["values"])
    meta = "".join(f"<p>{esc(m)}</p>" for m in s["founder_meta"])
    play = PLAY + ("&amp;hl=ar" if lang == "ar" else "")
    wrap = bidi_wrap if lang == "ar" else (lambda x: x)
    o += f"""<section class="studio-hero">{hero_img(cur, 'hero-studio', (960, 1920), s['hero_alt'], eager=True)}
<div class="over"><div class="wrap"><span class="kicker">{'الاستوديو' if lang == 'ar' else 'Studio'}</span><h1>{esc(s['title'])}</h1><p class="lead">{esc(s['lead'])}</p></div></div></section>
<section class="section tight"><div class="read prose" style="padding:0">{wrap(tokens(s['who'], cur, lang))}</div></section>
<section class="section tight alt"><div class="wrap founder">
<div class="founder-card"><div class="mono" aria-hidden="true">MS</div><h3>{esc(s['founder_name'])}</h3><p style="color:var(--gold)">{esc(s['founder_role'])}</p>{meta}</div>
<div class="prose" style="padding:0"><span class="kicker">{esc(s['s_founder'])}</span>{wrap(s['founder_text'])}<a class="link-arrow" href="{rel(cur, page_path(lang, 'news/the-developer/'))}">{esc(s['founder_link'])}</a></div>
</div></section>
<section class="section tight"><div class="wrap"><div class="section-head"><span class="kicker">{esc(s['s_games'])}</span><h2>{esc(s['s_games'])}</h2></div>
<div class="games">
<div class="game-card"><img src="{rel(cur, 'assets/img/keyart-108-960.webp')}" alt="BUNKER LINE" width="960" height="540" loading="lazy">
<div class="body"><span class="badge">{esc(s['bl_badge'])}</span><h3>BUNKER LINE: WW2 Tower Defense</h3><p class="muted">{esc(s['bl_text'])}</p><a class="btn btn-gold" href="{play}" rel="noopener">{ICON['play']}{esc(u['cta'])}</a></div></div>
<div class="game-card soon"><div><b dir="ltr">+{s['soon_num']}</b><p class="muted" style="max-width:22em;margin:12px auto 0">{esc(s['soon_text'])}</p></div></div>
</div></div></section>
<section class="section tight alt"><div class="wrap"><div class="section-head"><span class="kicker">{esc(s['s_values'])}</span><h2>{esc(s['s_values'])}</h2></div><div class="values">{values}</div></div></section>
<section class="section tight"><div class="read prose" style="padding:0"><h2>{esc(s['s_contact'])}</h2>{tokens(s['contact'], cur, lang)}</div></section>
"""
    o += footer(lang, cur)
    return cur, o


def page_404():
    # served at any URL, so links are root-absolute
    u = UI["en"]
    o = f"""<!doctype html><html lang="en" dir="ltr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found | BUNKER LINE</title><meta name="robots" content="noindex">
<link rel="icon" href="/favicon-32.png" sizes="32x32"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}"><link rel="stylesheet" href="/assets/css/site.css?v={VERSION}"></head>
<body><main class="notfound"><div><img src="/assets/img/logo-480.webp" alt="BUNKER LINE" width="320" height="226" style="margin:0 auto 26px;width:320px">
<h1>{u['nf_title']}</h1><p class="lead">{u['nf_text']}<br><span lang="ar" dir="rtl">{UI['ar']['nf_text']}</span></p>
<div class="btn-row" style="justify-content:center;margin-top:20px"><a class="btn btn-gold" href="/">{u['nf_home']}</a><a class="btn btn-ghost" href="/ar/" lang="ar">{UI['ar']['nf_home']}</a></div></div></main></body></html>
"""
    return "404.html", o


def write(path, text):
    full = os.path.join(ROOT, path if path.endswith(".html") or path.endswith(".xml") or path.endswith(".txt") else path + "index.html")
    if os.path.basename(full) == "app-ads.txt":
        raise SystemExit("refusing to write app-ads.txt")
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return full


def main():
    global ZIP_MB
    zp = os.path.join(ROOT, "assets", "press", "bunker-line-press-kit.zip")
    ZIP_MB = round(os.path.getsize(zp) / 1e6) if os.path.exists(zp) else 0
    pages = []
    for lang in ("en", "ar"):
        pages.append(page_home(lang))
        pages.append(page_news(lang))
        for slug in ARTICLE_ORDER:
            pages.append(page_article(lang, slug))
        pages.append(page_press(lang))
        pages.append(page_studio(lang))
    pages.append(page_404())
    for cur, text in pages:
        write(cur, text)
    # sitemap with language alternates
    today = date.today().isoformat()
    urls = []
    for cur, _ in pages:
        if cur == "404.html" or cur.startswith("ar/"):
            continue
        ar = "ar/" + cur
        for loc in (cur, ar):
            urls.append(f"""<url><loc>{SITE}/{loc}</loc><lastmod>{today}</lastmod>
<xhtml:link rel="alternate" hreflang="en" href="{SITE}/{cur}"/><xhtml:link rel="alternate" hreflang="ar" href="{SITE}/{ar}"/></url>""")
    sm = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
          'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n")
    write("sitemap.xml", sm)
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    print(f"built {len(pages)} pages, zip {ZIP_MB} MB")


ZIP_MB = 0
if __name__ == "__main__":
    main()
