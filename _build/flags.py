"""Writes the flags used in the chart lists as small SVG files, taken from the Twemoji colour font.

Twemoji graphics: Copyright Twitter, Inc and other contributors, licensed CC BY 4.0
(https://creativecommons.org/licenses/by/4.0/). The article that shows them carries the credit.

    python _build/flags.py path/to/TwemojiMozilla.ttf
"""
import os, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "img", "flags")
CODES = "IQ LY YE CO EG CA EC PE AR GB TH UZ MX DZ US KZ PK ID VN MA PH IN TR".split()


def main(font_path):
    t = TTFont(font_path)
    cm, gs = t.getBestCmap(), t.getGlyphSet()
    layers, pal = t["COLR"].ColorLayers, t["CPAL"].palettes[0]
    lig = {}
    for lk in t["GSUB"].table.LookupList.Lookup:
        for st in lk.SubTable:
            st = getattr(st, "ExtSubTable", st)
            if getattr(st, "ligatures", None):
                for first, sets in st.ligatures.items():
                    for l in sets:
                        lig[(first, *l.Component)] = l.LigGlyph
    os.makedirs(OUT, exist_ok=True)
    for c in CODES:
        g = lig[tuple(cm[0x1F1E6 + ord(ch) - 65] for ch in c)]
        bp = BoundsPen(gs)
        paths, x0, y0, x1, y1 = [], 1e9, 1e9, -1e9, -1e9
        for layer in layers[g]:
            pen = SVGPathPen(gs, ntos=lambda v: ("%.1f" % v).rstrip("0").rstrip("."))
            gs[layer.name].draw(pen)
            b = BoundsPen(gs)
            gs[layer.name].draw(b)
            if b.bounds:
                x0, y0, x1, y1 = min(x0, b.bounds[0]), min(y0, b.bounds[1]), max(x1, b.bounds[2]), max(y1, b.bounds[3])
            col = pal[layer.colorID]
            op = "" if col.alpha == 255 else f' fill-opacity="{col.alpha / 255:.3f}"'
            paths.append(f'<path fill="#{col.red:02x}{col.green:02x}{col.blue:02x}"{op} d="{pen.getCommands()}"/>')
        w, h = x1 - x0, y1 - y0
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}"><!-- Twemoji, CC BY 4.0 -->'
               f'<g transform="translate({-x0:g} {y1:g}) scale(1 -1)">{"".join(paths)}</g></svg>')
        with open(os.path.join(OUT, c.lower() + ".svg"), "w", encoding="utf-8", newline="\n") as f:
            f.write(svg)
    print("flags:", len(CODES), "->", OUT, f"({w:g} x {h:g})")


if __name__ == "__main__":
    main(sys.argv[1])
