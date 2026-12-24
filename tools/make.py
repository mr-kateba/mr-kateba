"""Builds the profile README images: a keyboard where every key is a Nakhla tool.
The keys come from assets/logos (written by nakhla-brand/tools/keys.mjs) and press
themselves in turn. Texts carry their own cut-down Rubik, so they look the same everywhere.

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
INK, CREAM, ORANGE, DEEP, AMBER = "#17120E", "#F6EBDA", "#FF6D00", "#A84300", "#FFB300"
KEYS = ["ai", "boost", "tweak", "get", "cyber", "task", "motion"]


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
    return f'<text x="{x}" y="{y}" font-family="R{wght},sans-serif" font-size="{size}" fill="{fill}" text-anchor="{anchor}">{s}</text>'


def svg(w, h, label, body, css=""):
    used = {}
    for wght, s in re.findall(r'font-family="R(\d+),[^>]*>(.*?)</text>', body, re.S):
        used[wght] = used.get(wght, "") + s
    style = "".join(face(int(k), v) for k, v in used.items()) + css
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(label)}">'
            f"<title>{esc(label)}</title><style>{style}</style>{body}</svg>\n")


def key(i, k):
    inner = re.sub(r"^<svg[^>]*>|</svg>\s*$", "", open(os.path.join(A, "logos", k + ".svg"), encoding="utf-8").read().strip())
    css = (f".cap{{animation:p 9s {i * .5 + 1:.1f}s infinite cubic-bezier(.22,1,.36,1)}}"
           "@keyframes p{0%,5%,100%{transform:none}2%{transform:translateY(9px)}}@media(prefers-reduced-motion:reduce){.cap{animation:none}}")
    return svg(108, 104, "Nakhla " + k.capitalize().replace("Ai", "AI"), f'<g transform="translate(4 2)">{inner}</g>', css)


def hero():
    b = (f'<rect width="1000" height="330" rx="30" fill="{ORANGE}"/>'
         + t(500, 150, "جهازك تعبان؟ صلّحه.", 100, 900)
         + t(500, 222, "سبع أدوات لويندوز، مجانية. كل زر تحت أداة.", 34, 500)
         + t(500, 274, "Seven free Windows tools. Every key below is one of them. By kateba", 23, 500, rtl=False))
    return svg(1000, 330, "نخلة: سبع أدوات لويندوز، مجانية · Nakhla: seven free Windows tools", b)


def bar(label, text, w, top, side):
    b = (f'<rect y="4" width="{w}" height="92" rx="20" fill="{side}"/><rect x="10" width="{w - 20}" height="78" rx="15" fill="{top}"/>' + t(w / 2, 50, text, 30, 800))
    return svg(w, 98, label, b)


def write(name, text):
    path = os.path.join(A, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    write("hero.svg", hero())
    for i, k in enumerate(KEYS):
        write(f"keys/{k}.svg", key(i, k))
    write("space.svg", bar("حمّل نخلة · Get Nakhla", "حمّلها كلها من نخلة", 650, ORANGE, DEEP))
    write("enter.svg", bar("الموقع · Website", "الموقع", 330, AMBER, "#AE7600"))
    print("ok")
