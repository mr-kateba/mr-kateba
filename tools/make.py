"""Builds the profile README images (banner, site button, highlights, tool cards)
in the Nakhla look: ink panels, 1px lines, sharp corners, one yellow accent.
Run: python tools/make.py   (tool logos are read from assets/logos/)."""
import os
import re
from xml.sax.saxutils import escape as esc

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
A = os.path.join(ROOT, "assets")
INK, PANEL, RAISED, LINE, LINE2 = "#0B0B0C", "#141416", "#1C1C1F", "#2B2B2F", "#3A3A40"
TX, TX2, MUT, FAINT, ACC = "#F3F3F0", "#D4D4CF", "#A6A6A0", "#6E6E69", "#F5C518"
FONT = "'Segoe UI', 'Noto Sans Arabic', Tahoma, Arial, sans-serif"

# id, name, repo, tag (ar), two description lines (ar), english line, stack
TOOLS = [
    ("ai", "Nakhla AI", "blazma-ai", "ذكاء اصطناعي على جهازك", "محادثة مع ذكاء اصطناعي يشتغل على جهازك،", "بدون اشتراك، ومحادثاتك ما تطلع منه", "Local AI, device monitor, VS Code", "Electron · llama.cpp"),
    ("boost", "Nakhla Boost", "Blazma-Boost", "تحسين ويندوز والألعاب", "تثبيت أكثر من 200 برنامج بضغطة، تحسينات", "الألعاب، مواصفات الجهاز وحرارته مباشرة", "Windows tuning for gamers", "PowerShell · WPF"),
    ("tweak", "Nakhla Tweak", "Blazma-Tweak", "تحسين ويندوز والرام", "100 تحسين ترجع بضغطة، فحص ذكي للجهاز،", "حذف التطبيقات الزايدة وبرامج بدء التشغيل", "Windows & RAM tweaks", "PowerShell · WPF"),
    ("cyber", "Nakhla Cyber", "Blazma-Cyber", "حماية دفاعية", "فحص الملفات والتنزيلات وبرامج بدء التشغيل", "والشبكة، بتقرير واضح بالعربي", "Defensive security for home PCs", "TypeScript · React"),
    ("get", "Nakhla Get", "Blazma-Get", "مدير تحميل", "مدير تحميل مجاني بواجهة عربية، بديل لـ IDM", "بدون كراك، ويحمّل أسرع بتقسيم الملف", "Download manager", "Kotlin"),
]
PALM_SVG = '<g fill="{fg}"><path d="M24 16.5 Q14 6 3 14.5 Q14 10.5 24 19.5 Z"/><path d="M 24 16.5 Q 34 6 45 14.5 Q 34 10.5 24 19.5 Z"/><path d="M24 16.5 Q18 3 8.5 4 Q18.5 8 24 18.5 Z"/><path d="M 24 16.5 Q 30 3 39.5 4 Q 29.5 8 24 18.5 Z"/><path d="M24 17.5 Q11 16 6 29 Q13 19.5 24 21 Z"/><path d="M 24 17.5 Q 37 16 42 29 Q 35 19.5 24 21 Z"/><path d="M23.2 17 Q21.5 8 25 2 Q27 10 25.6 17 Z"/><path d="M22.4 19 L25.6 19 L25 42 L20.4 42 Z"/></g><g stroke="{bg}" stroke-width="1.3"><path d="M20.8 25.5h6M20.8 30.5h6M20.4 35.5h6"/></g><rect x="15" y="42" width="16" height="2.8" fill="{fg}"/>'


def palm(bg, fg):
    return f'<rect width="48" height="48" fill="{bg}"/>' + PALM_SVG.format(bg=bg, fg=fg)


def logo(tid, x, y, size):
    inner = open(os.path.join(A, "logos", tid + ".svg"), encoding="utf-8").read().strip()
    inner = re.sub(r"^<svg[^>]*>", "", inner)
    inner = re.sub(r"</svg>$", "", inner)
    return f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="0 0 34 34">{inner}</svg>'


def frame(w, h, label, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">\n'
            f'  <title>{esc(label)}</title>\n'
            f'  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="4" fill="{PANEL}" stroke="{LINE}"/>\n'
            f'{body}\n</svg>\n')


def rtl(s):
    """Right-to-left mark on both ends, so a trailing comma stays on the left end."""
    return "\u200f" + esc(s) + "\u200f"


def write(name, svg):
    with open(os.path.join(A, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)


def card(t):
    tid, name, _repo, tag, l1, l2, en, stack = t
    tag_w = 14 + len(tag) * 7.2
    body = "\n".join([
        f'  <rect x="1" y="1" width="438" height="3" fill="{ACC}"/>',
        "  " + logo(tid, 364, 24, 52),
        f'  <g font-family="{FONT}">',
        f'    <text x="348" y="50" font-size="22" font-weight="700" fill="{TX}" text-anchor="end">{esc(name)}</text>',
        f'    <rect x="{348 - tag_w:.1f}" y="62" width="{tag_w:.1f}" height="21" fill="{RAISED}" stroke="{LINE2}"/>',
        f'    <text x="341" y="77" font-size="12.5" fill="{ACC}" text-anchor="end">{rtl(tag)}</text>',
        f'    <text x="416" y="116" font-size="14.5" fill="{TX2}" text-anchor="end">{rtl(l1)}</text>',
        f'    <text x="416" y="138" font-size="14.5" fill="{TX2}" text-anchor="end">{rtl(l2)}</text>',
        "  </g>",
        f'  <line x1="24" y1="152" x2="416" y2="152" stroke="{LINE}"/>',
        f'  <g font-family="{FONT}" font-size="12" fill="{FAINT}">',
        f'    <text x="24" y="173">{esc(en)}</text>',
        f'    <text x="416" y="173" text-anchor="end" fill="{MUT}">{esc(stack)}</text>',
        "  </g>",
    ])
    return frame(440, 190, name, body)


def banner():
    body = "\n".join([
        f'  <rect x="1" y="1" width="898" height="4" fill="{ACC}"/>',
        f'  <svg x="406" y="44" width="88" height="88" viewBox="0 0 48 48">{palm(ACC, INK)}</svg>',
        f'  <g font-family="{FONT}" text-anchor="middle">',
        f'    <text x="450" y="190" font-size="46" font-weight="700" fill="{TX}">Nakhla \u00b7 \u0646\u062e\u0644\u0629</text>',
        f'    <text x="450" y="226" font-size="19" fill="{TX2}">\u0623\u062f\u0648\u0627\u062a \u0648\u064a\u0646\u062f\u0648\u0632 \u0639\u0631\u0628\u064a\u0629\u060c \u0645\u062c\u0627\u0646\u064a\u0629 \u0648\u0645\u0641\u062a\u0648\u062d\u0629 \u0627\u0644\u0645\u0635\u062f\u0631</text>',
        f'    <text x="450" y="256" font-size="15" fill="{FAINT}">Free, open-source Windows tools with a native Arabic interface \u00b7 by kateba</text>',
        "  </g>",
    ])
    return frame(900, 300, "Nakhla \u00b7 kateba", body)


def button():
    return "\n".join([
        '<svg xmlns="http://www.w3.org/2000/svg" width="260" height="48" viewBox="0 0 260 48" role="img" aria-label="mr-kateba.github.io">',
        "  <title>mr-kateba.github.io</title>",
        f'  <rect width="260" height="48" rx="2" fill="{ACC}"/>',
        f'  <svg x="216" y="12" width="24" height="24" viewBox="0 0 48 48">{palm(INK, ACC)}</svg>',
        f'  <text x="204" y="30" font-family="{FONT}" font-size="16" font-weight="700" fill="{INK}" text-anchor="end">\u0645\u0648\u0642\u0639 \u0623\u062f\u0648\u0627\u062a \u0646\u062e\u0644\u0629</text>',
        "</svg>",
    ]) + "\n"


def launcher_button():
    return "\n".join([
        '<svg xmlns="http://www.w3.org/2000/svg" width="260" height="48" viewBox="0 0 260 48" role="img" aria-label="Nakhla launcher">',
        "  <title>Nakhla launcher</title>",
        f'  <rect x="0.5" y="0.5" width="259" height="47" rx="2" fill="{PANEL}" stroke="{LINE2}"/>',
        f'  <g fill="none" stroke="{TX}" stroke-width="2"><path d="M228 14v13M222 22l6 6 6-6M220 33h16"/></g>',
        f'  <text x="208" y="30" font-family="{FONT}" font-size="16" font-weight="700" fill="{TX}" text-anchor="end">\u0644\u0627\u0646\u0634\u0631 \u0646\u062e\u0644\u0629</text>',
        "</svg>",
    ]) + "\n"


# Languages and frameworks the five tools are built with.
TECH = [[("PowerShell", "#5391FE"), ("TypeScript", "#3178C6"), ("JavaScript", "#F7DF1E"), ("Kotlin", "#7F52FF")],
        [("React", "#149ECA"), ("Electron", "#47848F"), ("WPF", "#512BD4"), ("Windows", "#0078D6")]]


def tech():
    parts = []
    for r, row in enumerate(TECH):
        ws = [50 + 10.4 * len(n) for n, _ in row]
        x = (900 - sum(ws) - 12 * (len(ws) - 1)) / 2
        for (n, c), w in zip(row, ws):
            parts.append(f'    <g transform="translate({x:.1f},{28 + r * 52})">\n'
                         f'      <rect width="{w:.1f}" height="40" rx="2" fill="{c}" fill-opacity="0.13" stroke="{c}" stroke-opacity="0.55"/>\n'
                         f'      <rect x="15" y="15" width="10" height="10" fill="{c}"/>\n'
                         f'      <text x="34" y="25.5" font-size="16" font-weight="600" fill="{TX}">{esc(n)}</text>\n    </g>')
            x += w + 12
    names = ", ".join(n for row in TECH for n, _ in row)
    return frame(900, 148, names, f'  <g font-family="{FONT}">\n' + "\n".join(parts) + "\n  </g>")


def highlights():
    cells = [("AR", "\u0648\u0627\u062c\u0647\u0629 \u0639\u0631\u0628\u064a\u0629", "Arabic UI"), ("0", "\u062a\u062a\u0628\u0639", "tracking"),
             ("100%", "\u0645\u062c\u0627\u0646\u064a\u0629", "free"), (str(len(TOOLS)), "\u0623\u062f\u0648\u0627\u062a", "tools")]
    parts = []
    for i, (big, ar, en) in enumerate(cells):
        x = 112.5 + i * 225
        col = ACC if i == len(cells) - 1 else TX
        parts.append(f'    <text x="{x}" y="50" font-size="30" font-weight="700" fill="{col}" text-anchor="middle">{big}</text>')
        parts.append(f'    <text x="{x}" y="76" font-size="14" fill="{TX2}" text-anchor="middle">{ar}</text>')
        parts.append(f'    <text x="{x}" y="95" font-size="11.5" fill="{FAINT}" text-anchor="middle">{en}</text>')
        if i:
            parts.append(f'    <line x1="{i * 225}" y1="1" x2="{i * 225}" y2="109" stroke="{LINE}"/>')
    body = f'  <g font-family="{FONT}">\n' + "\n".join(parts) + "\n  </g>"
    return frame(900, 110, f"{len(TOOLS)} tools, free, no tracking, Arabic UI", body)


if __name__ == "__main__":
    os.makedirs(os.path.join(A, "cards"), exist_ok=True)
    for t in TOOLS:
        write(os.path.join("cards", t[0] + ".svg"), card(t))
    write("banner.svg", banner())
    write("btn-site.svg", button())
    write("btn-launcher.svg", launcher_button())
    write("highlights.svg", highlights())
    write("tech.svg", tech())
    print("ok", len(TOOLS), "cards")
