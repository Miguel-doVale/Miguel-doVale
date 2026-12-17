"""Faixa de links do topo do README: botões em SVG no mesmo estilo dos tiles do "Sobre".

Cada botão é um SVG separado para poder ter o próprio link no README.
Gera assets/links/*.svg (o seletor de idioma tem versão PT e EN).
Rodar da raiz do repositório:  python3 tools/links_bar.py
"""
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from fontTools.ttLib import TTFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from org_cards_anim import FONTS, FONT_FILES, fonts_css  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "links"

H = 46
BG, BORDER, TEXT, ORANGE = "#141210", "#2c241d", "#f3e9e0", "#f2701c"

ICONS = {
    "linkedin": '<path fill="{c}" d="M20.45 20.45h-3.56v-5.57c0-1.33-.03-3.04-1.85-3.04-1.86 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13zM7.12 20.45H3.56V9h3.56v11.45zM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0z"/>',
    "mail": '<g fill="none" stroke="{c}" stroke-width="2.2" stroke-linejoin="round"><rect x="2" y="4.5" width="20" height="15" rx="2.5"/><path d="M3 6l9 7 9-7"/></g>',
    "game": '<g fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M6.5 7h11a4.5 4.5 0 0 1 4.3 5.8l-1.3 4.4a2.6 2.6 0 0 1-4.4 1L14.6 16H9.4l-1.5 2.2a2.6 2.6 0 0 1-4.4-1l-1.3-4.4A4.5 4.5 0 0 1 6.5 7z"/><path d="M7.5 10v4M5.5 12h4"/></g><circle cx="15.5" cy="11" r="1.3" fill="{c}"/><circle cx="18" cy="13.2" r="1.3" fill="{c}"/>',
    "pin": '<path fill="{c}" d="M12 1.5a7.5 7.5 0 0 0-7.5 7.5c0 5.6 7.5 13.5 7.5 13.5s7.5-7.9 7.5-13.5A7.5 7.5 0 0 0 12 1.5zm0 10.2A2.7 2.7 0 1 1 12 6.3a2.7 2.7 0 0 1 0 5.4z"/>',
}

_font = TTFont(FONTS / FONT_FILES["GeistB"])
_cmap, _hmtx, _upm = _font.getBestCmap(), _font["hmtx"], _font["head"].unitsPerEm


def width(text, size):
    return sum(_hmtx[_cmap.get(ord(ch), _cmap[ord("?")])][0] for ch in text) * size / _upm


def svg(w, body, label):
    css = fonts_css(body)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{H}" viewBox="0 0 {w} {H}" role="img" aria-label="{escape(label)}">'
        f"<style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>{body}</svg>\n"
    )


def button(icon, label):
    fs = 15
    w = round(16 + 20 + 10 + width(label, fs) + 18)
    body = (
        f'<rect x=".75" y=".75" width="{w - 1.5}" height="{H - 1.5}" rx="12" fill="{BG}" stroke="{BORDER}" stroke-width="1.5"/>'
        f'<rect x="12" y="{H - 2.5}" width="{w - 24}" height="1.5" rx=".75" fill="{ORANGE}" fill-opacity=".55"/>'
        f'<g transform="translate(16 {(H - 20) / 2}) scale({20 / 24})">{ICONS[icon].format(c=ORANGE)}</g>'
        f'<text x="46" y="{H / 2 + 5.3}" font-family="GeistB" font-size="{fs}" fill="{TEXT}">{escape(label)}</text>'
    )
    return svg(w, body, label)


def lang_toggle(active):
    """Seletor PT | EN: o idioma atual fica preenchido de laranja."""
    seg, pad = 52, 4
    w = seg * 2 + pad * 2
    parts = [f'<rect x=".75" y=".75" width="{w - 1.5}" height="{H - 1.5}" rx="12" fill="{BG}" stroke="{BORDER}" stroke-width="1.5"/>']
    for i, code in enumerate(("PT", "EN")):
        x = pad + i * seg
        on = code == active
        if on:
            parts.append(f'<rect x="{x}" y="{pad}" width="{seg}" height="{H - pad * 2}" rx="9" fill="{ORANGE}"/>')
        parts.append(
            f'<text x="{x + seg / 2}" y="{H / 2 + 5.3}" text-anchor="middle" font-family="GeistB" font-size="15" '
            f'fill="{"#160c04" if on else "#9c8d81"}" letter-spacing=".5">{code}</text>'
        )
    label = "Português (atual) · English" if active == "PT" else "Português · English (current)"
    return svg(w, "".join(parts), label)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    files = {
        "linkedin.svg": button("linkedin", "LinkedIn"),
        "email.svg": button("mail", "E-mail"),
        "itch.svg": button("game", "itch.io"),
        "local.svg": button("pin", "São Luís, MA"),
        "local-en.svg": button("pin", "São Luís, Brazil"),
        "lang-pt.svg": lang_toggle("PT"),
        "lang-en.svg": lang_toggle("EN"),
    }
    for name, content in files.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print("ok:", ", ".join(files))
