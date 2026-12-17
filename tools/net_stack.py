"""Seções "Redes e cibersegurança" (topologia de rede) e "Stack" (camadas empilhadas) do README.

Gera assets/net.svg, assets/stack.svg e as versões em assets/en/.
Ícones das tecnologias: pacote simple-icons (CC0), baixado em /tmp/si/package
(npm pack simple-icons && tar xzf simple-icons-*.tgz).
Rodar da raiz do repositório:  python3 tools/net_stack.py
"""
import re
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from fontTools.ttLib import TTFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from org_cards_anim import FONTS, FONT_FILES, fonts_css  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
SI = Path("/tmp/si/package/icons")

ORANGE, MUTED, WHITE = "#f2701c", "#b9a99c", "#f3e9e0"
TILE, BORDER = "#141210", "#2c241d"

_fonts = {k: TTFont(FONTS / FONT_FILES[k]) for k in ("Geist", "GeistB")}


def width(text, size, fam="GeistB"):
    f = _fonts[fam]
    cmap, hmtx, upm = f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm
    return sum(hmtx[cmap.get(ord(c), cmap[ord("?")])][0] for c in text) * size / upm


def si_path(slug):
    return re.search(r' d="([^"]+)"', (SI / f"{slug}.svg").read_text()).group(1)


def wrap_svg(w, h, body, label):
    css = fonts_css(body)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">'
        f"<style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>"
        f'<defs><clipPath id="fr"><rect width="{w}" height="{h}" rx="16"/></clipPath>'
        '<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0f0f10"/><stop offset="1" stop-color="#1a1410"/></linearGradient>'
        '<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#ffffff" fill-opacity=".05"/></pattern>'
        f'</defs><g clip-path="url(#fr)">{body}</g></svg>\n'
    )


TEXT = {
    "pt": {
        "done": "concluído", "doing": "em andamento",
        "nodes": [
            ("router", ("Networking", "Basics"), "Cisco", True),
            ("term", ("Linux", "Unhatched"), "Cisco", True),
            ("shield", ("Introduction to", "Cybersecurity"), "Cisco", True),
        ],
        "layers": [
            ("L5", "Front-end", [("react", "React"), ("nextdotjs", "Next.js"), ("tailwindcss", "Tailwind"), ("vite", "Vite"), ("threedotjs", "Three.js"), ("gsap", "GSAP")]),
            ("L4", "Back-end", [("nodedotjs", "Node.js"), ("nestjs", "NestJS"), ("express", "Express"), ("postman", "Postman"), ("insomnia", "Insomnia")]),
            ("L3", "Dados", [("mysql", "MySQL"), ("postgresql", "PostgreSQL"), ("supabase", "Supabase"), ("firebase", "Firebase")]),
            ("L2", "Infra e redes", [("docker", "Docker"), ("git", "Git"), ("archlinux", "Arch Linux"), ("vercel", "Vercel"), ("cisco", "Cisco")]),
            ("L1", "Linguagens", [("typescript", "TypeScript"), ("javascript", "JavaScript"), ("python", "Python"), ("godotengine", "GDScript")]),
        ],
        "net_label": "Trilha de redes e cibersegurança",
        "stack_label": "Stack em camadas",
    },
    "en": {
        "done": "completed", "doing": "in progress",
        "nodes": [
            ("router", ("Networking", "Basics"), "Cisco", True),
            ("term", ("Linux", "Unhatched"), "Cisco", True),
            ("shield", ("Introduction to", "Cybersecurity"), "Cisco", True),
        ],
        "layers": [
            ("L5", "Front end", [("react", "React"), ("nextdotjs", "Next.js"), ("tailwindcss", "Tailwind"), ("vite", "Vite"), ("threedotjs", "Three.js"), ("gsap", "GSAP")]),
            ("L4", "Back end", [("nodedotjs", "Node.js"), ("nestjs", "NestJS"), ("express", "Express"), ("postman", "Postman"), ("insomnia", "Insomnia")]),
            ("L3", "Data", [("mysql", "MySQL"), ("postgresql", "PostgreSQL"), ("supabase", "Supabase"), ("firebase", "Firebase")]),
            ("L2", "Infra & networks", [("docker", "Docker"), ("git", "Git"), ("archlinux", "Arch Linux"), ("vercel", "Vercel"), ("cisco", "Cisco")]),
            ("L1", "Languages", [("typescript", "TypeScript"), ("javascript", "JavaScript"), ("python", "Python"), ("godotengine", "GDScript")]),
        ],
        "net_label": "Networking and cybersecurity track",
        "stack_label": "Layered stack",
    },
}

NODE_ICONS = {
    "router": '<g fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round"><rect x="2" y="13" width="20" height="8" rx="2"/><path d="M6 17h.01M10 17h.01M15 17h3"/><path d="M8.5 9.5a5 5 0 0 1 7 0M6 7a8.5 8.5 0 0 1 12 0"/><path d="M12 13v-1"/></g>',
    "term": '<g fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="3.5" width="20" height="17" rx="2.5"/><path d="M6.5 9.5l3 2.5-3 2.5M12 15h5"/></g>',
    "shield": '<g fill="none" stroke="{c}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"><path d="M12 2.5l8 3v6c0 5-3.4 8.6-8 10-4.6-1.4-8-5-8-10v-6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/></g>',
    "lock": '<g fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round"><rect x="4" y="10.5" width="16" height="11" rx="2.5"/><path d="M8 10.5V7.5a4 4 0 0 1 8 0v3"/><path d="M12 15v2.5"/></g>',
}


def net(t):
    w, h = 1000, 230
    nodes = t["nodes"]
    m = len(nodes)
    nw, nh, gap = 220, 138, 120
    x0 = (w - (m * nw + (m - 1) * gap)) / 2
    y0 = (h - nh) / 2
    cy = y0 + nh / 2
    parts = [f'<rect width="{w}" height="{h}" fill="url(#bg)"/><rect width="{w}" height="{h}" fill="url(#dots)"/>']
    # cabos e pacotes
    for i in range(m - 1):
        xa = x0 + (i + 1) * nw + i * gap
        xb = xa + gap
        live = nodes[i + 1][3]  # cabo tracejado só se levar a um nó em andamento
        dash = '' if live else ' stroke-dasharray="5 6" class="dash"'
        parts.append(f'<line x1="{xa}" y1="{cy}" x2="{xb}" y2="{cy}" stroke="{"#4a3423" if live else "#3a2a1e"}" stroke-width="2"{dash}/>')
        for k in range(2 if live else 1):
            dur = 2.2 if live else 3.4
            parts.append(
                f'<g class="pk" style="--d:{gap - 8}px;animation-duration:{dur}s;animation-delay:{i * 0.45 + k * dur / 2:.2f}s">'
                f'<circle cx="{xa + 4}" cy="{cy}" r="7" fill="{ORANGE}" fill-opacity=".18"/>'
                f'<circle cx="{xa + 4}" cy="{cy}" r="3.6" fill="{ORANGE}"/></g>'
            )
    # nós
    for i, (ic, (l1, l2), issuer, done) in enumerate(nodes):
        x = x0 + i * (nw + gap)
        stroke = (f'stroke="{BORDER}" stroke-width="1.5"' if done
                  else f'stroke="{ORANGE}" stroke-width="1.6" stroke-dasharray="7 6" class="run"')
        parts.append(f'<g transform="translate({x} {y0})">')
        parts.append(f'<rect x="0" y="0" width="{nw}" height="{nh}" rx="14" fill="{TILE}" {stroke}/>')
        if done:
            parts.append(f'<rect x="18" y="0" width="40" height="2" rx="1" fill="{ORANGE}"/>')
        parts.append(f'<g transform="translate(18 18) scale({22 / 24})">{NODE_ICONS[ic].format(c=ORANGE)}</g>')
        parts.append(f'<text x="18" y="70" font-family="GeistB" font-size="16.5" fill="#ffffff">{escape(l1)}</text>')
        parts.append(f'<text x="18" y="91" font-family="GeistB" font-size="16.5" fill="#ffffff">{escape(l2)}</text>')
        if done:
            parts.append(f'<path d="M18 116.5l3.2 3.2 6-6.5" fill="none" stroke="{ORANGE}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
        else:
            parts.append(f'<circle cx="23" cy="116" r="7" fill="{ORANGE}" class="ping"/><circle cx="23" cy="116" r="3.6" fill="{ORANGE}"/>')
        parts.append(f'<text x="36" y="121" font-family="Geist" font-size="13.5" fill="{MUTED}">{escape(issuer)} · {t["done"] if done else t["doing"]}</text>')
        # portas nas bordas
        if i > 0:
            parts.append(f'<circle cx="0" cy="{nh / 2}" r="3.5" fill="#0f0f10" stroke="#5a4030" stroke-width="1.5"/>')
        if i < m - 1:
            parts.append(f'<circle cx="{nw}" cy="{nh / 2}" r="3.5" fill="#0f0f10" stroke="#5a4030" stroke-width="1.5"/>')
        parts.append("</g>")
    style = (
        "<style>"
        ".pk{animation:pk linear infinite;opacity:0}@keyframes pk{0%{transform:translateX(0);opacity:0}10%{opacity:1}85%{opacity:1}100%{transform:translateX(var(--d));opacity:0}}"
        ".dash{animation:ds 1.2s linear infinite}@keyframes ds{to{stroke-dashoffset:-22}}"
        ".run{animation:ds2 1.6s linear infinite}@keyframes ds2{to{stroke-dashoffset:-26}}"
        ".ping{transform-box:fill-box;transform-origin:center;animation:ping 1.8s ease-out infinite}@keyframes ping{0%{transform:scale(.5);opacity:.7}100%{transform:scale(2.2);opacity:0}}"
        "</style>"
    )
    label = t["net_label"] + ": " + "; ".join(f"{a} {b} ({c})" for _, (a, b), c, _ in t["nodes"])
    return wrap_svg(w, h, style + "".join(parts), label)


def stack(t):
    w = 1000
    rh, gap, pad = 58, 10, 24
    n = len(t["layers"])
    h = pad * 2 + n * rh + (n - 1) * gap
    parts = [f'<rect width="{w}" height="{h}" fill="url(#bg)"/><rect width="{w}" height="{h}" fill="url(#dots)"/>']
    rw = w - pad * 2
    for i, (lv, name, techs) in enumerate(t["layers"]):
        y = pad + i * (rh + gap)
        order = n - 1 - i  # acende de baixo para cima, como dado subindo a pilha
        parts.append(f'<g transform="translate({pad} {y})">')
        parts.append(f'<rect x="0" y="0" width="{rw}" height="{rh}" rx="12" fill="{TILE}" stroke="{BORDER}" stroke-width="1.5"/>')
        parts.append(f'<rect x="0" y="0" width="{rw}" height="{rh}" rx="12" fill="none" stroke="url(#lit)" stroke-width="1.8" class="lit" style="animation-delay:{order * 0.55:.2f}s"/>')
        parts.append(f'<rect x="0" y="12" width="3" height="{rh - 24}" rx="1.5" fill="{ORANGE}" class="bar" style="animation-delay:{order * 0.55:.2f}s"/>')
        parts.append(f'<text x="22" y="{rh / 2 + 5}" font-family="MonoR" font-size="13" fill="{ORANGE}">{lv}</text>')
        parts.append(f'<text x="54" y="{rh / 2 + 5.5}" font-family="GeistB" font-size="16" fill="#ffffff">{escape(name)}</text>')
        cx = 230
        for slug, label in techs:
            cw = 12 + 16 + 8 + width(label, 13.5) + 12
            parts.append(f'<g transform="translate({cx} {(rh - 34) / 2})">')
            parts.append(f'<rect width="{cw:.1f}" height="34" rx="8" fill="#1c1814" stroke="#2a221b" stroke-width="1"/>')
            parts.append(f'<g transform="translate(12 9) scale({16 / 24})"><path d="{si_path(slug)}" fill="{ORANGE}"/></g>')
            parts.append(f'<text x="36" y="22" font-family="GeistB" font-size="13.5" fill="{WHITE}">{escape(label)}</text>')
            parts.append("</g>")
            cx += cw + 10
        assert cx < rw, f"camada {name} estourou: {cx}"
        parts.append("</g>")
    total = n * 0.55 + 2.2
    style = (
        "<style>"
        f".lit,.bar{{opacity:0;animation:lit {total:.2f}s ease-in-out infinite}}"
        f"@keyframes lit{{0%{{opacity:0}}8%{{opacity:1}}22%{{opacity:1}}38%{{opacity:0}}100%{{opacity:0}}}}"
        "</style>"
        '<defs><linearGradient id="lit" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#f2701c"/><stop offset=".45" stop-color="#ffb36b" stop-opacity=".7"/><stop offset="1" stop-color="#f2701c" stop-opacity=".05"/></linearGradient></defs>'
    )
    label = t["stack_label"] + ": " + "; ".join(f"{name}: " + ", ".join(l for _, l in techs) for _, name, techs in t["layers"])
    return wrap_svg(w, h, style + "".join(parts), label)


if __name__ == "__main__":
    (ASSETS / "en").mkdir(exist_ok=True)
    for lang, folder in (("pt", ASSETS), ("en", ASSETS / "en")):
        (folder / "net.svg").write_text(net(TEXT[lang]), encoding="utf-8")
        (folder / "stack.svg").write_text(stack(TEXT[lang]), encoding="utf-8")
        print(lang, "ok")
