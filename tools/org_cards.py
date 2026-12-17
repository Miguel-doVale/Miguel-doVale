"""Gera os cards SVG das organizações do README (assets/orgs/*.svg).

Rodar da raiz do repositório: python3 tools/org_cards.py
"""
import base64
import io
from pathlib import Path
from xml.sax.saxutils import escape

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "orgs"
OUT.mkdir(parents=True, exist_ok=True)

FONT = "'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"

ORGS = [
    {
        "slug": "software-house",
        "logo": "sh_logo.png",
        "name": "Software House UNDB",
        "full": "Empresa-escola de software da UNDB",
        "role": "Gestor e Desenvolvedor Full Stack",
        "since": "jun. 2026 – atual",
        "bullets": [
            "Back-end do Portal do Parque Tecnológico de São Luís, para a SEMISPE",
            "APIs REST em NestJS e MySQL, testes no Postman e ambiente em Docker",
            "Front-end da gamificação oficial do IT-WORKS, em React e Three.js",
        ],
        "bg": [("0", "#8a0050"), ("0.55", "#4b2a8f"), ("1", "#0598b5")],
        "ink": "#ffffff",
        "soft": "#ffffffcc",
        "pill_bg": "#ffffff",
        "pill_ink": "#8a0050",
        "dot": "#06c2e3",
    },
    {
        "slug": "lasete",
        "logo": "lasete_logo.png",
        "logo_bg": "#000000",
        "name": "LASETE",
        "full": "Liga Acadêmica de Segurança e Tecnologias Emergentes",
        "role": "Diretor de Projetos",
        "since": "nov. 2026 – atual",
        "bullets": [
            "Coordenação da diretoria de projetos, com equipe de 5 pessoas",
            "Site institucional em React, TypeScript e Supabase, com acesso por RLS",
            "Dashboard interno de projetos e sprints, com três níveis de acesso",
        ],
        "bg": [("0", "#050505"), ("1", "#2a2a2a")],
        "ink": "#ffffff",
        "soft": "#ffffffb3",
        "pill_bg": "#ffffff",
        "pill_ink": "#0b0b0b",
        "dot": "#ffffff",
    },
    {
        "slug": "ladg",
        "logo": "ladg_logo.jpg",
        "name": "LADG",
        "full": "Liga Acadêmica de Desenvolvimento de Games",
        "role": "Diretor de Ensino",
        "since": "nov. 2026 – atual",
        "bullets": [
            "Integração acadêmica entre as ligas de jogos da UNDB, UFMA e CEUMA",
            "Monitor da UNDB GameJam",
            "1º lugar em Jogos Digitais na UNDB GameJam 2026, com o Sabotando Sanidade",
        ],
        "bg": [("0", "#1c0f30"), ("1", "#6c2bd9")],
        "ink": "#ffffff",
        "soft": "#ffffffcc",
        "pill_bg": "#ffffff",
        "pill_ink": "#4a1fa0",
        "dot": "#c9a8ff",
    },
    {
        "slug": "larp",
        "logo": "larp_logo.png",
        "name": "LARP",
        "full": "Liga Acadêmica de Robótica e Programação",
        "role": "Ligante",
        "since": "jul. 2026 – atual",
        "bullets": [
            "Gerente financeiro de setembro a novembro de 2026",
        ],
        "bg": [("0", "#0a0a0a"), ("1", "#2b2b2b")],
        "ink": "#ffffff",
        "soft": "#ffffffb3",
        "pill_bg": "#f2b705",
        "pill_ink": "#0a0a0a",
        "dot": "#f2b705",
    },
]

W = 1000


def logo_data(name: str) -> str:
    im = Image.open(ROOT / "assets" / name).convert("RGBA")
    im.thumbnail((320, 320), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


def pill_width(text: str) -> int:
    return int(len(text) * 7.7) + 32


def card(org: dict) -> str:
    n = len(org["bullets"])
    h = 214 + max(0, n - 1) * 30
    stops = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in org["bg"])
    logo_y = (h - 150) // 2
    bullets = "".join(
        f'<circle cx="252" cy="{158 + i * 30 - 5}" r="4" fill="{org["dot"]}"/>'
        f'<text x="266" y="{158 + i * 30}" fill="{org["ink"]}" font-size="17">{escape(b)}</text>'
        for i, b in enumerate(org["bullets"])
    )
    pw = pill_width(org["role"])
    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-label="{escape(org['name'])}: {escape(org['role'])}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">{stops}</linearGradient>
    <clipPath id="frame"><rect width="{W}" height="{h}" rx="16"/></clipPath>
    <clipPath id="logo"><rect x="56" y="{logo_y}" width="150" height="150" rx="22"/></clipPath>
  </defs>
  <g clip-path="url(#frame)">
    <rect width="{W}" height="{h}" fill="url(#bg)"/>
    <circle cx="{W - 40}" cy="-30" r="190" fill="#ffffff" opacity="0.05"/>
    <circle cx="{W - 120}" cy="{h + 60}" r="150" fill="#ffffff" opacity="0.04"/>
    <rect x="56" y="{logo_y}" width="150" height="150" rx="22" fill="{org.get('logo_bg', '#ffffff')}"/>
    <image x="56" y="{logo_y}" width="150" height="150" clip-path="url(#logo)" preserveAspectRatio="xMidYMid slice" xlink:href="{logo_data(org['logo'])}"/>
    <g font-family="{FONT}">
      <text x="250" y="62" fill="{org['ink']}" font-size="30" font-weight="700">{escape(org['name'])}</text>
      <text x="250" y="88" fill="{org['soft']}" font-size="15">{escape(org['full'])}</text>
      <rect x="250" y="104" width="{pw}" height="28" rx="14" fill="{org['pill_bg']}"/>
      <text x="{250 + pw / 2}" y="123" fill="{org['pill_ink']}" font-size="13.5" font-weight="700" text-anchor="middle">{escape(org['role'])}</text>
      <text x="{250 + pw + 14}" y="123" fill="{org['soft']}" font-size="14">{escape(org['since'])}</text>
      {bullets}
    </g>
  </g>
</svg>
"""


for org in ORGS:
    (OUT / f"{org['slug']}.svg").write_text(card(org), encoding="utf-8")
    print("ok", org["slug"])
