"""Builds the profile README tiles: one per Nakhla tool, and one that gets them all.
The keycaps come from assets/logos (written by nakhla-brand/tools/keys.mjs). Texts carry
their own cut-down Rubik, so they look the same everywhere.

Run:  uv run --with fonttools --with brotli tools/make.py
The font is read from NAKHLA_FONTS (default: the brand folder)."""
import base64
import io
import os
import re
from xml.sax.saxutils import escape as esc

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

A = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
FONT = os.path.join(os.environ.get("NAKHLA_FONTS", "D:/Dev/nakhla-brand/fonts"), "rubik.ttf")
INK, CREAM, ORANGE, AMBER, DARK = "#17120E", "#F6EBDA", "#FF6D00", "#FFB300", "#2A211B"


def face(wght, text):
    font = instancer.instantiateVariableFont(TTFont(FONT), {"wght": wght})
    o = subset.Options()
    o.flavor, o.layout_features, o.name_IDs = "woff2", ["*"], []
    s = subset.Subsetter(o)
    s.populate(text=text + " \u200f")
    s.subset(font)
    font.flavor = "woff2"
    out = io.BytesIO()
    font.save(out)
    return f"@font-face{{font-family:R{wght};src:url(data:font/woff2;base64,{base64.b64encode(out.getvalue()).decode()})}}"


def t(x, y, s, size, wght, fill=INK, anchor="middle", rtl=True):
    s = f"\u200f{esc(s)}\u200f" if rtl else esc(s)
    d = ' direction="rtl"' if rtl else ""
    return f'<text x="{x}" y="{y}" font-family="R{wght},sans-serif" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{d}>{s}</text>'


def svg(w, h, label, body, css=""):
    used = {}
    for wght, s in re.findall(r'font-family="R(\d+),[^>]*>(.*?)</text>', body, re.S):
        used[wght] = used.get(wght, "") + s
    style = "".join(face(int(k), v) for k, v in used.items()) + css
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(label)}">'
            f"<title>{esc(label)}</title><style>{style}</style>{body}</svg>\n")


def cap(k, x, y, size, cls=""):
    inner = re.sub(r"^<svg[^>]*>|</svg>\s*$", "", open(os.path.join(A, "logos", k + ".svg"), encoding="utf-8").read().strip())
    return f'<g transform="translate({x} {y}) scale({size / 100})">{inner.replace('class="cap"', f'class="{cls}"')}</g>'


# key, name, one line, tile colour
TILES = [("ai", "AI", "ذكاء اصطناعي على جهازك", ORANGE), ("boost", "Boost", "ويندوز أسرع وألعاب أنعم", CREAM),
         ("tweak", "Tweak", "مئة تحسين، وكلها ترجع", DARK), ("get", "Get", "تحميل أسرع ويكمل", AMBER),
         ("cyber", "Cyber", "يفحص ملفاتك وشبكتك", DARK), ("task", "Task", "وش يستهلك جهازك؟", CREAM),
         ("motion", "Motion", "حركتك على شخصية 3D", ORANGE), ("nakhla", "Nakhla", "حمّلها كلها من مكان واحد", AMBER)]


def tile(k, name, line, bg):
    fg = CREAM if bg == DARK else INK
    # 8 px of air under the tile: README images sit directly on each other
    b = (f'<rect width="480" height="128" rx="24" fill="{bg}"/>' + cap(k, 368, 16, 96)
         + t(346, 60, name, 36, 800, fg, "end", rtl=False) + t(346, 98, line, 23, 500, fg, "start"))
    return svg(480, 136, f"Nakhla {name}" if k != "nakhla" else "Nakhla", b)


def write(name, text):
    path = os.path.join(A, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    for k, name, line, bg in TILES:
        write(f"tiles/{k}.svg", tile(k, name, line, bg))
    print("ok", len(TILES))
