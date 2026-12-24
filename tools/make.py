"""Builds the profile README images: the site's game playing by itself, and two wide keys.
The keycaps come from assets/logos (written by nakhla-brand/tools/keys.mjs). Texts carry their own cut-down Rubik, so they look the same everywhere.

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


# What each key says on the small screen while it repairs its problem.
SAY = {"ai": "AI يجاوبك بدون إنترنت", "boost": "Boost يسرّع ويندوز والألعاب", "tweak": "Tweak يضبط ويندوز على كيفك",
       "get": "Get ينزّل أسرع ويكمل", "cyber": "Cyber يحجر الملف الخبيث", "task": "Task يقفل اللي يأكل جهازك", "motion": "Motion يحرّك شخصيتك"}
# The seven problems, drawn in a 104 x 66 window.
BAD = {
    "ai": '<path d="M44 34a8 8 0 1 1 11 7q-3 2-3 5" fill="none" stroke="#B32300" stroke-width="5" stroke-linecap="round"/><circle cx="52" cy="56" r="3.200" fill="#B32300"/>',
    "boost": f'<rect y="18" width="104" height="48" fill="#2B1A3A"/><path d="M0 58h104v8H0z" fill="{ORANGE}"/><path d="M18 42h16v16H18zM40 34h16v16H40zM70 46h9v12h-9z" fill="{CREAM}"/>',
    "tweak": '<g fill="#A6967F"><rect x="62" y="24" width="30" height="14" rx="7"/><rect x="62" y="44" width="30" height="14" rx="7"/><path d="M12 28h36v6H12zM12 48h28v6H12z"/></g><g fill="#fff"><circle cx="69" cy="31" r="5"/><circle cx="69" cy="51" r="5"/></g>',
    "get": f'<rect x="12" y="36" width="80" height="14" rx="5" fill="#D9C9B2"/><rect x="12" y="36" width="13" height="14" rx="5" fill="{ORANGE}"/>',
    "cyber": f'<rect y="18" width="104" height="48" fill="{AMBER}"/><path d="M52 24v19" stroke="{INK}" stroke-width="7" stroke-linecap="round"/><circle cx="52" cy="56" r="4.200" fill="{INK}"/>',
    "task": f'<rect y="18" width="104" height="48" fill="{INK}"/><path d="M0 66V30l13 5 13-9 13 7 13-8 13 6 13-7 13 8 13-6v40z" fill="#D93A00"/>',
    "motion": '<rect y="18" width="104" height="48" fill="#3B2F27"/><g stroke="#B7A68E" stroke-width="5" stroke-linecap="round" fill="none"><path d="M52 34v14M34 37h36M52 48l-6 13M52 48l6 13"/></g><circle cx="52" cy="26" r="5" fill="#B7A68E"/>',
}
PLACE = {"ai": (18, 14, -3), "get": (14, 96, 2), "task": (20, 178, -2), "boost": (488, 12, 3), "cyber": (492, 96, -3), "tweak": (484, 180, 2), "motion": (253, 188, -1)}


def play():
    """The site's game, playing by itself: a key goes down, its problem closes, the screen fills up."""
    total, first, step = 19.0, 1.6, 1.9
    pc = lambda sec: f"{sec / total * 100:.2f}%"
    css, wins, says = [], "", ""
    fill = ["0%{transform:translateY(262px)}"]
    for n, k in enumerate(KEYS):
        at = first + n * step
        css.append(f".k{n}{{animation:k{n} {total}s infinite cubic-bezier(.22,1,.36,1)}}@keyframes k{n}{{0%,{pc(at - .12)}{{transform:none}}{pc(at)}{{transform:translateY(11px)}}{pc(at + .3)},{pc(total - .8)}{{transform:translateY(7px)}}{pc(total - .5)},100%{{transform:none}}}}")
        css.append(f".w{n}{{transform-box:fill-box;transform-origin:center;animation:w{n} {total}s infinite}}@keyframes w{n}{{0%,{pc(at)}{{transform:none;opacity:1}}{pc(at + .12)}{{transform:scale(1.12);opacity:1}}{pc(at + .42)},{pc(total - .5)}{{transform:scale(.1);opacity:0}}{pc(total - .1)},100%{{transform:none;opacity:1}}}}")
        css.append(f".s{n}{{opacity:0;animation:s{n} {total}s infinite}}@keyframes s{n}{{0%,{pc(at)}{{opacity:0}}{pc(at + .15)},{pc(at + step - .1)}{{opacity:1}}{pc(at + step)},100%{{opacity:0}}}}")
        fill.append(f"{pc(at)}{{transform:translateY({262 * (1 - n / 7):.0f}px)}}{pc(at + .3)}{{transform:translateY({262 * (1 - (n + 1) / 7):.0f}px)}}")
        x, y, r = PLACE[k]
        wins += (f'<g transform="translate({x} {y}) rotate({r} 52 33)"><g class="w{n}" clip-path="url(#w)"><rect width="104" height="66" fill="{CREAM}"/>{BAD[k]}'
                 f'<rect width="104" height="18" fill="#574539"/><path d="M88 5.500l7 7M95 5.500l-7 7" stroke="{CREAM}" stroke-width="2.200" stroke-linecap="round"/></g></g>')
        # the line sits on ink until the fill reaches it, then on orange
        says += t(305, 174, SAY[k], 22, 600, INK if n >= 2 else CREAM).replace("<text ", f'<text class="s{n}" ')
    end, mid = first + 7 * step, first + 3 * step + .3
    fill.append(f"{pc(total - .8)}{{transform:none}}{pc(total - .3)},100%{{transform:translateY(262px)}}")
    css.append(f".f{{transform:translateY(262px);animation:f {total}s infinite}}@keyframes f{{{''.join(fill)}}}")
    css.append(f".a{{animation:a {total}s infinite}}@keyframes a{{0%,{pc(mid)}{{opacity:1}}{pc(mid + .1)},{pc(total - .3)}{{opacity:0}}{pc(total - .2)},100%{{opacity:1}}}}")
    css.append(f".b{{opacity:0;animation:b {total}s infinite}}@keyframes b{{0%,{pc(mid)}{{opacity:0}}{pc(mid + .1)},{pc(end - .1)}{{opacity:1}}{pc(end)},100%{{opacity:0}}}}")
    css.append(f".c{{opacity:0;animation:c {total}s infinite}}@keyframes c{{0%,{pc(end)}{{opacity:0}}{pc(end + .1)},{pc(total - .7)}{{opacity:1}}{pc(total - .5)},100%{{opacity:0}}}}")
    css.append(f".i{{animation:i {total}s infinite}}@keyframes i{{0%,{pc(first)}{{opacity:1}}{pc(first + .1)},{pc(total - .2)}{{opacity:0}}100%{{opacity:1}}}}")
    css.append("@media(prefers-reduced-motion:reduce){*{animation:none!important}}")
    keys = "".join(cap(k, 662 + (n % 4) * 80 + (n // 4) * 40, 40 + (n // 4) * 88, 76, f"k{n}") for n, k in enumerate(KEYS))
    b = (f'<defs><clipPath id="s"><rect width="610" height="262" rx="18"/></clipPath><clipPath id="w"><rect width="104" height="66" rx="9"/></clipPath></defs>'
         f'<rect width="1000" height="302" rx="28" fill="#EADCC8"/><g transform="translate(20 20)" clip-path="url(#s)"><rect width="610" height="262" fill="{INK}"/><rect class="f" width="610" height="262" fill="{ORANGE}"/>'
         + t(305, 124, "جهازك تعبان.", 54, 900, CREAM).replace("<text ", '<text class="a" ') + t(305, 124, "قرّبنا نخلص.", 54, 900).replace("<text ", '<text class="b" ')
         + t(305, 174, "شوف كيف تصلّحه", 22, 600, CREAM).replace("<text ", '<text class="i" ')
         + '<g class="c">' + t(305, 136, "صار نظيف.", 76, 900) + t(305, 186, "سبع أدوات لويندوز، مجانية", 27, 600) + "</g>" + says + wins + "</g>"
         + keys + t(820, 252, "نخلة من kateba", 24, 800))
    return svg(1000, 302, "نخلة: سبع أدوات لويندوز تصلّح جهازك · Nakhla: seven free Windows tools that fix a tired PC", b, "".join(css))


def bar(label, text, w, top, side):
    b = (f'<rect y="4" width="{w}" height="92" rx="20" fill="{side}"/><rect x="10" width="{w - 20}" height="78" rx="15" fill="{top}"/>' + t(w / 2, 50, text, 30, 800))
    return svg(w, 98, label, b)


def write(name, text):
    path = os.path.join(A, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    write("play.svg", play())
    write("space.svg", bar("حمّل نخلة · Get Nakhla", "حمّلها كلها من نخلة", 650, ORANGE, DEEP))
    write("enter.svg", bar("الموقع · Website", "الموقع", 330, AMBER, "#AE7600"))
    print("ok")
