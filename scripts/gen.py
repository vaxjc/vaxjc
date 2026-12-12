"""Generate the pixel-art SVGs for the profile README.  Run: python3 scripts/gen.py"""

import os
import random

from pixel import centered, sprite, svg, text, text_width

OUT = os.path.join(os.path.dirname(__file__), "..", "assets")
os.makedirs(OUT, exist_ok=True)

BG0, BG1, BG2, BG3 = "#0b0a1a", "#13102f", "#1d1750", "#2c1f6a"
PINK, YEL, TEAL, PURP = "#ff4f8b", "#ffd34e", "#3ff0c8", "#8a6cff"
WHITE, GRAY, DIM = "#f4f1ff", "#6b6894", "#2a2650"
ORANGE, BLUE, GREEN = "#ff8a3d", "#4ea8ff", "#7ee35a"


def write(name, content):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(content)
    print("wrote", name)


# ---------------------------------------------------------------- header
def header():
    W, H, U = 1000, 320, 4
    rnd = random.Random(7)
    b = []
    # sky bands with a dithered edge between each
    bands = [(0, BG0), (88, BG1), (152, BG2), (212, BG3)]
    b.append(
        "<defs>"
        + "".join(
            f'<pattern id="d{i}" width="8" height="8" patternUnits="userSpaceOnUse">'
            f'<rect width="8" height="8" fill="{bands[i][1]}"/>'
            f'<rect width="4" height="4" fill="{bands[i + 1][1]}"/><rect x="4" y="4" width="4" height="4" fill="{bands[i + 1][1]}"/></pattern>'
            for i in range(len(bands) - 1)
        )
        + "</defs>"
    )
    for i, (y, c) in enumerate(bands):
        end = bands[i + 1][0] if i + 1 < len(bands) else H
        b.append(f'<rect x="0" y="{y}" width="{W}" height="{end - y}" fill="{c}"/>')
        if i + 1 < len(bands):
            b.append(f'<rect x="0" y="{end - 8}" width="{W}" height="8" fill="url(#d{i})"/>')

    # stars
    for _ in range(30):
        x, y = rnd.randrange(0, W, U), rnd.randrange(0, 200, U)
        if 220 < x < 780 and 30 < y < 180:
            continue
        col = rnd.choice([WHITE, WHITE, YEL, TEAL])
        dur = rnd.choice([2, 3, 4, 5])
        beg = rnd.random() * 3
        anim = f'<animate attributeName="opacity" values="1;0.15;1" dur="{dur}s" begin="{beg:.1f}s" repeatCount="indefinite"/>'
        if rnd.random() < 0.15:
            b.append(
                f'<g fill="{col}"><rect x="{x}" y="{y - U}" width="{U}" height="{3 * U}"/>'
                f'<rect x="{x - U}" y="{y}" width="{3 * U}" height="{U}"/>{anim}</g>'
            )
        else:
            b.append(f'<rect x="{x}" y="{y}" width="{U}" height="{U}" fill="{col}">{anim}</rect>')

    # moon
    mx, my, r = 880, 52, 7
    for yy in range(-r, r + 1):
        for xx in range(-r, r + 1):
            if xx * xx + yy * yy <= r * r:
                crater = (xx, yy) in {(-2, -2), (-3, -2), (2, 2), (3, 1), (1, -4)}
                b.append(
                    f'<rect x="{mx + xx * U}" y="{my + yy * U}" width="{U}" height="{U}" fill="{"#d9d2a6" if crater else "#fff4c2"}"/>'
                )

    # skyline (kept low in the middle so the title stays clear)
    base = 268
    x = -8
    while x < W:
        w = rnd.choice([28, 36, 44, 52, 60])
        mid = 200 < x + w / 2 < 800
        h = rnd.randrange(40, 80 if mid else 120, U)
        col = rnd.choice(["#17133d", "#1c1748", "#221b55"])
        top = base - h
        b.append(f'<rect x="{x}" y="{top}" width="{w}" height="{h}" fill="{col}"/>')
        if rnd.random() < 0.3:  # antenna
            b.append(f'<rect x="{x + w // 2 - 2}" y="{top - 16}" width="4" height="16" fill="{col}"/>')
            b.append(
                f'<rect x="{x + w // 2 - 2}" y="{top - 20}" width="4" height="4" fill="{PINK}">'
                f'<animate attributeName="opacity" values="1;0;1" dur="1.6s" repeatCount="indefinite"/></rect>'
            )
        for wy in range(top + 8, base - 8, 12):
            for wx in range(x + 8, x + w - 8, 8):
                if rnd.random() < 0.35:
                    c = rnd.choice([YEL, YEL, "#ffe9a3", TEAL])
                    if rnd.random() < 0.03:
                        b.append(
                            f'<rect x="{wx}" y="{wy}" width="4" height="4" fill="{c}">'
                            f'<animate attributeName="opacity" values="1;1;0;1" dur="{rnd.choice([3, 5, 7])}s" repeatCount="indefinite"/></rect>'
                        )
                    else:
                        b.append(f'<rect x="{wx}" y="{wy}" width="4" height="4" fill="{c}" opacity="0.85"/>')
        x += w + rnd.choice([0, 4, 8])

    # bay with moving reflections
    b.append(f'<rect x="0" y="{base}" width="{W}" height="{H - base}" fill="#0c0b26"/>')
    b.append(f'<rect x="0" y="{base}" width="{W}" height="4" fill="#2a2370"/>')
    for i in range(14):
        wy = rnd.randrange(base + 12, H - 6, U)
        wx = rnd.randrange(0, W, U)
        ww = rnd.choice([16, 24, 32, 48])
        c = rnd.choice(["#2a2370", "#3b2a7a", "#5a4a20"])
        b.append(
            f'<rect x="{wx}" y="{wy}" width="{ww}" height="4" fill="{c}">'
            f'<animate attributeName="x" values="{wx};{wx + 24};{wx}" dur="{rnd.choice([4, 5, 6])}s" repeatCount="indefinite"/></rect>'
        )

    # pier + Juan
    b.append(f'<rect x="40" y="{base - 4}" width="120" height="8" fill="#5b3a29"/>')
    for px_ in (48, 92, 140):
        b.append(f'<rect x="{px_}" y="{base + 4}" width="8" height="28" fill="#3d271c"/>')
    juan = [
        "...HHHHH......",
        "..HHHHHHH.....",
        "..HSSSSSH.....",
        "..SESSSES.....",
        "..SSSSSSS.....",
        "...SSMSS......",
        "..TTTTTTT.....",
        ".TTTTTTTTT....",
        ".STTTTTTTS.LLL",
        "..TTTTTTT.LGGL",
        "..PPPPPPP.LGGL",
        "..PP...PP.LLLL",
        "..PP...PP.....",
        "..KK...KK.....",
    ]
    pal = {"H": "#2a1a12", "S": "#e0a070", "E": BG0, "M": "#b06a40", "T": TEAL, "P": PURP,
           "K": "#111018", "L": "#9aa0c0", "G": YEL}
    jx, jy = 68, base - 4 - len(juan) * U
    b.append(sprite(juan, pal, jx, jy, U))
    # speech bubble
    bx, by = 104, jy - 44
    b.append(f'<g><rect x="{bx}" y="{by}" width="76" height="28" fill="{WHITE}"/>'
             f'<rect x="{bx + 4}" y="{by + 28}" width="8" height="4" fill="{WHITE}"/>'
             f'<rect x="{bx}" y="{by + 32}" width="4" height="4" fill="{WHITE}"/>'
             + text("HOLA!", bx + 9, by + 7, 2, BG0)
             + '<animate attributeName="opacity" values="1;1;1;0;0" dur="5s" repeatCount="indefinite"/></g>')

    # title
    b.append(centered("JUAN VARELA", W / 2, 46, 8, WHITE, PINK))
    sub = "FOUNDER @ KUARCO LABS / BUILDER / PANAMA"
    b.append(centered(sub, W / 2, 124, 3, TEAL))
    cx = W / 2 + text_width(sub, 3) / 2 + 9
    b.append(f'<rect x="{cx:.0f}" y="124" width="12" height="21" fill="{TEAL}">'
             f'<animate attributeName="opacity" values="1;1;0;0" dur="1s" repeatCount="indefinite"/></rect>')
    return svg(W, H, "".join(b), "Juan Varela, pixel art header")


# ---------------------------------------------------------------- icons
ICONS = {
    "cap": ["...AA...", ".AAAAAA.", "AAAAAAAA", ".AAAAAA.", "..BBBB.A", "..BBBB.A", "...BB..A", "........"],
    "globe": ["..AAAA..", ".ABAABA.", "ABBAABBA", "AAAAAAAA", "ABBAABBA", ".ABAABA.", "..AAAA..", "........"],
    "mail": ["AAAAAAAA", "AABBBBAA", "ABABBABA", "ABBAABBA", "ABBBBBBA", "ABBBBBBA", "AAAAAAAA", "........"],
    "anvil": ["AAAAAAA.", ".AAAAAAA", "..AAAA..", "...AA...", "..AAAA..", ".AAAAAA.", "........", "........"],
}


def card(x, y, w, h, border, fill=BG1):
    p = 4
    return (
        f'<rect x="{x + p}" y="{y}" width="{w - 2 * p}" height="{h}" fill="{border}"/>'
        f'<rect x="{x}" y="{y + p}" width="{w}" height="{h - 2 * p}" fill="{border}"/>'
        f'<rect x="{x + p}" y="{y + p}" width="{w - 2 * p}" height="{h - 2 * p}" fill="{fill}"/>'
        f'<rect x="{x + w - p}" y="{y + 2 * p}" width="{p}" height="{h - 3 * p}" fill="{BG0}" opacity="0.35"/>'
    )


# ---------------------------------------------------------------- ecosystem
PRODUCTS = [
    ("CODELINDO", "ELEARNING PARA", "LANZAR CON IA", "cap", YEL),
    ("GEORUSH", "GEO + SEO", "AUDITORIA SAAS", "globe", TEAL),
    ("RUSTMAIL", "SUITE OFFICE", "SELF-HOSTED", "mail", ORANGE),
    ("FORJA", "DEPLOY APPS Y", "AGENTES IA", "anvil", "#c0c6e0"),
]


def ecosystem():
    W, H = 1000, 400
    b = [f'<rect width="{W}" height="{H}" fill="{BG0}"/>']

    # the studio, on its own
    b.append(text("EL ESTUDIO", 20, 20, 3, GRAY))
    b.append(card(20, 46, 960, 96, PINK, BG2))
    b.append(f'<rect x="44" y="68" width="52" height="52" fill="{PINK}"/>')
    b.append(text("K", 55, 76, 6, BG0))
    b.append(text("KUARCO LABS", 120, 72, 4, WHITE))
    b.append(text("ESTUDIO DE PRODUCTO E IA EN PANAMA", 120, 110, 2, YEL))

    # the products
    b.append(text("MIS PRODUCTOS", 20, 180, 3, GRAY))
    cw, ch, gap = 228, 172, 16
    for i, (name, l1, l2, icon, col) in enumerate(PRODUCTS):
        x, y = 20 + i * (cw + gap), 206
        b.append(card(x, y, cw, ch, col))
        b.append(sprite(ICONS[icon], {"A": col, "B": BG1}, x + 20, y + 22, 5))
        b.append(text(name, x + 20, y + 84, 3, col))
        b.append(text(l1, x + 20, y + 120, 2, WHITE))
        b.append(text(l2, x + 20, y + 138, 2, WHITE))
    return svg(W, H, "".join(b), "Kuarco Labs y los productos de Juan Varela")


if __name__ == "__main__":
    write("header.svg", header())
    write("ecosystem.svg", ecosystem())
