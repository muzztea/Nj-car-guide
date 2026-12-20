"""Inline SVG illustrations: car silhouettes on colour fields."""

# Side-profile body paths, drawn on a 400x160 canvas, wheels at y=128.
BODIES = {
    "sedan": "M22 118c0-9 6-15 15-17l46-9 44-30c8-5 17-8 27-8h70c11 0 21 4 29 11l33 28 52 9c14 3 24 13 24 27v7c0 5-4 9-9 9H31c-5 0-9-4-9-9z",
    "suv": "M24 116V96c0-8 5-14 13-16l40-8 32-36c6-7 15-11 24-11h112c9 0 17 4 23 11l32 36 40 7c11 2 19 11 19 22v19c0 5-4 9-9 9H33c-5 0-9-4-9-9z",
    "jeep": "M28 118V82c0-6 5-11 11-11h52l12-38c2-6 7-10 13-10h150c7 0 12 5 12 12v36h62c9 0 16 7 16 16v31c0 5-4 9-9 9H37c-5 0-9-4-9-9z",
    "coupe": "M20 120c0-9 7-16 16-18l54-10 48-28c10-6 21-9 33-9h52c14 0 27 5 37 14l26 23 56 9c13 2 22 12 22 25v5c0 5-4 9-9 9H29c-5 0-9-4-9-9z",
}
GLASS = {
    "sedan": "M118 90l30-21c7-5 15-7 23-7h29v28zM210 90V62h24c8 0 15 3 21 8l23 20z",
    "suv": "M98 78l25-30c4-5 10-7 16-7h48v37zM197 78V41h50c6 0 12 3 16 7l25 30z",
    "jeep": "M110 70l10-33c1-3 4-5 7-5h55v38zM192 70V32h70v38z",
    "coupe": "M132 90l34-20c8-5 17-7 26-7h20v27zM222 90V63h12c10 0 19 4 26 10l18 17z",
}
WHEELS = {"sedan": (96, 306), "suv": (100, 304), "jeep": (102, 310), "coupe": (98, 304)}


def car(kind="sedan", body="#ffffff", glass="#121417", x=0, y=0, scale=1.0):
    w1, w2 = WHEELS[kind]
    wheel = lambda cx: (f'<circle cx="{cx}" cy="128" r="25" fill="#121417"/>'
                        f'<circle cx="{cx}" cy="128" r="12" fill="#c9ccd1"/>'
                        f'<circle cx="{cx}" cy="128" r="4" fill="#121417"/>')
    return (f'<g transform="translate({x} {y}) scale({scale})">'
            f'<ellipse cx="200" cy="154" rx="190" ry="6" fill="#000" opacity=".18"/>'
            f'<path d="{BODIES[kind]}" fill="{body}"/>'
            f'<path d="{GLASS[kind]}" fill="{glass}" opacity=".85"/>'
            f'{wheel(w1)}{wheel(w2)}</g>')


def card_art(kind, bg, fg="#ffffff", label=""):
    """Card thumbnail, 400x240."""
    lbl = f'<text x="24" y="44" font-family="Archivo, sans-serif" font-weight="800" font-size="26" fill="{fg}" opacity=".95">{label}</text>' if label else ""
    return (f'<svg viewBox="0 0 400 240" role="img" aria-hidden="true" preserveAspectRatio="xMidYMid slice">'
            f'<rect width="400" height="240" fill="{bg}"/>'
            f'<circle cx="330" cy="40" r="120" fill="#fff" opacity=".07"/>'
            f'<rect y="200" width="400" height="40" fill="#000" opacity=".16"/>'
            f'{lbl}{car(kind, fg, "#121417", 20, 58, .9)}</svg>')


def icon_art(symbol, bg, fg="#ffffff"):
    """Card thumbnail for guides: a big symbol on a colour field."""
    sym = ICONS[symbol].replace("FG", fg).replace("BG", bg)
    return (f'<svg viewBox="0 0 400 240" role="img" aria-hidden="true" preserveAspectRatio="xMidYMid slice">'
            f'<rect width="400" height="240" fill="{bg}"/>'
            f'<circle cx="60" cy="220" r="140" fill="#fff" opacity=".07"/>{sym}</svg>')


ICONS = {
    # credit card + check
    "credit": '<rect x="120" y="62" width="170" height="112" rx="14" fill="FG"/><rect x="120" y="86" width="170" height="20" fill="#121417"/><rect x="138" y="128" width="60" height="10" rx="5" fill="BG" opacity=".6"/><circle cx="286" cy="168" r="34" fill="#121417"/><path d="M270 168l11 11 22-22" stroke="FG" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
    # receipt
    "receipt": '<path d="M150 40h110v160l-18-12-18 12-19-12-18 12-19-12-18 12z" fill="FG"/><rect x="168" y="70" width="74" height="9" rx="4" fill="#121417"/><rect x="168" y="96" width="50" height="9" rx="4" fill="#121417" opacity=".5"/><rect x="168" y="120" width="62" height="9" rx="4" fill="#121417" opacity=".5"/><rect x="168" y="148" width="74" height="12" rx="4" fill="BG"/>',
    # clipboard checklist
    "checklist": '<rect x="140" y="44" width="130" height="160" rx="12" fill="FG"/><rect x="176" y="34" width="58" height="22" rx="8" fill="#121417"/>' + "".join(
        f'<path d="M160 {y}l7 7 13-13" stroke="BG" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/><rect x="192" y="{y - 4}" width="58" height="9" rx="4" fill="#121417" opacity=".7"/>' for y in (86, 120, 154)),
    # shield / law
    "shield": '<path d="M205 36l78 28v54c0 46-34 76-78 90-44-14-78-44-78-90V64z" fill="FG"/><path d="M174 124l22 22 42-44" stroke="BG" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
    # price tag
    "tag": '<path d="M130 70h90l70 70-70 70-90-90z" fill="FG" transform="translate(-10 -30)"/><circle cx="148" cy="66" r="12" fill="BG"/><text x="186" y="152" font-family="Archivo, sans-serif" font-weight="800" font-size="54" fill="#121417" transform="rotate(45 200 130)">$</text>',
    # wrench
    "wrench": '<path d="M262 52a44 44 0 0 0-56 56l-74 74a16 16 0 0 0 22 22l74-74a44 44 0 0 0 56-56l-26 26-20-6-6-20z" fill="FG"/>',
    # calculator
    "calc": '<rect x="148" y="34" width="114" height="172" rx="14" fill="FG"/><rect x="164" y="52" width="82" height="36" rx="6" fill="#121417"/>' + "".join(
        f'<rect x="{164 + c * 29}" y="{102 + r * 26}" width="22" height="18" rx="4" fill="{"BG" if (r, c) == (3, 2) else "#121417"}" opacity="{1 if (r, c) == (3, 2) else .75}"/>' for r in range(4) for c in range(3)),
}


def hero_scene():
    """Big dusk road scene for the home page hero (1200x600)."""
    sky = ('<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">'
           '<stop offset="0" stop-color="#1b2a4a"/><stop offset=".55" stop-color="#e0533a"/><stop offset="1" stop-color="#f7b267"/></linearGradient>'
           '<linearGradient id="road" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2d33"/><stop offset="1" stop-color="#121417"/></linearGradient></defs>')
    # skyline with mill chimneys (Paterson is the Silk City)
    bld = [(0, 300), (60, 260), (110, 320), (150, 230), (210, 290), (260, 250), (330, 310), (380, 270), (450, 300), (520, 240), (580, 280),
           (640, 300), (700, 255), (760, 290), (830, 235), (890, 285), (950, 265), (1010, 300), (1070, 250), (1130, 290)]
    city = "".join(f'<rect x="{x}" y="{y}" width="64" height="{420 - y}" fill="#2b1e2e"/>' for x, y in bld)
    chim = '<rect x="236" y="170" width="16" height="130" fill="#2b1e2e"/><rect x="866" y="160" width="18" height="120" fill="#2b1e2e"/><rect x="560" y="190" width="14" height="80" fill="#2b1e2e"/>'
    wins = "".join(f'<rect x="{x + 12 + (i % 3) * 16}" y="{y + 18 + (i // 3) * 26}" width="7" height="10" fill="#f7b267" opacity=".7"/>'
                   for x, y in bld[::2] for i in range(6) if (x + i) % 4)
    falls = ('<path d="M0 420 C200 400 300 432 600 418 C900 404 1000 430 1200 416 V600 H0z" fill="url(#road)"/>'
             '<rect y="500" width="1200" height="8" fill="#f7d14a" opacity=".85"/>'
             + "".join(f'<rect x="{x}" y="470" width="70" height="5" fill="#fff" opacity=".5"/>' for x in range(20, 1200, 140)))
    sun = '<circle cx="880" cy="250" r="90" fill="#ffd28a" opacity=".9"/>'
    cars = car("coupe", "#e3311d", "#121417", 120, 352, 1.4) + car("suv", "#f4f1ec", "#121417", 690, 392, 1.1)
    beams = '<path d="M760 548 L1200 500 L1200 600 L760 566z" fill="#fff6cc" opacity=".16"/>'
    return (f'<svg class="scene" viewBox="0 0 1200 600" preserveAspectRatio="xMidYMax slice" role="img" aria-label="Illustration of a red coupe and a white SUV on a road at sunset, with an old mill city skyline behind them">'
            f'{sky}<rect width="1200" height="600" fill="url(#sky)"/>{sun}{chim}{city}{wins}{falls}{beams}{cars}</svg>')
