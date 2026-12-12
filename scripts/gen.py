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


# Line icons on a 24-unit grid, drawn with stroke only.
ICONS = {
    # an isometric cube: the studio
    "cube": '<path d="M12 2.5 20.5 7v10L12 21.5 3.5 17V7z"/><path d="M3.5 7 12 11.5 20.5 7M12 11.5v10"/>',
    # an envelope
    "mail": '<rect x="2.5" y="5" width="19" height="14" rx="2.5"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/>',
    # a graduation cap
    "cap": '<path d="M12 4 1.8 9 12 14l10.2-5z"/><path d="M6 11.2V16c0 1.6 2.7 3 6 3s6-1.4 6-3v-4.8"/><path d="M22.2 9v5.5"/>',
    # a globe with a search lens
    "globe": '<circle cx="10.5" cy="10.5" r="7.5"/><path d="M3 10.5h15M10.5 3c-2.4 2.1-3.4 4.6-3.4 7.5s1 5.4 3.4 7.5M10.5 3c2.4 2.1 3.4 4.6 3.4 7.5s-1 5.4-3.4 7.5"/><path d="m16 16 5.5 5.5"/>',
    # two servers and a deploy arrow
    "deploy": '<rect x="2.5" y="12" width="19" height="4.5" rx="1.5"/><rect x="2.5" y="17.5" width="19" height="4" rx="1.5"/><path d="M12 2.5v7M8.5 6 12 2.5 15.5 6"/><path d="M6 14.25h.01M6 19.5h.01"/>',
}

CARDS = {
    "kuarco": ("cube", "Kuarco Labs", "Product &amp; AI studio", "#e11d74",
               ["We design, build and operate software platforms", "for companies across Panama."], "Panama City"),
    "rustmail": ("mail", "RustMail", "Mail &amp; office suite", "#e8590c",
                 ["Mail, calendar, meetings, files and docs,", "self-hosted on your own domain."], "Rust · Open source"),
    "codelindo": ("cap", "CodeLindo", "Learning platform", "#7c3aed",
                  ["Teaches anyone to ship real products", "with AI, whatever their background."], "TypeScript"),
    "georush": ("globe", "GeoRush", "GEO &amp; SEO intelligence", "#0284c7",
                ["Audits how search engines and AI", "models find and describe a brand."], "React · NestJS"),
    "forja": ("deploy", "Forja", "Deployment platform", "#d97706",
              ["Deploy apps, databases and AI agents", "on infrastructure you own."], "Go"),
}


LINKED = {"kuarco", "rustmail", "codelindo"}


def card(key, t, wide=False):
    icon, title, kicker, accent, lines, tag = CARDS[key]
    W, H = (1000, 168) if wide else (490, 196)
    b = [f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="12" fill="{t["bg"]}" stroke="{t["line"]}"/>']
    # icon tile
    b.append(f'<rect x="28" y="28" width="48" height="48" rx="11" fill="{accent}" opacity="0.12"/>')
    b.append(f'<g transform="translate(38 38) scale(1.1667)" fill="none" stroke="{accent}" stroke-width="1.6" '
             f'stroke-linecap="round" stroke-linejoin="round">{ICONS[icon]}</g>')
    b.append(f'<text x="94" y="50" font-family="{FONT}" font-size="22" font-weight="600" letter-spacing="-0.4" fill="{t["fg"]}">{title}</text>')
    b.append(f'<text x="94" y="72" font-family="{FONT}" font-size="14" fill="{accent}">{kicker}</text>')
    ty = 114 if not wide else 112
    if wide:
        b.append(f'<text x="28" y="{ty}" font-family="{FONT}" font-size="16" fill="{t["muted"]}">{" ".join(lines)}</text>')
    else:
        for i, line in enumerate(lines):
            b.append(f'<text x="28" y="{ty + i * 24}" font-family="{FONT}" font-size="16" fill="{t["muted"]}">{line}</text>')
    b.append(f'<text x="28" y="{H - 24}" font-family="{MONO}" font-size="12" letter-spacing="0.4" fill="{t["muted"]}">{tag.upper()}</text>')
    if key in LINKED:
        b.append(f'<path d="M{W - 44} {H - 34}l6 6-6 6" fill="none" stroke="{t["muted"]}" stroke-width="1.6" '
                 f'stroke-linecap="round" stroke-linejoin="round"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
            f'role="img" aria-label="{title}">{"".join(b)}</svg>\n')


if __name__ == "__main__":
    for name, theme in THEMES.items():
        files = {f"banner-{name}.svg": banner(theme)}
        for key in CARDS:
            files[f"card-{key}-{name}.svg"] = card(key, theme, wide=key == "kuarco")
        for fname, content in files.items():
            with open(os.path.join(OUT, fname), "w") as f:
                f.write(content)
            print("wrote", fname)
