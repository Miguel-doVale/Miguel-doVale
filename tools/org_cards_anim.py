"""Cards animados das organizações (SVG com CSS), no estilo do site novo da Software House.

Gera assets/orgs/<slug>.svg (português) e assets/orgs/en/<slug>.svg (inglês).
Rodar da raiz do repositório:  python3 tools/org_cards_anim.py
Fontes: pacotes @fontsource (npm) em /tmp/fonts; cada card leva só as letras que usa.
"""
import base64
import io
import random
import re
from pathlib import Path
from xml.sax.saxutils import escape

from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "orgs"
FONTS = Path("/tmp/fonts")
W, H = 1000, 320

FONT_FILES = {
    "Jersey": "fontsource-jersey-15-5.3.1/files/jersey-15-latin-400-normal.woff2",
    "Baloo": "fontsource-baloo-2-5.3.1/files/baloo-2-latin-800-normal.woff2",
    "Mono": "fontsource-jetbrains-mono-5.3.1/files/jetbrains-mono-latin-800-normal.woff2",
    "MonoR": "fontsource-jetbrains-mono-5.3.1/files/jetbrains-mono-latin-400-normal.woff2",
    "Geist": "fontsource-geist-sans-5.3.1/files/geist-sans-latin-400-normal.woff2",
    "GeistB": "fontsource-geist-sans-5.3.1/files/geist-sans-latin-700-normal.woff2",
    "Orbitron": "fontsource-orbitron-5.3.1/files/orbitron-latin-800-normal.woff2",
}


def font_face(family: str, text: str) -> str:
    font = TTFont(FONTS / FONT_FILES[family])
    opts = subset.Options()
    opts.flavor = "woff2"
    sub = subset.Subsetter(opts)
    sub.populate(text=text + " ·–")
    sub.subset(font)
    buf = io.BytesIO()
    font.flavor = "woff2"
    font.save(buf)
    b64 = base64.b64encode(buf.getvalue()).decode()
    return f"@font-face{{font-family:'{family}';src:url(data:font/woff2;base64,{b64}) format('woff2')}}"


def fonts_css(svg_body: str) -> str:
    """Embute só as famílias usadas, com só os caracteres do card."""
    plain = re.sub(r"<[^>]+>", " ", svg_body)
    plain = plain.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
    used = sorted(set(re.findall(r"font-family:'(\w+)'", svg_body)) | set(re.findall(r'font-family="(\w+)"', svg_body)))
    return "".join(font_face(f, plain) for f in used if f in FONT_FILES)


def wrap(body: str, label: str) -> str:
    css = fonts_css(body)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" role="img" aria-label="{escape(label)}">'
        f"<style>{css}"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}}</style>"
        f'<defs><clipPath id="frame"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs>'
        f'<g clip-path="url(#frame)">{body}</g></svg>\n'
    )


def bullets(items, x, y, fam, size, color, dot, step=27):
    out = []
    for i, b in enumerate(items):
        yy = y + i * step
        out.append(f'<rect x="{x}" y="{yy - 9}" width="7" height="7" fill="{dot}"/>')
        out.append(f'<text x="{x + 18}" y="{yy}" font-family="{fam}" font-size="{size}" fill="{color}">{escape(b)}</text>')
    return "".join(out)


def tw(text, size, k=0.6):
    return int(len(text) * size * k)


# ------------------------------------------------------------------ LADG
def ladg(t):
    rnd = random.Random(7)
    stars = "".join(
        f'<circle cx="{rnd.randint(560, 995)}" cy="{rnd.randint(8, 190)}" r="{rnd.choice([0.9, 1.2, 1.5])}" fill="#fff" '
        f'class="tw" style="animation-delay:{rnd.random() * 4:.2f}s"/>'
        for _ in range(42)
    )
    # chão em perspectiva: linhas verticais saindo do ponto de fuga e horizontais descendo
    vx, hz = 800, 210
    verts = "".join(f'<line x1="{vx}" y1="{hz}" x2="{vx + (i * 95)}" y2="{H}"/>' for i in range(-9, 10))
    hors = "".join(f'<line class="fl" x1="420" x2="1000" y1="{hz}" y2="{hz}" style="animation-delay:{-i * 0.5:.2f}s"/>' for i in range(6))
    # sol listrado
    sun = (
        '<defs><linearGradient id="sunG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbe9ff"/>'
        '<stop offset=".35" stop-color="#e2a8ff"/><stop offset=".65" stop-color="#c77dff"/><stop offset="1" stop-color="#9d00ff"/></linearGradient>'
        '<radialGradient id="glowG"><stop offset="0" stop-color="#c77dff" stop-opacity=".55"/><stop offset=".55" stop-color="#9d00ff" stop-opacity=".18"/>'
        '<stop offset="1" stop-color="#9d00ff" stop-opacity="0"/></radialGradient>'
        '<mask id="stripes"><rect x="700" y="80" width="200" height="140" fill="#fff"/>'
        + "".join(f'<rect x="700" y="{150 + i * 14}" width="200" height="{3 + i * 1.6:.1f}" fill="#000"/>' for i in range(5))
        + '</mask><clipPath id="sky"><rect width="1000" height="210"/></clipPath>'
        '<linearGradient id="fadeL" x1="0" x2="1"><stop offset="0" stop-color="#170c38"/><stop offset=".55" stop-color="#170c38" stop-opacity=".85"/>'
        '<stop offset="1" stop-color="#170c38" stop-opacity="0"/></linearGradient></defs>'
        '<circle cx="800" cy="210" r="210" fill="url(#glowG)"/>'
        '<g clip-path="url(#sky)"><circle cx="800" cy="205" r="92" fill="url(#sunG)" mask="url(#stripes)"/></g>'
    )
    mts = '<path d="M560 210 L615 168 L650 192 L705 140 L760 196 L800 178 L850 198 L905 150 L960 190 L1000 172 L1000 210Z" fill="#13072e" stroke="#c77dff" stroke-width="1.5" stroke-opacity=".7"/>'
    cube = (
        '<g class="{c}"><polygon points="0,-18 16,-9 0,0 -16,-9" fill="#b48cff"/><polygon points="-16,-9 0,0 0,18 -16,9" fill="#5a2fd0"/>'
        '<polygon points="16,-9 0,0 0,18 16,9" fill="#3f1ca6"/></g>'
    )
    body = (
        '<style>'
        '.tw{animation:tw 4s ease-in-out infinite}@keyframes tw{50%{opacity:.2}}'
        '.fl{stroke:#c77dff;stroke-width:1.6;animation:fl 3s cubic-bezier(.55,0,1,.45) infinite}'
        '@keyframes fl{from{transform:translateY(0);opacity:0}15%{opacity:1}to{transform:translateY(112px);opacity:1}}'
        '.hz{animation:hz 3s ease-in-out infinite}@keyframes hz{50%{opacity:.55}}'
        '.press{animation:bl 1.6s steps(1) infinite}@keyframes bl{50%{opacity:0}}'
        '.c2{animation:hop 1.8s ease-in-out infinite}.c3{animation:hop 1.8s ease-in-out .9s infinite}'
        '@keyframes hop{0%,100%{transform:translate(var(--x),var(--y)) rotate(10deg)}45%{transform:translate(var(--x),calc(var(--y) - 24px)) rotate(-14deg)}}'
        '.ttl{animation:rgb 4s ease-out infinite}'
        '@keyframes rgb{0%,8%{filter:drop-shadow(3px 0 0 #00e5ff) drop-shadow(-3px 0 0 #9d00ff)}4%{filter:drop-shadow(-3px 0 0 #00e5ff) drop-shadow(3px 0 0 #9d00ff)}12%,100%{filter:drop-shadow(0 0 14px rgba(157,0,255,.6))}}'
        '</style>'
        f'<rect width="{W}" height="{H}" fill="#170c38"/>'
        '<rect width="1000" height="210" fill="#100628"/>'
        f'<g>{stars}</g>{sun}{mts}'
        f'<rect y="{hz}" width="1000" height="{H - hz}" fill="#13072e"/>'
        f'<g stroke="#c77dff" stroke-width="1.2" opacity=".55">{verts}</g><g>{hors}</g>'
        f'<line class="hz" x1="0" x2="1000" y1="{hz}" y2="{hz}" stroke="#f1d6ff" stroke-width="2.5"/>'
        f'{cube.format(c="c2").replace("<g ", "<g style=\"--x:925px;--y:120px\" ")}'
        f'{cube.format(c="c3").replace("<g ", "<g style=\"--x:640px;--y:150px\" ")}'
        f'<rect width="760" height="{H}" fill="url(#fadeL)"/>'
        f'<text x="48" y="104" class="ttl" font-family="Jersey" font-size="92" fill="#c77dff">LADG</text>'
        f'<text x="236" y="102" font-family="Baloo" font-size="22" fill="#ffffff">{escape(t["sub"])}</text>'
        f'<rect x="48" y="132" width="{tw(t["role"], 14, 0.66) + 28}" height="30" rx="15" fill="#c77dff"/>'
        f'<text x="{48 + (tw(t["role"], 14, 0.66) + 28) / 2}" y="152" text-anchor="middle" font-family="Baloo" font-size="14" fill="#170c38" letter-spacing="1">{escape(t["role"].upper())}</text>'
        f'<text x="{48 + tw(t["role"], 14, 0.66) + 44}" y="152" font-family="Geist" font-size="14" fill="#d9c2ff">{escape(t["since"])}</text>'
        + bullets(t["bullets"], 48, 200, "Geist", 16.5, "#ffffff", "#c77dff")
        + f'<text x="952" y="296" text-anchor="end" class="press" font-family="Jersey" font-size="24" fill="#ffffff" letter-spacing="1.5">▶ PRESS START</text>'
    )
    return wrap(body, f"LADG: {t['role']}")


# ------------------------------------------------------------------ LARP
def larp(t):
    rob = Path("/tmp/rob.svg").read_text()
    rob = re.sub(r'<svg class="rob"[^>]*>', "", rob).replace("</svg>", "")
    # Igual ao site da SH: palavras em Geist 400, barras "///" em JetBrains Mono 800
    sl = '<tspan font-family="Mono" font-size="17" dx="7">///</tspan><tspan dx="7"> </tspan>'
    def tape_run(words, n):
        return "".join(f'<tspan font-family="Geist">{escape(w)}</tspan>{sl}' for _ in range(n) for w in words)
    tape = tape_run(["LARP"], 16)
    tape2 = tape_run([t['tape2'][0].upper(), t['tape2'][1].upper()], 8)
    chev_cells = [(0, 0), (1, 1), (2, 2), (1, 3), (0, 4)]
    chev = "".join(f'<rect x="{bx + cx}" y="{cy}" width="1" height="1"/>' for bx in (0, 5, 10) for cx, cy in chev_cells)
    body = (
        '<style>'
        '.tp{animation:tp 24s linear infinite}.tp2{animation:tp 28s linear infinite reverse}'
        '@keyframes tp{to{transform:translateX(-50%)}}'
        '.rob{transform-box:fill-box;transform-origin:center;animation:robo 3.2s cubic-bezier(.45,0,.55,1) infinite}'
        '@keyframes robo{0%,100%{transform:rotate(9deg) translateY(0)}25%{transform:rotate(4deg) translateY(-9px)}50%{transform:rotate(-2deg) translateY(-3px)}75%{transform:rotate(4deg) translateY(-9px)}}'
        '.eye{animation:boot 3.2s ease-in-out infinite}@keyframes boot{0%,20%{fill:#0A0A0A}35%,100%{fill:#FBC118}50%{fill:#8a6a10}}'
        '.chv{animation:chv 1.8s steps(3) infinite}@keyframes chv{to{transform:translate(874px,178px)}}'
        '</style>'
        f'<rect width="{W}" height="{H}" fill="#FBC118"/>'
        '<g transform="rotate(-2 500 30)"><rect x="-40" y="14" width="1080" height="38" fill="#fff"/>'
        f'<g class="tp"><text x="0" y="40" font-size="19" fill="#0A0A0A" xml:space="preserve">{tape}{tape}</text></g></g>'
        f'<g transform="rotate(1.5 500 {H - 30})"><rect x="-40" y="{H - 52}" width="1080" height="38" fill="#fff"/>'
        f'<g class="tp2"><text x="-1200" y="{H - 26}" font-size="19" fill="#0A0A0A" xml:space="preserve">{tape2}{tape2}</text></g></g>'
        '<g transform="translate(700 66)"><g style="filter:drop-shadow(3px 0 0 #fff) drop-shadow(-3px 0 0 #fff) drop-shadow(0 3px 0 #fff) drop-shadow(0 -3px 0 #fff)">'
        f'<svg width="124" height="133" viewBox="0 0 14 15" shape-rendering="crispEdges" overflow="visible"><g class="rob">{rob}</g></svg></g></g>'
        f'<g class="chv" transform="translate(856 178)"><svg width="96" height="32" viewBox="0 0 15 5" shape-rendering="crispEdges" fill="#0A0A0A">{chev}</svg></g>'
        f'<text x="48" y="128" font-family="Mono" font-size="76" fill="#0A0A0A" letter-spacing="-2">LARP</text>'
        f'<text x="268" y="124" font-family="Mono" font-size="17" fill="#0A0A0A">{escape(t["sub"].upper())}</text>'
        f'<rect x="48" y="146" width="{tw(t["role"], 14, 0.62) + 26}" height="30" fill="#ffffff"/>'
        f'<text x="61" y="166" font-family="Mono" font-size="14" fill="#0A0A0A">{escape(t["role"].upper())}</text>'
        f'<text x="{48 + tw(t["role"], 14, 0.62) + 40}" y="166" font-family="MonoR" font-size="14" fill="#0A0A0A">{escape(t["since"])}</text>'
        + bullets(t["bullets"], 48, 214, "MonoR", 15.5, "#0A0A0A", "#0A0A0A")
    )
    return wrap(body, f"LARP: {t['role']}")


# ------------------------------------------------------------------ LASETE
def lasete(t):
    rnd = random.Random(3)
    rows = []
    for _ in range(46):
        rows.append("".join(rnd.choice("01  ") + " " for _ in range(95)))
    rain = "".join(f'<text x="0" y="{i * 15}" xml:space="preserve">{r}</text>' for i, r in enumerate(rows))
    body = (
        '<style>'
        '.rain{animation:rain 16s linear infinite}@keyframes rain{from{transform:translateY(-345px)}to{transform:translateY(0)}}'
        '.cur{animation:bl 1s steps(1) infinite}@keyframes bl{50%{opacity:0}}'
        '.flag{animation:fg 5s ease-in-out infinite}@keyframes fg{50%{opacity:.4}}'
        '</style>'
        '<defs><linearGradient id="lbg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b0b0b"/><stop offset="1" stop-color="#2a2a2a"/></linearGradient>'
        '<linearGradient id="rm" x1="0" y1="0" x2="0" y2="1"><stop offset=".35" stop-color="#fff"/><stop offset=".95" stop-color="#fff" stop-opacity="0"/></linearGradient>'
        '<mask id="rmask"><rect width="1000" height="320" fill="url(#rm)"/></mask></defs>'
        f'<rect width="{W}" height="{H}" fill="url(#lbg)"/>'
        f'<g mask="url(#rmask)"><g class="rain" font-family="MonoR" font-size="12" fill="#ffffff" fill-opacity=".16">{rain}</g></g>'
        '<defs><linearGradient id="veil" x1="0" x2="1"><stop offset="0" stop-color="#0b0b0b" stop-opacity=".92"/><stop offset=".6" stop-color="#121212" stop-opacity=".75"/><stop offset="1" stop-color="#1a1a1a" stop-opacity="0"/></linearGradient></defs>'
        f'<rect width="760" height="{H}" fill="url(#veil)"/>'
        f'<text x="958" y="300" text-anchor="end" class="flag" font-family="GeistB" font-size="54" fill="#ffffff" fill-opacity=".08" letter-spacing="1">CYBER</text>'
        f'<text x="48" y="112" font-family="GeistB" font-size="72" fill="#ffffff" letter-spacing="-1.5">LASETE</text>'
        f'<rect x="340" y="62" width="20" height="50" fill="#ffffff" class="cur"/>'
        f'<text x="382" y="106" font-family="MonoR" font-size="16" fill="#d9d9de">{escape(t["sub"])}</text>'
        f'<rect x="48" y="138" width="{tw(t["role"], 14, 0.62) + 26}" height="30" fill="none" stroke="#ffffff" stroke-width="1.5"/>'
        f'<text x="61" y="158" font-family="Mono" font-size="14" fill="#ffffff">{escape(t["role"].upper())}</text>'
        f'<text x="{48 + tw(t["role"], 14, 0.62) + 40}" y="158" font-family="MonoR" font-size="14" fill="#a8a8ae">{escape(t["since"])}</text>'
        + bullets(t["bullets"], 48, 206, "Geist", 16.5, "#ffffff", "#ffffff")
    )
    return wrap(body, f"LASETE: {t['role']}")


# ------------------------------------------------------------------ Software House
def sh(t):
    """Logo da SH (dois hexágonos abertos + trilhas de circuito) se desenhando em loop."""
    logo = (
        '<defs><linearGradient id="hxg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FF2D95"/>'
        '<stop offset=".5" stop-color="#9b4dff"/><stop offset="1" stop-color="#2f7dff"/></linearGradient></defs>'
        '<g fill="none" stroke-linecap="round" stroke-linejoin="round">'
        '<path class="dr d1" pathLength="1" d="M79.4 33 L50 16 L20.6 33 L20.6 67 L50 84 L79.4 67" stroke="url(#hxg)" stroke-width="4.2"/>'
        '<path class="dr d2" pathLength="1" d="M67.3 40 L50 30 L32.7 40 L32.7 60 L50 70 L67.3 60" stroke="#FF2D95" stroke-width="3.6"/>'
        '<path class="dr d3" pathLength="1" d="M28 15 L41 8" stroke="#3CC8F5" stroke-width="2.6"/>'
        '<path class="dr d3" pathLength="1" d="M62 7 L82 18 L82 34" stroke="#3CC8F5" stroke-width="2.6"/>'
        '<path class="dr d3" pathLength="1" d="M9 47 L9 68 L19 77" stroke="#3CC8F5" stroke-width="2.6"/>'
        '<path class="dr d3" pathLength="1" d="M64 93 L79 85" stroke="#3CC8F5" stroke-width="2.6"/>'
        '<path class="dr d3" pathLength="1" d="M84 50 L84 70" stroke="#2f7dff" stroke-width="2.6"/>'
        '</g>'
        '<g class="nd"><circle cx="62" cy="7" r="3.4" fill="#3CC8F5"/><circle cx="9" cy="47" r="3.4" fill="#3CC8F5"/>'
        '<circle cx="67.3" cy="40" r="3.2" fill="#FF2D95"/><circle cx="67.3" cy="60" r="3.2" fill="#FF2D95"/></g>'
    )
    dots = "".join(
        f'<circle cx="{x}" cy="{y}" r="1.3" fill="#3CC8F5" fill-opacity=".22"/>' for x in range(20, 1000, 28) for y in range(18, 320, 28)
    )
    body = (
        '<style>'
        '.dr{stroke-dasharray:1;stroke-dashoffset:0;animation:draw 7s cubic-bezier(.65,0,.35,1) infinite}'
        '.d2{animation-delay:.35s}.d3{animation-delay:.7s}'
        '@keyframes draw{0%{stroke-dashoffset:1;opacity:1}28%{stroke-dashoffset:0}85%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}'
        '.nd circle{animation:pu 2.4s ease-in-out infinite}@keyframes pu{50%{fill-opacity:.45}}'
        '.glow{animation:gl 7s ease-in-out infinite}@keyframes gl{0%,25%{filter:drop-shadow(0 0 2px rgba(60,200,245,.4))}45%{filter:drop-shadow(0 0 10px rgba(255,45,149,.8)) drop-shadow(0 0 22px rgba(60,200,245,.5))}85%,100%{filter:drop-shadow(0 0 4px rgba(155,77,255,.5))}}'
        '.fl{animation:fl 6s ease-in-out infinite}@keyframes fl{50%{transform:translateY(-6px)}}'
        '.neon{animation:nn 3.5s ease-in-out infinite}@keyframes nn{50%{filter:drop-shadow(0 0 4px #FF2D95) drop-shadow(0 0 14px #FF2D95)}0%,100%{filter:drop-shadow(0 0 2px #FF2D95) drop-shadow(0 0 8px rgba(255,45,149,.6))}}'
        '.scan{animation:sc 4s linear infinite}@keyframes sc{from{transform:translateY(-40px)}to{transform:translateY(340px)}}'
        '</style>'
        '<defs><radialGradient id="shg" cx=".84" cy=".5" r=".45"><stop offset="0" stop-color="#3CC8F5" stop-opacity=".22"/><stop offset="1" stop-color="#3CC8F5" stop-opacity="0"/></radialGradient></defs>'
        f'<rect width="{W}" height="{H}" fill="#0A0A0A"/><g>{dots}</g><rect width="{W}" height="{H}" fill="url(#shg)"/>'
        f'<rect class="scan" x="0" y="0" width="1000" height="2" fill="#3CC8F5" fill-opacity=".25"/>'
        f'<g class="fl"><g class="glow"><svg x="725" y="45" width="230" height="230" viewBox="0 0 100 100" overflow="visible">{logo}</svg></g></g>'
        f'<text x="48" y="96" class="neon" font-family="Orbitron" font-size="46" fill="#ffffff" letter-spacing="1">SOFTWARE HOUSE</text>'
        f'<text x="50" y="126" font-family="Geist" font-size="16" fill="#3CC8F5">{escape(t["sub"])}</text>'
        f'<rect x="48" y="146" width="{tw(t["role"], 14, 0.74) + 28}" height="30" fill="#FF2D95"/>'
        f'<text x="62" y="166" font-family="GeistB" font-size="14" fill="#0A0A0A" letter-spacing=".5">{escape(t["role"].upper())}</text>'
        f'<text x="{48 + tw(t["role"], 14, 0.74) + 44}" y="166" font-family="Geist" font-size="14" fill="#9fb4c0">{escape(t["since"])}</text>'
        + bullets(t["bullets"], 48, 214, "Geist", 16.5, "#ffffff", "#3CC8F5")
    )
    return wrap(body, f"Software House UNDB: {t['role']}")


TEXT = {
    "pt": {
        "software-house": {"sub": "Escritório-escola de software da UNDB", "role": "Gestor e Desenvolvedor Full Stack", "since": "jun. 2026 – atual",
            "bullets": ["Back-end do Portal do Parque Tecnológico de São Luís, para a SEMISPE",
                        "APIs REST em NestJS e MySQL, testes no Postman e ambiente em Docker",
                        "Front-end da gamificação oficial do IT-WORKS, em React e Three.js"]},
        "lasete": {"sub": "Cyber e tecnologias emergentes", "role": "Diretor de Projetos", "since": "nov. 2026 – atual",
            "bullets": ["Coordenação da diretoria de projetos, com equipe de 5 pessoas",
                        "Site institucional em React, TypeScript e Supabase, com acesso por RLS",
                        "Dashboard interno de projetos e sprints, com três níveis de acesso"]},
        "ladg": {"sub": "Games", "role": "Diretor de Ensino", "since": "nov. 2026 – atual",
            "bullets": ["Integração acadêmica entre as ligas de jogos da UNDB, UFMA e CEUMA",
                        "Monitor da UNDB GameJam",
                        "Campeão em Jogos Digitais na UNDB GameJam 2026"]},
        "larp": {"sub": "Robótica e programação", "tape2": ("robótica", "programação"), "role": "Ligante", "since": "jul. 2026 – atual",
            "bullets": ["Gerente financeiro de setembro a novembro de 2026"]},
    },
    "en": {
        "software-house": {"sub": "UNDB's software studio", "role": "Manager & Full Stack Developer", "since": "Jun 2026 – present",
            "bullets": ["Back end of the São Luís Technology Park portal, built for SEMISPE",
                        "REST APIs in NestJS and MySQL, tested in Postman, running in Docker",
                        "Front end for IT-WORKS' official gamification, in React and Three.js"]},
        "lasete": {"sub": "Cyber and emerging technologies", "role": "Projects Director", "since": "Nov 2026 – present",
            "bullets": ["Leading the projects board, a team of 5 people",
                        "League website in React, TypeScript and Supabase, with RLS access control",
                        "Internal dashboard for projects and sprints, with three access levels"]},
        "ladg": {"sub": "Games", "role": "Education Director", "since": "Nov 2026 – present",
            "bullets": ["Academic partnership between the game leagues of UNDB, UFMA and CEUMA",
                        "UNDB GameJam mentor",
                        "1st place in Digital Games at UNDB GameJam 2026"]},
        "larp": {"sub": "Robotics and programming", "tape2": ("robotics", "programming"), "role": "Member", "since": "Jul 2026 – present",
            "bullets": ["Financial manager from September to November 2026"]},
    },
}

BUILD = {"software-house": sh, "lasete": lasete, "ladg": ladg, "larp": larp}

if __name__ == "__main__":
    (OUT / "en").mkdir(parents=True, exist_ok=True)
    for lang, folder in (("pt", OUT), ("en", OUT / "en")):
        for slug, fn in BUILD.items():
            svg = fn(TEXT[lang][slug])
            (folder / f"{slug}.svg").write_text(svg, encoding="utf-8")
            print(lang, slug, f"{len(svg) // 1024} KB")
