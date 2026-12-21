"""Generate the SVG graphics used in the profile README.

Every graphic is written twice, once for GitHub's dark theme and once for the
light theme; README.md picks the right one with <picture>.

Edit the content below (STATS, STACK, ...) and run:

    pip install pillow
    python scripts/build_assets.py
"""

from __future__ import annotations

import json
from html import escape
from pathlib import Path

from PIL import ImageFont

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ICONS = json.loads((Path(__file__).parent / "icons.json").read_text())

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace"

# Text is measured with DejaVu Sans, which is wider than the fonts GitHub
# readers actually see, so labels never overflow their chip.
_MEASURE = {}


def text_width(text: str, size: float, bold: bool = False) -> float:
    key = (size, bold)
    if key not in _MEASURE:
        name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
        try:
            _MEASURE[key] = ImageFont.truetype(name, int(size * 4))
        except OSError:
            _MEASURE[key] = None
    font = _MEASURE[key]
    if font is None:
        return len(text) * size * 0.6
    return font.getlength(text) / 4


THEMES = {
    "dark": {
        "bg": "#0d1117",
        "card": "#151b23",
        "border": "#2b333d",
        "text": "#e6edf3",
        "muted": "#9198a1",
        "faint": "#3d444d",
        "chip": "#1c232c",
        "accent": "#2dd4bf",
        "accent2": "#a78bfa",
        "accent3": "#f59e0b",
        "accent4": "#38bdf8",
    },
    "light": {
        "bg": "#ffffff",
        "card": "#f6f8fa",
        "border": "#d1d9e0",
        "text": "#1f2328",
        "muted": "#59636e",
        "faint": "#d1d9e0",
        "chip": "#ffffff",
        "accent": "#0d9488",
        "accent2": "#7c3aed",
        "accent3": "#c2410c",
        "accent4": "#0369a1",
    },
}


def luminance(hex_color: str) -> float:
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i : i + 2], 16) / 255 for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def write(name: str, svg: str) -> None:
    ASSETS.mkdir(exist_ok=True)
    (ASSETS / name).write_text(svg.strip() + "\n", encoding="utf-8")
    print("wrote", ASSETS / name)


# --------------------------------------------------------------------------
# Banner
# --------------------------------------------------------------------------

NAME = "Keval Rakholiya"
ROLE = "Data Engineer  ·  AI Engineer  ·  BI Developer"
TAGLINE = [
    "I build the pipelines, warehouses and LLM workflows",
    "that turn messy, multi-source data into decisions.",
]
META = [
    ("pin", "Los Angeles, CA"),
    ("badge", "AWS Certified Data Engineer – Associate"),
    ("bolt", "3+ yrs in data"),
]


def meta_icon(kind: str, x: float, y: float, color: str) -> str:
    if kind == "pin":
        return (
            f'<path transform="translate({x},{y})" fill="none" stroke="{color}" stroke-width="1.6" '
            'stroke-linecap="round" stroke-linejoin="round" '
            'd="M7 15s5-4.6 5-8.5A5 5 0 0 0 2 6.5C2 10.4 7 15 7 15z M7 8.4a1.9 1.9 0 1 0 0-3.8 1.9 1.9 0 0 0 0 3.8z"/>'
        )
    if kind == "badge":
        return (
            f'<path transform="translate({x},{y})" fill="none" stroke="{color}" stroke-width="1.6" '
            'stroke-linecap="round" stroke-linejoin="round" '
            'd="M7 1.5l1.7 1.2 2.1-.1.7 2 1.7 1.2-.6 2 .6 2-1.7 1.2-.7 2-2.1-.1L7 14.1l-1.7-1.2-2.1.1-.7-2L.8 9.8l.6-2-.6-2 1.7-1.2.7-2 2.1.1z M4.9 7.8l1.5 1.5 2.9-3"/>'
        )
    return (
        f'<path transform="translate({x},{y})" fill="none" stroke="{color}" stroke-width="1.6" '
        'stroke-linecap="round" stroke-linejoin="round" d="M8.2 1.5 2.5 9h4.3l-1 5.5L11.5 7H7.2z"/>'
    )


def banner(theme: str) -> str:
    t = THEMES[theme]
    W, H = 1200, 340
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
        f'role="img" aria-label="{escape(NAME)}, {escape(ROLE)}">',
        "<defs>",
        f'<linearGradient id="g1" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t["accent"]}"/>'
        f'<stop offset="1" stop-color="{t["accent2"]}"/></linearGradient>',
        f'<pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">'
        f'<circle cx="1" cy="1" r="1" fill="{t["faint"]}"/></pattern>',
        f'<clipPath id="clip"><rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="16"/></clipPath>',
        "<style>",
        ".flow{stroke-dasharray:5 9;animation:flow 1.6s linear infinite}",
        "@keyframes flow{to{stroke-dashoffset:-28}}",
        ".pulse{animation:pulse 2.4s ease-in-out infinite}",
        "@keyframes pulse{0%,100%{opacity:.35}50%{opacity:1}}",
        "@media (prefers-reduced-motion:reduce){.flow,.pulse{animation:none}}",
        "</style>",
        "</defs>",
        f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="16" fill="{t["card"]}" stroke="{t["border"]}"/>',
        '<g clip-path="url(#clip)">',
        f'<rect x="640" y="0" width="560" height="{H}" fill="url(#grid)" opacity=".9"/>',
        f'<rect x="0" y="0" width="{W}" height="4" fill="url(#g1)"/>',
        "</g>",
    ]

    # Left: identity
    x0 = 64
    parts.append(
        f'<text x="{x0}" y="98" font-family="{MONO}" font-size="15" fill="{t["accent"]}" '
        f'letter-spacing=".5">~/keval $ whoami</text>'
    )
    parts.append(
        f'<text x="{x0}" y="152" font-family="{FONT}" font-size="50" font-weight="700" '
        f'fill="{t["text"]}">{escape(NAME)}</text>'
    )
    parts.append(
        f'<text x="{x0}" y="190" font-family="{FONT}" font-size="21" font-weight="600" '
        f'fill="url(#g1)">{escape(ROLE)}</text>'
    )
    for i, line in enumerate(TAGLINE):
        parts.append(
            f'<text x="{x0}" y="{228 + i * 25}" font-family="{FONT}" font-size="17" '
            f'fill="{t["muted"]}">{escape(line)}</text>'
        )
    mx = x0
    for kind, label in META:
        parts.append(meta_icon(kind, mx, 286, t["muted"]))
        parts.append(
            f'<text x="{mx + 21}" y="298" font-family="{FONT}" font-size="14" '
            f'fill="{t["muted"]}">{escape(label)}</text>'
        )
        mx += 21 + text_width(label, 14) + 26

    # Right: pipeline diagram  sources -> warehouse -> outputs
    nodes_src = [("CRM / ATS", 92), ("APIs", 152), ("Files · Docs", 212)]
    nodes_out = [("BI Dashboards", 92), ("LLM Workflows", 152), ("ML Models", 212)]
    sx, cx, ox = 700, 900, 1050
    box_w, box_h = 112, 36
    hub_w, hub_h = 128, 128
    hub_y = 152 - hub_h / 2

    def node(x, y, label, color):
        return (
            f'<rect x="{x - box_w/2}" y="{y - box_h/2}" width="{box_w}" height="{box_h}" rx="9" '
            f'fill="{t["chip"]}" stroke="{color}" stroke-opacity=".75"/>'
            f'<text x="{x}" y="{y + 5}" text-anchor="middle" font-family="{FONT}" font-size="13" '
            f'font-weight="600" fill="{t["text"]}">{escape(label)}</text>'
        )

    for label, y in nodes_src:
        x1, x2 = sx + box_w / 2, cx - hub_w / 2
        parts.append(
            f'<path d="M{x1} {y} C{x1+40} {y} {x2-40} 152 {x2} 152" fill="none" '
            f'stroke="{t["faint"]}" stroke-width="2"/>'
        )
        parts.append(
            f'<path class="flow" d="M{x1} {y} C{x1+40} {y} {x2-40} 152 {x2} 152" fill="none" '
            f'stroke="{t["accent"]}" stroke-width="2"/>'
        )
    for label, y in nodes_out:
        x1, x2 = cx + hub_w / 2, ox - box_w / 2
        parts.append(
            f'<path d="M{x1} 152 C{x1+40} 152 {x2-40} {y} {x2} {y}" fill="none" '
            f'stroke="{t["faint"]}" stroke-width="2"/>'
        )
        parts.append(
            f'<path class="flow" d="M{x1} 152 C{x1+40} 152 {x2-40} {y} {x2} {y}" fill="none" '
            f'stroke="{t["accent2"]}" stroke-width="2"/>'
        )
    for label, y in nodes_src:
        parts.append(node(sx, y, label, t["accent"]))
    for label, y in nodes_out:
        parts.append(node(ox, y, label, t["accent2"]))

    # Hub: warehouse cylinder
    parts.append(
        f'<rect x="{cx - hub_w/2}" y="{hub_y}" width="{hub_w}" height="{hub_h}" rx="18" '
        f'fill="{t["chip"]}" stroke="url(#g1)" stroke-width="2"/>'
    )
    cyl_x, cyl_y = cx, hub_y + 30
    parts.append(
        f'<g fill="none" stroke="{t["text"]}" stroke-width="1.8">'
        f'<ellipse cx="{cyl_x}" cy="{cyl_y}" rx="20" ry="7"/>'
        f'<path d="M{cyl_x-20} {cyl_y} v26 a20 7 0 0 0 40 0 v-26"/>'
        f'<path d="M{cyl_x-20} {cyl_y+13} a20 7 0 0 0 40 0"/></g>'
    )
    parts.append(
        f'<text x="{cx}" y="{hub_y + 88}" text-anchor="middle" font-family="{FONT}" font-size="14" '
        f'font-weight="700" fill="{t["text"]}">Lakehouse</text>'
    )
    parts.append(
        f'<text x="{cx}" y="{hub_y + 106}" text-anchor="middle" font-family="{MONO}" font-size="11" '
        f'fill="{t["muted"]}">raw › clean › mart</text>'
    )
    parts.append(
        f'<circle class="pulse" cx="{cx + hub_w/2 - 14}" cy="{hub_y + 14}" r="4" fill="{t["accent"]}"/>'
    )

    # Caption under diagram
    parts.append(
        f'<text x="{cx}" y="268" text-anchor="middle" font-family="{MONO}" font-size="12" '
        f'fill="{t["muted"]}">ingest → validate → model → serve</text>'
    )
    parts.append("</svg>")
    return "\n".join(parts)


# --------------------------------------------------------------------------
# Impact stats
# --------------------------------------------------------------------------

STATS = [
    ("12+", "production ETL/ELT", "pipelines on AWS & Databricks", "accent"),
    ("25+", "analytical tables", "modeled into one source of truth", "accent4"),
    ("90%+", "field-level accuracy", "on LLM document extraction", "accent2"),
    ("~50%", "fewer ad-hoc requests", "after 8+ Power BI dashboards", "accent3"),
]


def stats(theme: str) -> str:
    t = THEMES[theme]
    W, H = 1200, 168
    gap = 16
    cw = (W - gap * 3) / 4
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
        'role="img" aria-label="Impact: '
        + escape("; ".join(f"{v} {a} {b}" for v, a, b, _ in STATS))
        + '">'
    ]
    for i, (value, line1, line2, color) in enumerate(STATS):
        x = i * (cw + gap)
        c = t[color]
        parts.append(
            f'<rect x="{x + 0.5}" y="0.5" width="{cw - 1}" height="{H - 1}" rx="14" '
            f'fill="{t["card"]}" stroke="{t["border"]}"/>'
        )
        parts.append(f'<rect x="{x + 24}" y="26" width="28" height="4" rx="2" fill="{c}"/>')
        parts.append(
            f'<text x="{x + 24}" y="84" font-family="{FONT}" font-size="44" font-weight="700" '
            f'fill="{t["text"]}">{escape(value)}</text>'
        )
        parts.append(
            f'<text x="{x + 24}" y="114" font-family="{FONT}" font-size="16" font-weight="600" '
            f'fill="{c}">{escape(line1)}</text>'
        )
        parts.append(
            f'<text x="{x + 24}" y="138" font-family="{FONT}" font-size="14" '
            f'fill="{t["muted"]}">{escape(line2)}</text>'
        )
    parts.append("</svg>")
    return "\n".join(parts)


# --------------------------------------------------------------------------
# Tech stack
# --------------------------------------------------------------------------

# (label, simple-icons slug or None, monogram, brand color)
# Brands without a simple-icons glyph get a monogram tile in their brand color;
# practices (RAG, prompt engineering...) get a small accent dot.
STACK = [
    (
        "Data Engineering & Cloud",
        "accent",
        [
            ("Python", "python", None, None),
            ("SQL", None, "SQL", "#336791"),
            ("Apache Spark / PySpark", "apachespark", None, None),
            ("Databricks", "databricks", None, None),
            ("Snowflake", "snowflake", None, None),
            ("AWS", None, "aws", "#FF9900"),
            ("Amazon Redshift", None, "RS", "#8C4FFF"),
            ("Amazon S3", None, "S3", "#569A31"),
            ("PostgreSQL", "postgresql", None, None),
            ("SQL Server", None, "MS", "#CC2927"),
            ("BigQuery", "googlebigquery", None, None),
            ("Apache Airflow", "apacheairflow", None, None),
            ("dbt", None, "dbt", "#FF694B"),
            ("Informatica", None, "INF", "#FF4D00"),
            ("Apache NiFi", "apachenifi", None, None),
            ("Talend", "talend", None, None),
            ("Docker", "docker", None, None),
            ("Git", "git", None, None),
        ],
    ),
    (
        "AI & LLM Engineering",
        "accent2",
        [
            ("Anthropic Claude", "claude", None, None),
            ("OpenAI API", None, "AI", "#10A37F"),
            ("LangChain", "langchain", None, None),
            ("RAG Pipelines", None, None, None),
            ("ChromaDB", None, "CH", "#FF6446"),
            ("Pinecone", None, "PC", "#1C17FF"),
            ("Vector Embeddings", None, None, None),
            ("Prompt Engineering", None, None, None),
            ("LLM Document Extraction", None, None, None),
            ("AI Automation Workflows", None, None, None),
            ("Hugging Face", "huggingface", None, None),
            ("Fine-Tuning", None, None, None),
        ],
    ),
    (
        "Machine Learning & Data Science",
        "accent4",
        [
            ("pandas", "pandas", None, None),
            ("NumPy", "numpy", None, None),
            ("scikit-learn", "scikitlearn", None, None),
            ("TensorFlow / Keras", "tensorflow", None, None),
            ("PyTorch", "pytorch", None, None),
            ("XGBoost", None, "XG", "#189FDD"),
            ("MLflow", "mlflow", None, None),
            ("SageMaker", None, "SM", "#01A88D"),
            ("SHAP", None, None, None),
            ("Jupyter", "jupyter", None, None),
            ("R", "r", None, None),
            ("Streamlit", "streamlit", None, None),
            ("Flask", "flask", None, None),
        ],
    ),
    (
        "Business Intelligence & Analytics",
        "accent3",
        [
            ("Power BI", None, "BI", "#F2C811"),
            ("DAX", None, "DAX", "#C29E0E"),
            ("Tableau", None, "TB", "#E97627"),
            ("Looker", "looker", None, None),
            ("Excel / VBA", None, "XL", "#217346"),
            ("SSIS", None, "IS", "#CC2927"),
            ("Google Analytics 4", "googleanalytics", None, None),
            ("Adobe Analytics", None, "Ad", "#FA0F00"),
            ("Star-Schema Modeling", None, None, None),
            ("KPI Design", None, None, None),
            ("A/B Testing", None, None, None),
        ],
    ),
]


def chip_icon(slug, mono, brand, x, y, t, dot_color) -> str:
    size = 18
    if slug:
        icon = ICONS[slug]
        color = "#" + icon["hex"]
        if theme_is_dark(t) and luminance(color) < 0.25:
            color = t["text"]
        if not theme_is_dark(t) and luminance(color) > 0.85:
            color = t["text"]
        scale = size / 24
        return (
            f'<path transform="translate({x},{y}) scale({scale})" fill="{color}" d="{icon["path"]}"/>'
        )
    if mono:
        fs = 8.5 if len(mono) <= 2 else 7
        txt_color = "#1f2328" if luminance(brand) > 0.6 else "#ffffff"
        return (
            f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="4.5" fill="{brand}"/>'
            f'<text x="{x + size/2}" y="{y + size/2 + fs*0.36}" text-anchor="middle" '
            f'font-family="{FONT}" font-size="{fs}" font-weight="800" fill="{txt_color}">'
            f"{escape(mono)}</text>"
        )
    return (
        f'<circle cx="{x + size/2}" cy="{y + size/2}" r="4" fill="none" stroke="{dot_color}" '
        f'stroke-width="2"/>'
    )


def theme_is_dark(t) -> bool:
    return t is THEMES["dark"]


def stack(theme: str) -> str:
    t = THEMES[theme]
    W = 1200
    pad = 32
    chip_h = 38
    gap_x, gap_y = 10, 10
    font_size = 14.5

    body = []
    y = 0
    for title, color, items in STACK:
        c = t[color]
        y += 34
        body.append(f'<rect x="{pad}" y="{y - 13}" width="4" height="16" rx="2" fill="{c}"/>')
        body.append(
            f'<text x="{pad + 14}" y="{y}" font-family="{FONT}" font-size="17" font-weight="700" '
            f'fill="{t["text"]}">{escape(title)}</text>'
        )
        y += 16
        x = pad
        for label, slug, mono, brand in items:
            w = 14 + 18 + 9 + text_width(label, font_size) + 16
            if x + w > W - pad:
                x = pad
                y += chip_h + gap_y
            body.append(
                f'<rect x="{x + 0.5}" y="{y + 0.5}" width="{w - 1}" height="{chip_h - 1}" rx="10" '
                f'fill="{t["chip"]}" stroke="{t["border"]}"/>'
            )
            body.append(chip_icon(slug, mono, brand, x + 14, y + (chip_h - 18) / 2, t, c))
            body.append(
                f'<text x="{x + 14 + 18 + 9}" y="{y + chip_h/2 + font_size*0.35}" '
                f'font-family="{FONT}" font-size="{font_size}" font-weight="500" '
                f'fill="{t["text"]}">{escape(label)}</text>'
            )
            x += w + gap_x
        y += chip_h + 14
    H = int(y + 18)
    labels = "; ".join(f"{title}: " + ", ".join(i[0] for i in items) for title, _, items in STACK)
    head = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
        f'role="img" aria-label="Tech stack. {escape(labels)}">'
        f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="16" fill="{t["card"]}" '
        f'stroke="{t["border"]}"/>'
    )
    return head + "\n".join(body) + "</svg>"


# --------------------------------------------------------------------------
# Contact buttons (one style that reads on both themes)
# --------------------------------------------------------------------------

BUTTONS = [
    ("portfolio", "Portfolio", "#0d9488",
     "M8 1.5a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13z M1.5 8h13 M8 1.5c1.8 1.8 2.6 4 2.6 6.5S9.8 12.7 8 14.5 "
     "M8 1.5C6.2 3.3 5.4 5.5 5.4 8s.8 4.7 2.6 6.5"),
    ("linkedin", "LinkedIn", "#0a66c2", None),
    ("email", "Email", "#7c3aed",
     "M2 3.5h12a.5.5 0 0 1 .5.5v8a.5.5 0 0 1-.5.5H2a.5.5 0 0 1-.5-.5V4a.5.5 0 0 1 .5-.5z M1.8 4l6.2 4.8L14.2 4"),
    ("resume", "Resume", "#c2410c",
     "M4 1.5h5.5L13 5v9a.5.5 0 0 1-.5.5h-8.5a.5.5 0 0 1-.5-.5V2a.5.5 0 0 1 .5-.5z M9.5 1.5V5H13 M6 8.5h4 M6 11h4"),
]


def button(label: str, color: str, icon: str | None) -> str:
    fs = 14
    w = int(16 + 16 + 8 + text_width(label, fs, bold=True) + 18)
    h = 36
    if icon:
        glyph = (
            f'<path transform="translate(16,10)" fill="none" stroke="#fff" stroke-width="1.6" '
            f'stroke-linecap="round" stroke-linejoin="round" d="{icon}"/>'
        )
    else:
        glyph = (
            '<rect x="16" y="10" width="16" height="16" rx="3" fill="#fff"/>'
            f'<text x="24" y="22" text-anchor="middle" font-family="{FONT}" font-size="11" '
            f'font-weight="800" fill="{color}">in</text>'
        )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" aria-label="{escape(label)}">'
        f'<rect width="{w}" height="{h}" rx="10" fill="{color}"/>{glyph}'
        f'<text x="40" y="{h/2 + fs*0.36}" font-family="{FONT}" font-size="{fs}" font-weight="700" '
        f'fill="#fff">{escape(label)}</text></svg>'
    )


def main() -> None:
    for theme in THEMES:
        write(f"banner-{theme}.svg", banner(theme))
        write(f"impact-{theme}.svg", stats(theme))
        write(f"stack-{theme}.svg", stack(theme))
    for slug, label, color, icon in BUTTONS:
        write(f"btn-{slug}.svg", button(label, color, icon))


if __name__ == "__main__":
    main()
