"""Builds the profile README images in the Nakhla look: ink, thin lines, sharp corners,
yellow on one or two things only. Every image carries its own fonts (Readex Pro for
headings, IBM Plex Sans Arabic for text), cut down to the letters it uses, so the profile
looks the same on every computer.

Run:  <python with fonttools + brotli> tools/make.py
Fonts are read from NAKHLA_FONTS (the Nakhla brand folder); tool logos from assets/logos/."""
import base64
import io
import os
import re
from xml.sax.saxutils import escape as esc

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
A = os.path.join(ROOT, "assets")
FONTS = os.environ.get("NAKHLA_FONTS", "D:/Dev/nakhla-brand/fonts")
INK, LINE, LINE2 = "#0B0B0C", "#2B2B2F", "#3A3A40"
TX, TX2, MUT, FAINT, ACC = "#F3F3F0", "#D4D4CF", "#A6A6A0", "#6E6E69", "#F5C518"
HEAD, BODY = "NakhlaHead", "NakhlaBody"
W = 1000

# id, name, repo, category, one line (ar), english line, stack
TOOLS = [
    ("ai", "Nakhla AI", "blazma-ai", "ذكاء اصطناعي", "ذكاء اصطناعي يشتغل على جهازك، بدون اشتراك ومحادثاتك ما تطلع منه", "Local AI chat, device monitor and VS Code helper", "Electron · llama.cpp"),
    ("boost", "Nakhla Boost", "Blazma-Boost", "ويندوز والألعاب", "أكثر من 200 برنامج تثبّتها بضغطة، مع تحسينات الألعاب وحرارة الجهاز", "One-click apps, game tweaks and live temperatures", "PowerShell · WPF"),
    ("tweak", "Nakhla Tweak", "Blazma-Tweak", "ويندوز والرام", "100 تحسين لويندوز ترجع بضغطة، وفحص للجهاز وتنظيف لبدء التشغيل", "Reversible Windows and RAM tweaks", "PowerShell · WPF"),
    ("cyber", "Nakhla Cyber", "Blazma-Cyber", "حماية", "يفحص الملفات والروابط والشبكة، ويعطيك تقرير واضح بالعربي", "Defensive security for home PCs", "TypeScript · React"),
    ("get", "Nakhla Get", "Blazma-Get", "تحميل", "مدير تحميل مجاني بواجهة عربية، يقسّم الملف ويحمّل أسرع", "Free download manager, faster with split downloads", "Kotlin"),
    ("motion", "Nakhla Motion", "nakhla-motion-releases", "أنيميشن", "حركة الإنسان من فيديو على شخصية ثلاثية الأبعاد، تعدّلها وتصدّرها للألعاب", "Motion capture from video onto 3D characters", "Rust · Tauri"),
]
TECH = ["PowerShell", "TypeScript", "Kotlin", "Rust", "React", "Electron", "WPF", "Windows"]

PALM = ('<g fill="{fg}"><path d="M24 16.5 Q14 6 3 14.5 Q14 10.5 24 19.5 Z"/><path d="M 24 16.5 Q 34 6 45 14.5 Q 34 10.5 24 19.5 Z"/>'
        '<path d="M24 16.5 Q18 3 8.5 4 Q18.5 8 24 18.5 Z"/><path d="M 24 16.5 Q 30 3 39.5 4 Q 29.5 8 24 18.5 Z"/>'
        '<path d="M24 17.5 Q11 16 6 29 Q13 19.5 24 21 Z"/><path d="M 24 17.5 Q 37 16 42 29 Q 35 19.5 24 21 Z"/>'
        '<path d="M23.2 17 Q21.5 8 25 2 Q27 10 25.6 17 Z"/><path d="M22.4 19 L25.6 19 L25 42 L20.4 42 Z"/></g>'
        '<g stroke="{bg}" stroke-width="1.3"><path d="M20.8 25.5h6M20.8 30.5h6M20.4 35.5h6"/></g><rect x="15" y="42" width="16" height="2.8" fill="{fg}"/>')

# ------------------------------------------------------------------ fonts
_head = instancer.instantiateVariableFont(TTFont(os.path.join(FONTS, "readex.ttf")), {"HEXP": 0})
_body = TTFont(os.path.join(FONTS, "plex-arabic.ttf"))
_bold = instancer.instantiateVariableFont(_head, {"wght": 700}, inplace=False)


def width(s, size):
    """Width of a plain Latin string in Readex bold (no shaping needed), in px."""
    cmap, hmtx, upm = _bold.getBestCmap(), _bold["hmtx"], _bold["head"].unitsPerEm
    return sum(hmtx[cmap[ord(c)]][0] for c in s if ord(c) in cmap) * size / upm


def cut(font, text):
    """The font with only the letters in text (plus Arabic joining forms), as base64 woff2."""
    tmp = io.BytesIO()
    font.save(tmp)
    tmp.seek(0)
    copy = TTFont(tmp)
    opts = subset.Options()
    opts.flavor = "woff2"
    opts.layout_features = ["*"]
    opts.name_IDs = []
    s = subset.Subsetter(opts)
    s.populate(text=text + " ·،")
    s.subset(copy)
    copy.flavor = "woff2"
    out = io.BytesIO()
    copy.save(out)
    return base64.b64encode(out.getvalue()).decode()


def texts(svg_body, family):
    found = re.findall(r'<text[^>]*font-family="' + family + r'"[^>]*>(.*?)</text>', svg_body, re.S)
    return "".join(found).replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")


def svg(w, h, label, body, bg=INK):
    inner = f'  <rect width="{w}" height="{h}" fill="{bg}"/>\n{body}\n'
    style = []
    for fam, font in ((HEAD, _head), (BODY, _body)):
        used = texts(inner, fam)
        if used:
            style.append(f"@font-face{{font-family:{fam};src:url(data:font/woff2;base64,{cut(font, used)}) format('woff2');}}")
    defs = f"  <defs><style>{''.join(style)}</style></defs>\n" if style else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">\n'
            f"  <title>{esc(label)}</title>\n{defs}{inner}</svg>\n")


def t(x, y, s, size, fill, fam=BODY, wght=400, anchor="end", rtl=True):
    s = ("\u200f" + esc(s) + "\u200f") if rtl else esc(s)
    return (f'  <text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" font-weight="{wght}" '
            f'fill="{fill}" text-anchor="{anchor}">{s}</text>')


def palm(x, y, size, bg, fg):
    return (f'  <svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="0 0 48 48">'
            f'<rect width="48" height="48" fill="{bg}"/>{PALM.format(bg=bg, fg=fg)}</svg>')


def logo(tid, x, y, size):
    inner = open(os.path.join(A, "logos", tid + ".svg"), encoding="utf-8").read().strip()
    inner = re.sub(r"^<svg[^>]*>", "", inner)
    inner = re.sub(r"</svg>$", "", inner)
    return f'  <svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="0 0 34 34">{inner}</svg>'


def line(y, x1=0, x2=W, c=LINE):
    return f'  <rect x="{x1}" y="{y}" width="{x2 - x1}" height="1" fill="{c}"/>'


# ------------------------------------------------------------------ images
def hero():
    stats = [(str(len(TOOLS)), "أدوات"), ("100%", "مجانية"), ("0", "تتبع أو حسابات"), ("AR", "واجهة عربية")]
    b = [
        palm(64, 56, 176, ACC, INK),
        t(936, 78, "استوديو نخلة · Nakhla Studio", 16, MUT, HEAD, 500),
        t(936, 146, "أدوات ويندوز عربية", 56, TX, HEAD, 700),
        t(936, 214, "مجانية ومفتوحة المصدر", 56, FAINT, HEAD, 700),
        t(936, 258, "Free, open-source Windows tools with a native Arabic interface · by kateba", 15, FAINT, rtl=False),
        line(296),
    ]
    for i, (big, lab) in enumerate(stats):
        right = W - i * 250
        if i:
            b.append(f'  <rect x="{right}" y="297" width="1" height="111" fill="{LINE}"/>')
        b.append(t(right - 36, 352, big, 34, TX, HEAD, 600, rtl=False))
        b.append(t(right - 36, 382, lab, 15, MUT))
    return svg(W, 408, "Nakhla · أدوات ويندوز عربية، مجانية ومفتوحة المصدر", "\n".join(b))


def btn_site():
    b = [palm(410, 18, 28, INK, ACC), t(396, 40, "موقع أدوات نخلة", 19, INK, HEAD, 700)]
    return svg(490, 64, "mr-kateba.github.io", "\n".join(b), bg=ACC)


def btn_launcher():
    b = [f'  <rect x="0.5" y="0.5" width="489" height="63" fill="none" stroke="{LINE2}"/>',
         f'  <g fill="none" stroke="{TX}" stroke-width="2"><path d="M424 20v15M417 29l7 7 7-7M415 42h18"/></g>',
         t(400, 40, "حمّل لانشر نخلة", 19, TX, HEAD, 700)]
    return svg(490, 64, "Nakhla launcher", "\n".join(b))


def section():
    b = [t(960, 60, "الأدوات", 30, TX, HEAD, 700),
         t(40, 60, f"{len(TOOLS):02d}", 30, ACC, HEAD, 600, anchor="start", rtl=False),
         t(86, 60, "tools", 15, FAINT, anchor="start", rtl=False),
         line(91)]
    return svg(W, 92, "الأدوات · Tools", "\n".join(b))


def row(i, tool):
    tid, name, _repo, cat, ar, en, stack = tool
    b = [
        logo(tid, 896, 30, 64),
        t(872, 58, name, 26, TX, HEAD, 700, rtl=False),
        t(872 - width(name, 26) - 16, 58, cat, 14, MUT),
        t(872, 90, ar, 17, TX2),
        t(872, 116, en, 13, FAINT, rtl=False),
        t(40, 60, f"{i + 1:02d}", 28, LINE2, HEAD, 300, anchor="start", rtl=False),
        t(40, 90, stack, 14, MUT, HEAD, 400, anchor="start", rtl=False),
        line(143),
    ]
    return svg(W, 144, name, "\n".join(b))


def footer():
    b = [
        t(960, 52, "مبنية باستخدام", 15, MUT, HEAD, 500),
        t(960, 92, "   ·   ".join(TECH), 20, TX2, HEAD, 500, rtl=False),
        line(124),
        palm(932, 152, 28, ACC, INK),
        t(918, 172, "كل أدوات نخلة مجانية، بدون حسابات وبدون تتبع", 16, TX2),
        t(40, 172, "mr-kateba.github.io", 15, FAINT, HEAD, 400, anchor="start", rtl=False),
    ]
    return svg(W, 208, "Built with " + ", ".join(TECH), "\n".join(b))


def write(name, text):
    with open(os.path.join(A, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    os.makedirs(os.path.join(A, "rows"), exist_ok=True)
    write("hero.svg", hero())
    write("btn-site.svg", btn_site())
    write("btn-launcher.svg", btn_launcher())
    write("section-tools.svg", section())
    for i, tool in enumerate(TOOLS):
        write(os.path.join("rows", tool[0] + ".svg"), row(i, tool))
    write("footer.svg", footer())
    print("ok", len(TOOLS), "rows")
