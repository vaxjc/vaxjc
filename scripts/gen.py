"""Generate the profile banner in light and dark variants.  Run: python3 scripts/gen.py"""

import math
import os
import re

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

    b.append(f'<text x="48" y="104" font-family="{FONT}" font-size="44" font-weight="600" '
             f'letter-spacing="-1.3" fill="{t["fg"]}">Software that companies own.</text>')
    b.append(f'<text x="50" y="142" font-family="{FONT}" font-size="21" fill="{t["muted"]}">'
             f'Founder · Software architect · Technology strategist</text>')
    b.append(f'<line x1="50" y1="172" x2="98" y2="172" stroke="{t["fg"]}" stroke-width="2"/>')
    b.append(f'<text x="50" y="200" font-family="{MONO}" font-size="13" letter-spacing="0.6" fill="{t["muted"]}">'
             f'KUARCO LABS  ·  LATIN AMERICA</text>')
    b.append(f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="12" fill="none" stroke="{t["line"]}"/>')

    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
            f'role="img" aria-label="Software that companies own. Founder, software architect and technology strategist.">'
            f'<clipPath id="c"><rect width="{W}" height="{H}" rx="12"/></clipPath>'
            f'<g clip-path="url(#c)">{"".join(b)}</g></svg>\n')


LOGO_DIR = os.path.join(os.path.dirname(__file__), "logos")


def logo(key, x, y, size):
    """Inline a brand logo from scripts/logos as a nested <svg> placed at x, y."""
    src = open(os.path.join(LOGO_DIR, f"{key}.svg")).read()
    src = re.sub(r"<\?xml.*?\?>|<!--.*?-->|<title>.*?</title>", "", src, flags=re.S).strip()
    src = re.sub(r'\s(width|height|x|y|id|role|aria-label)="[^"]*"', "", src.split(">", 1)[0], count=0) + ">" + src.split(">", 1)[1]
    return src.replace("<svg", f'<svg x="{x}" y="{y}" width="{size}" height="{size}"', 1)


CARDS = {
    "kuarco": ("cube", "Kuarco Labs", "Strategy, architecture &amp; product studio", "#00b56d",
               ["Technology consulting, software architecture and", "product development for companies across Latin America."], "HQ Panama City"),
    "rustmail": ("mail", "RustMail", "Mail &amp; office suite", "#e8572a",
                 ["Mail, calendar, meetings, files and docs,", "self-hosted on your own domain."], "Rust · Open source"),
    "codelindo": ("cap", "CodeLindo", "Learning platform", "#f0563a",
                  ["Teaches anyone to ship real products", "with AI, whatever their background."], "TypeScript"),
    "georush": ("globe", "GeoRush", "GEO &amp; SEO intelligence", "#3155f5",
                ["Audits how search engines and AI", "models find and describe a brand."], "React · NestJS"),
    "forja": ("deploy", "Forja", "Deployment platform", "#f2590d",
              ["Deploy apps, databases and AI agents", "on infrastructure you own."], "Go"),
    "medvision": ("pulse", "MedVision", "Clinic management platform", ("#54504c", "#c9c3bc"),
                  ["Patients, scheduling, records and billing", "for clinics, with a built-in AI assistant."], "React · Node.js · PostgreSQL"),
}


LINKED = {"kuarco", "rustmail", "codelindo", "medvision"}
WIDE = {"kuarco", "medvision"}


def card(key, t, wide=False):
    icon, title, kicker, accent, lines, tag = CARDS[key]
    if isinstance(accent, tuple):  # (light, dark) for brands whose color only works on one theme
        accent = accent[0] if t is THEMES["light"] else accent[1]
    W, H = (1000, 168) if wide else (490, 196)
    b = [f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="12" fill="{t["bg"]}" stroke="{t["line"]}"/>']
    # icon tile
    b.append(logo(key, 28, 28, 48))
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
            files[f"card-{key}-{name}.svg"] = card(key, theme, wide=key in WIDE)
        for fname, content in files.items():
            with open(os.path.join(OUT, fname), "w") as f:
                f.write(content)
            print("wrote", fname)
