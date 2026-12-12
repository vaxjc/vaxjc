"""Generate the profile banner in light and dark variants.  Run: python3 scripts/gen.py"""

import math
import os

OUT = os.path.join(os.path.dirname(__file__), "..", "assets")
os.makedirs(OUT, exist_ok=True)

FONT = "-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Segoe UI', Inter, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, 'SF Mono', SFMono-Regular, Menlo, Consolas, monospace"

THEMES = {
    "light": {"bg": "#ffffff", "fg": "#0a0a0a", "muted": "#6e6e73", "line": "#e5e5ea", "dot": "#0a0a0a"},
    "dark": {"bg": "#0d1117", "fg": "#f5f5f7", "muted": "#8b949e", "line": "#21262d", "dot": "#f5f5f7"},
}


def banner(t):
    W, H = 1000, 240
    b = [f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/>']

    # a field of dots on the right that fades toward the text
    for gy in range(24, H - 16, 16):
        for gx in range(560, W - 16, 16):
            fade = (gx - 560) / (W - 576)
            wave = 0.5 + 0.5 * math.sin(gx / 70 + gy / 45)
            o = round(0.02 + 0.22 * fade * wave, 3)
            if o > 0.03:
                b.append(f'<circle cx="{gx}" cy="{gy}" r="1.6" fill="{t["dot"]}" opacity="{o}"/>')

    b.append(f'<text x="48" y="104" font-family="{FONT}" font-size="54" font-weight="600" '
             f'letter-spacing="-1.6" fill="{t["fg"]}">Juan Varela</text>')
    b.append(f'<text x="50" y="142" font-family="{FONT}" font-size="21" fill="{t["muted"]}">'
             f'Founder, Kuarco Labs · Software engineer</text>')
    b.append(f'<line x1="50" y1="172" x2="98" y2="172" stroke="{t["fg"]}" stroke-width="2"/>')
    b.append(f'<text x="50" y="200" font-family="{MONO}" font-size="13" letter-spacing="0.6" fill="{t["muted"]}">'
             f'PANAMA CITY  ·  PRODUCT  ·  INFRASTRUCTURE  ·  AI</text>')
    b.append(f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="12" fill="none" stroke="{t["line"]}"/>')

    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
            f'role="img" aria-label="Juan Varela, Founder of Kuarco Labs">'
            f'<clipPath id="c"><rect width="{W}" height="{H}" rx="12"/></clipPath>'
            f'<g clip-path="url(#c)">{"".join(b)}</g></svg>\n')


if __name__ == "__main__":
    for name, theme in THEMES.items():
        path = os.path.join(OUT, f"banner-{name}.svg")
        with open(path, "w") as f:
            f.write(banner(theme))
        print("wrote", os.path.basename(path))
