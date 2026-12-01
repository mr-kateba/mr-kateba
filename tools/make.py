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
    ("crosshair", "Nakhla Crosshair", "blazma-Crosshair", "ألعاب", "علامة تصويب خفيفة فوق أي لعبة، بأشكال", "جاهزة ومعاينة حية، وما تلمس ذاكرة اللعبة", "Crosshair overlay", "C++ · C#"),
    ("nt", "Nakhla NT", "blazma-nt", "مراقبة الشبكة", "الأجهزة المتصلة بشبكتك ومع مين تتكلم،", "والترافيك اللي يمشي بدون تشفير", "Network monitoring", "TypeScript · React"),
    ("sandbox", "Nakhla Sandbox", "Blazma-Sandbox", "تحليل الملفات المشبوهة", "يشغّل الملف المشبوه في بيئة معزولة، يراقب", "وش يسوي، ويطلع لك تقرير واضح بالعربي", "Malware analysis sandbox", "C# · .NET"),
    ("animation", "Nakhla Animation", "blazma-Animation", "أنيميشن ثلاثي الأبعاد", "حرّك شخصيات ثلاثية الأبعاد أو اكتب الحركة", "بالعربي والذكاء الاصطناعي على جهازك يسويها", "3D character animation", "C# · Godot"),
]
PALM_PATH = "M24 40V20M24 20L11 15M24 20L37 15M24 20L15 9M24 20L33 9M24 20L10 25M24 20L38 25"


def palm(bg, fg):
    return (f'<rect width="48" height="48" fill="{bg}"/><g fill="none" stroke="{fg}" stroke-width="3.4" stroke-linecap="square">'
            f'<path d="{PALM_PATH}"/></g><rect x="20" y="40" width="8" height="2.5" fill="{fg}"/>')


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
    write("highlights.svg", highlights())
    print("ok", len(TOOLS), "cards")
