"""Seção "Sobre" do README: card animado com o sol + esfera de Bloch, e blocos de "agora".

Gera assets/about.svg, assets/agora.svg e as versões em assets/en/.
Rodar da raiz do repositório:  python3 tools/about_cards.py
"""
import math
import textwrap
import sys
from pathlib import Path
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).resolve().parent))
from org_cards_anim import fonts_css  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

TEXT = {
    "pt": {
        "title": "Sobre mim",
        "p": [
            "Desenvolvedor full stack, com atuação em front-end e back-end. Estudante de Engenharia de Software na UNDB e técnico em Desenvolvimento de Sistemas pelo SENAI.",
            "Atualmente direciono meus estudos para redes de computadores e cibersegurança, com interesse também em infraestrutura. Fora do dia a dia de desenvolvimento, acompanho de perto computação quântica, área que une programação e física.",
        ],
        "qcap": "qubit em superposição",
        "tiles": [
            ("code", "Full stack", "Front-end e back-end"),
            ("shield", "Redes e cyber", "Trilha Cisco e Santander"),
            ("build", "Software House", "Gestão e dev full stack"),
            ("pin", "São Luís, MA", "Aberto a estágio"),
        ],
    },
    "en": {
        "title": "About me",
        "p": [
            "Full stack developer working across front end and back end. Software Engineering student at UNDB and Systems Development technician from SENAI.",
            "Currently focusing my studies on computer networks and cybersecurity, with an interest in infrastructure as well. Outside day-to-day development, I closely follow quantum computing, where programming meets physics.",
        ],
        "qcap": "qubit in superposition",
        "tiles": [
            ("code", "Full stack", "Front end and back end"),
            ("shield", "Networks & cyber", "Cisco and Santander track"),
            ("build", "Software House", "Management and full stack"),
            ("pin", "São Luís, Brazil", "Open to internships"),
        ],
    },
}


def wrap_svg(w, h, body, label):
    css = fonts_css(body)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">'
        f"<style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>"
        f'<defs><clipPath id="fr"><rect width="{w}" height="{h}" rx="16"/></clipPath></defs><g clip-path="url(#fr)">{body}</g></svg>\n'
    )


def bloch(cx, cy, r, cap):
    """Esfera de Bloch: o vetor de estado precessiona em volta do eixo z."""
    tilt = math.radians(52)          # ângulo do vetor com o eixo z
    sq = 0.32                        # achatamento da projeção
    frames = 36
    xs, ys = [], []
    for i in range(frames + 1):
        phi = 2 * math.pi * i / frames
        x = r * math.sin(tilt) * math.cos(phi)
        y = -r * math.cos(tilt) + r * math.sin(tilt) * math.sin(phi) * sq
        xs.append(f"{cx + x:.1f}")
        ys.append(f"{cy + y:.1f}")
    vx, vy = ";".join(xs), ";".join(ys)
    ket = lambda x, y, n: (  # |n⟩ desenhado: barra + número + colchete angular
        f'<g stroke="#f5c9a8" stroke-width="1.6" fill="none"><line x1="{x}" y1="{y - 13}" x2="{x}" y2="{y + 3}"/>'
        f'<polyline points="{x + 17},{y - 13} {x + 22},{y - 5} {x + 17},{y + 3}"/></g>'
        f'<text x="{x + 4}" y="{y + 1}" font-family="Geist" font-size="15" fill="#f5c9a8">{n}</text>'
    )
    return (
        f'<circle cx="{cx}" cy="{cy}" r="{r + 26}" fill="url(#qglow)"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#qball)" stroke="#f2701c" stroke-opacity=".7" stroke-width="1.4"/>'
        f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r * sq:.1f}" fill="none" stroke="#f2701c" stroke-opacity=".45" stroke-width="1.2"/>'
        f'<ellipse cx="{cx}" cy="{cy}" rx="{r * sq:.1f}" ry="{r}" fill="none" stroke="#f2701c" stroke-opacity=".25" stroke-width="1" stroke-dasharray="3 4"/>'
        f'<line x1="{cx}" y1="{cy - r - 10}" x2="{cx}" y2="{cy + r + 10}" stroke="#ffffff" stroke-opacity=".25" stroke-width="1"/>'
        f'<circle cx="{cx}" cy="{cy}" r="3" fill="#ffd8bf"/>'
        f'<line x1="{cx}" y1="{cy}" x2="{xs[0]}" y2="{ys[0]}" stroke="#ffb36b" stroke-width="2.6" stroke-linecap="round">'
        f'<animate attributeName="x2" dur="6s" repeatCount="indefinite" values="{vx}"/>'
        f'<animate attributeName="y2" dur="6s" repeatCount="indefinite" values="{vy}"/></line>'
        f'<circle r="6" fill="#ffb36b" cx="{xs[0]}" cy="{ys[0]}" class="qd">'
        f'<animate attributeName="cx" dur="6s" repeatCount="indefinite" values="{vx}"/>'
        f'<animate attributeName="cy" dur="6s" repeatCount="indefinite" values="{vy}"/></circle>'
        + ket(cx + 8, cy - r - 14, "0")
        + ket(cx + 8, cy + r + 28, "1")
        + f'<text x="{cx}" y="{cy + r + 58}" text-anchor="middle" font-family="MonoR" font-size="13" fill="#b9a99c">{escape(cap)}</text>'
    )


def about(t):
    w, h = 1000, 330
    lines = []
    y = 116
    for para in t["p"]:
        for ln in textwrap.wrap(para, 70):
            lines.append(f'<text x="56" y="{y}" font-family="Geist" font-size="17.5" fill="#ece6e0">{escape(ln)}</text>')
            y += 27
        y += 14
    body = (
        "<style>.qd{filter:drop-shadow(0 0 6px #f2701c)}"
        ".ray{transform-origin:-40px 350px;animation:sp 50s linear infinite}@keyframes sp{to{transform:rotate(360deg)}}"
        ".gl{animation:gl 6s ease-in-out infinite}@keyframes gl{50%{opacity:.55}}"
        ".bar{animation:bar 6s ease-in-out infinite}@keyframes bar{50%{width:110px}}</style>"
        '<defs><linearGradient id="abg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0f0f10"/><stop offset="1" stop-color="#1a1410"/></linearGradient>'
        '<radialGradient id="asun"><stop offset="0" stop-color="#f2701c" stop-opacity=".35"/><stop offset="1" stop-color="#f2701c" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="qglow"><stop offset="0" stop-color="#f2701c" stop-opacity=".22"/><stop offset="1" stop-color="#f2701c" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="qball" cx=".38" cy=".32"><stop offset="0" stop-color="#3a2416"/><stop offset="1" stop-color="#120d0a"/></radialGradient></defs>'
        f'<rect width="{w}" height="{h}" fill="url(#abg)"/>'
        f'<circle cx="-40" cy="{h + 20}" r="200" fill="url(#asun)" class="gl"/>'
        f'<g class="ray" stroke="#f2701c" stroke-opacity=".28" stroke-width="2" stroke-linecap="round">'
        + "".join(
            f'<line x1="{-40 + 105 * math.cos(math.radians(a)):.1f}" y1="{h + 20 + 105 * math.sin(math.radians(a)):.1f}" '
            f'x2="{-40 + 135 * math.cos(math.radians(a)):.1f}" y2="{h + 20 + 135 * math.sin(math.radians(a)):.1f}"/>'
            for a in range(0, 360, 15)
        )
        + "</g>"
        f'<text x="56" y="70" font-family="GeistB" font-size="30" fill="#ffffff">{escape(t["title"])}</text>'
        f'<rect x="56" y="82" width="64" height="3" rx="1.5" fill="#f2701c" class="bar"/>'
        + "".join(lines)
        + bloch(850, 150, 74, t["qcap"])
    )
    return wrap_svg(w, h, body, t["title"] + ". " + " ".join(t["p"]))


ICONS = {
    "code": '<path d="M9 7 3 13l6 6M17 7l6 6-6 6M15 4l-4 18" fill="none" stroke="#f2701c" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>',
    "shield": '<path d="M13 3 4 6.5v6c0 5.4 3.8 9.4 9 10.5 5.2-1.1 9-5.1 9-10.5v-6Z" fill="none" stroke="#f2701c" stroke-width="2.2" stroke-linejoin="round"/><path d="m9 13 3 3 5-6" fill="none" stroke="#f2701c" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>',
    "build": '<path d="M22 8.5 13 3 4 8.5v11L13 25l9-5.5" fill="none" stroke="#f2701c" stroke-width="2.4" stroke-linejoin="round"/>',
    "pin": '<path d="M13 24s7-6.7 7-12.3A7 7 0 0 0 6 11.7C6 17.3 13 24 13 24Z" fill="none" stroke="#f2701c" stroke-width="2.2" stroke-linejoin="round"/><circle cx="13" cy="11.5" r="2.6" fill="#f2701c"/>',
}


def agora(t):
    w, h = 1000, 130
    tw, gap = 235, 20
    tiles = []
    for i, (ic, title, sub) in enumerate(t["tiles"]):
        x = i * (tw + gap)
        tiles.append(
            f'<g transform="translate({x} 0)">'
            f'<rect x="1" y="1" width="{tw - 2}" height="{h - 2}" rx="14" fill="#141210" stroke="#2c241d" stroke-width="1.5"/>'
            f'<rect x="1" y="1" width="{tw - 2}" height="{h - 2}" rx="14" fill="none" stroke="url(#sweep)" stroke-width="2" class="sw" style="animation-delay:{i * 0.6:.1f}s"/>'
            f'<g transform="translate(22 22)">{ICONS[ic]}</g>'
            f'<text x="22" y="82" font-family="GeistB" font-size="19" fill="#ffffff">{escape(title)}</text>'
            f'<text x="22" y="106" font-family="Geist" font-size="14" fill="#b9a99c">{escape(sub)}</text>'
            "</g>"
        )
    body = (
        "<style>.sw{opacity:0;animation:sw 4.8s ease-in-out infinite}@keyframes sw{0%,100%{opacity:0}15%,35%{opacity:1}55%{opacity:0}}</style>"
        '<defs><linearGradient id="sweep" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f2701c"/><stop offset=".5" stop-color="#ffb36b"/><stop offset="1" stop-color="#f2701c" stop-opacity=".2"/></linearGradient></defs>'
        + "".join(tiles)
    )
    label = " · ".join(f"{a}: {b}" for _, a, b in t["tiles"])
    return wrap_svg(w, h, body, label)


if __name__ == "__main__":
    (ASSETS / "en").mkdir(exist_ok=True)
    for lang, folder in (("pt", ASSETS), ("en", ASSETS / "en")):
        (folder / "about.svg").write_text(about(TEXT[lang]), encoding="utf-8")
        (folder / "agora.svg").write_text(agora(TEXT[lang]), encoding="utf-8")
        print(lang, "ok")
