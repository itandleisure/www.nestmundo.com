"""Tekent de scènes voor de website (assets/tekening/*.webp) met de figuurtjes uit de app.

figuren.json bevat de figuurtjes uit de app (src/huisstijl/Figuurtje.tsx) als losse SVG.
Dit script schrijft per scène een SVG naar tools/tekening-svg/. Maak daar daarna
met een browser een PNG van (1280x720) en zet die om naar WebP in assets/tekening/.
"""
import json, os
from pathlib import Path
HIER = Path(__file__).resolve().parent
F = json.load(open(HIER / 'figuren.json'))
W, H = 1280, 720
FONT = 'font-family="&apos;Baloo 2&apos;, sans-serif"'
C = dict(navy="#1f4e79", diep="#163a5b", terra="#c8643b", terraD="#a54f2c", perzik="#eba07a", perzikL="#f8d6c2",
         honing="#efc56b", honingD="#d9a441", blad="#3aa66a", bladD="#2b8253", lucht="#3d8fd1", luchtL="#a9d0f0",
         hemel="#dcedfb", gras="#8fcf9c", gras2="#6bb983", zand="#f6e3c4", zee="#7db9e8", hout="#c98f62", houtD="#a8754d")

def fig(n, x, y, s=1.0, flip=False):
    """Figuur met voeten op (x, y)."""
    if flip:
        return f'<g transform="translate({x + 100*s},{y - 188*s}) scale({-s},{s})">{F[n]}</g>'
    return f'<g transform="translate({x - 100*s},{y - 188*s}) scale({s})">{F[n]}</g>'

def wolk(x, y, w=140, o=1):
    return (f'<g opacity="{o}" fill="#fff"><rect x="{x}" y="{y}" width="{w}" height="{w*.26:.0f}" rx="{w*.13:.0f}"/>'
            f'<circle cx="{x+w*.38:.0f}" cy="{y}" r="{w*.2:.0f}"/><circle cx="{x+w*.62:.0f}" cy="{y+4}" r="{w*.14:.0f}"/></g>')

def route(d, kl=C['navy'], sw=6):
    return f'<path d="{d}" fill="none" stroke="{kl}" stroke-width="{sw}" stroke-linecap="round" stroke-dasharray="1 16"/>'

def svg(body, bg=C['hemel']):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{bg}"/>{body}</svg>'

def koffer(x, y, s=1.0):
    # koffer met voeten/wielen op y
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-18 -168v-26a8 8 0 0 1 8-8h20a8 8 0 0 1 8 8v26" fill="none" stroke="{C["diep"]}" stroke-width="7"/>'
            f'<rect x="-60" y="-170" width="120" height="150" rx="18" fill="{C["terra"]}"/>'
            f'<path d="M-30 -160v130M0 -160v130M30 -160v130" stroke="{C["terraD"]}" stroke-width="5" opacity=".6"/>'
            f'<g transform="rotate(-8 -22 -110)"><rect x="-46" y="-128" width="44" height="32" rx="6" fill="#fff"/><rect x="-42" y="-124" width="36" height="24" rx="4" fill="none" stroke="{C["navy"]}" stroke-width="2.5"/><circle cx="-24" cy="-112" r="6" fill="none" stroke="{C["navy"]}" stroke-width="2.5"/></g>'
            f'<g transform="rotate(10 28 -70)"><circle cx="28" cy="-70" r="20" fill="{C["honing"]}"/><circle cx="28" cy="-70" r="14" fill="none" stroke="{C["terraD"]}" stroke-width="2.5" stroke-dasharray="3 3"/></g>'
            f'<circle cx="-38" cy="-10" r="11" fill="{C["diep"]}"/><circle cx="38" cy="-10" r="11" fill="{C["diep"]}"/></g>')

def huis_nl(x, y, w, h, kl):
    g = w/2
    return (f'<path d="M{x} {y} V{y-h} L{x+g*.5} {y-h} L{x+g*.5} {y-h-22} L{x+g} {y-h-48} L{x+g*1.5} {y-h-22} L{x+g*1.5} {y-h} L{x+w} {y-h} V{y}Z" fill="{kl}"/>'
            + ''.join(f'<rect x="{x+w*.2+c*w*.34:.0f}" y="{y-h+20+r*46}" width="{w*.24:.0f}" height="30" rx="3" fill="#fff"/>' for r in range(int((h-40)//46)) for c in range(2))
            + f'<rect x="{x+w*.38:.0f}" y="{y-38}" width="{w*.24:.0f}" height="38" rx="3" fill="{C["diep"]}"/>')

def molen(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-34 0 L-20 -150 H20 L34 0Z" fill="{C["houtD"]}"/><path d="M-26 -150 Q0 -190 26 -150Z" fill="{C["diep"]}"/>'
            f'<rect x="-10" y="-40" width="20" height="40" rx="10" fill="{C["diep"]}"/>'
            f'<g transform="translate(0,-150) rotate(20)" stroke="#fff" stroke-width="6"><path d="M0 0V-120M0 0V120M0 0H-120M0 0H120"/></g>'
            f'<g transform="translate(0,-150) rotate(20)" fill="#ffffff" opacity=".9"><rect x="4" y="-118" width="26" height="90"/><rect x="-30" y="28" width="26" height="90"/><rect x="28" y="4" width="90" height="26"/><rect x="-118" y="-30" width="90" height="26"/></g>'
            f'<circle cx="0" cy="-150" r="9" fill="{C["diep"]}"/></g>')

def huis_es(x, y, w, h, deur=C['lucht']):
    return (f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="#fff"/><rect x="{x-6}" y="{y-h-10}" width="{w+12}" height="14" rx="4" fill="{C["terra"]}"/>'
            f'<rect x="{x+w*.15:.0f}" y="{y-h+26}" width="{w*.24:.0f}" height="26" rx="12" fill="{C["luchtL"]}"/>'
            f'<rect x="{x+w*.58:.0f}" y="{y-46}" width="{w*.26:.0f}" height="46" rx="{w*.13:.0f}" fill="{deur}"/>')

def huis_uk(x, y, w, h, kl, deur):
    """Rijtjeshuis van baksteen met schoorsteen en witte schuiframen."""
    return (f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{kl}"/>'
            f'<path d="M{x-6} {y-h} L{x+w/2} {y-h-40} L{x+w+6} {y-h}Z" fill="{C["diep"]}"/>'
            f'<rect x="{x+w*.66:.0f}" y="{y-h-46}" width="16" height="30" fill="{kl}"/><rect x="{x+w*.66-2:.0f}" y="{y-h-50}" width="20" height="6" fill="{C["diep"]}"/>'
            + ''.join(f'<rect x="{x+w*.16+c*w*.4:.0f}" y="{y-h+16+r*44}" width="{w*.28:.0f}" height="30" rx="2" fill="#fff" stroke="#f3efe6" stroke-width="3"/><path d="M{x+w*.16+c*w*.4:.0f} {y-h+31+r*44} h{w*.28:.0f}" stroke="{kl}" stroke-width="2"/>' for r in range(int((h-50)//44)) for c in range(2))
            + f'<rect x="{x+w*.36:.0f}" y="{y-42}" width="{w*.28:.0f}" height="42" rx="{w*.14:.0f}" fill="{deur}"/>')

def telefooncel(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-22" y="-112" width="44" height="112" rx="4" fill="#d1242f"/>'
            f'<path d="M-24 -112 Q0 -126 24 -112Z" fill="#d1242f"/><rect x="-16" y="-104" width="32" height="8" rx="2" fill="#fff"/>'
            + ''.join(f'<rect x="{-15+c*11}" y="{-90+r*14}" width="8" height="10" fill="{C["luchtL"]}"/>' for r in range(5) for c in range(3))
            + '</g>')

def klokkentoren(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-18" y="-190" width="36" height="190" fill="#d8c08f"/>'
            f'<rect x="-22" y="-200" width="44" height="40" fill="#cdb27c"/><circle cx="0" cy="-180" r="13" fill="#fff" stroke="{C["diep"]}" stroke-width="3"/>'
            f'<path d="M0 -180 v-8 M0 -180 h6" stroke="{C["diep"]}" stroke-width="2.5"/><path d="M-22 -200 L0 -250 L22 -200Z" fill="{C["diep"]}"/></g>')

def huis_de(x, y, w, h, kl):
    """Vakwerkhuis: wit met donkere balken en een steil rood dak."""
    balk = C["houtD"]
    return (f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="#fbf4e6"/>'
            f'<path d="M{x-6} {y-h} L{x+w/2} {y-h-58} L{x+w+6} {y-h}Z" fill="{kl}"/>'
            f'<path d="M{x} {y-h} h{w} M{x} {y-h/2} h{w} M{x} {y} h{w} M{x+3} {y-h} v{h} M{x+w-3} {y-h} v{h} M{x+w/2} {y-h} v{h}'
            f' M{x} {y-h} L{x+w/2} {y-h/2} L{x+w} {y-h} M{x} {y-h/2} L{x+w/2} {y} L{x+w} {y-h/2}" stroke="{balk}" stroke-width="5" fill="none"/>'
            f'<rect x="{x+w*.12:.0f}" y="{y-h*.88:.0f}" width="{w*.24:.0f}" height="{h*.22:.0f}" rx="2" fill="{C["luchtL"]}"/>'
            f'<rect x="{x+w*.64:.0f}" y="{y-h*.88:.0f}" width="{w*.24:.0f}" height="{h*.22:.0f}" rx="2" fill="{C["luchtL"]}"/>'
            f'<rect x="{x+w*.62:.0f}" y="{y-40}" width="{w*.24:.0f}" height="40" rx="3" fill="{C["diep"]}"/>')

def vlag(x, y, soort):
    """Vlag aan een paal met de voet op (x, y)."""
    if soort == 'nl':
        doek = '<rect width="84" height="18" fill="#ae1c28"/><rect y="18" width="84" height="18" fill="#fff"/><rect y="36" width="84" height="18" fill="#21468b"/>'
    elif soort == 'de':
        doek = '<rect width="84" height="18" fill="#111"/><rect y="18" width="84" height="18" fill="#dd0000"/><rect y="36" width="84" height="18" fill="#ffce00"/>'
    elif soort == 'es':
        doek = '<rect width="84" height="14" fill="#c60b1e"/><rect y="14" width="84" height="28" fill="#ffc400"/><rect y="42" width="84" height="14" fill="#c60b1e"/>'
    else:  # Verenigd Koninkrijk
        doek = ('<svg width="84" height="42" viewBox="0 0 60 30"><clipPath id="uk-s"><path d="M0 0v30h60V0z"/></clipPath><clipPath id="uk-t"><path d="M30 15h30v15zv15H0zH0V0zV0h30z"/></clipPath>'
                '<g clip-path="url(#uk-s)"><path d="M0 0v30h60V0z" fill="#012169"/><path d="M0 0l60 30m0-30L0 30" stroke="#fff" stroke-width="6"/>'
                '<path d="M0 0l60 30m0-30L0 30" clip-path="url(#uk-t)" stroke="#c8102e" stroke-width="4"/><path d="M30 0v30M0 15h60" stroke="#fff" stroke-width="10"/>'
                '<path d="M30 0v30M0 15h60" stroke="#c8102e" stroke-width="6"/></g></svg>')
    return (f'<g transform="translate({x},{y})"><rect x="-4" y="-150" width="8" height="150" rx="3" fill="{C["diep"]}"/>'
            f'<g transform="translate(4,-148)">{doek}</g></g>')

def palm(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M0 0 C 6 -60, -4 -120, 10 -170" stroke="{C["houtD"]}" stroke-width="14" fill="none" stroke-linecap="round"/>'
            + ''.join(f'<path d="M10 -170 q{dx*.5} {dy-30} {dx} {dy}" stroke="{C["blad"]}" stroke-width="16" fill="none" stroke-linecap="round"/>' for dx, dy in [(-80, 10), (80, 0), (-60, -40), (60, -50), (0, -70)])
            + '</g>')

def tablet(x, y, w, h, inhoud='', rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot})"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="14" fill="{C["diep"]}"/>'
            f'<svg x="{-w/2+8}" y="{-h/2+8}" width="{w-16}" height="{h-16}" viewBox="0 0 {w-16} {h-16}"><rect width="100%" height="100%" rx="6" fill="{C["hemel"]}"/>{inhoud}</svg></g>')

def bel(x, y, tekst, kl="#fff", ink=C['navy'], staart='l', fs=30):
    w = len(tekst)*fs*.56 + 40
    tx = x+22 if staart == 'l' else x+w-22
    return (f'<g><rect x="{x}" y="{y}" width="{w:.0f}" height="{fs+30}" rx="{(fs+30)/2:.0f}" fill="{kl}"/>'
            f'<path d="M{tx} {y+fs+26} l{-6 if staart=="l" else 6} 22 l20 -22z" fill="{kl}"/>'
            f'<text x="{x+w/2:.0f}" y="{y+fs+8}" text-anchor="middle" {FONT} font-weight="700" font-size="{fs}" fill="{ink}">{tekst}</text></g>')

S = {}

# 1. Op reis: het nest gaat mee (cover)
def cover(van='nl'):
    """De voorplaat: het gezin op reis van het oude land (van) naar Spanje."""
    vertrek = ([molen(90, 440, .78), huis_nl(170, 452, 70, 150, C['terra']), huis_nl(244, 452, 64, 124, C['navy']), huis_nl(312, 452, 70, 140, C['houtD']), huis_nl(386, 456, 58, 110, C['terraD'])]
               if van == 'nl' else
               [huis_de(70, 456, 84, 130, C['terra']), huis_de(164, 456, 80, 112, C['terraD']), huis_de(254, 456, 84, 140, C['navy']), huis_de(348, 456, 74, 104, C['terra'])]
               if van == 'de' else
               [klokkentoren(70, 452, .9), huis_uk(120, 456, 86, 130, '#b5563a', C['navy']), huis_uk(206, 456, 86, 130, '#a14b33', C['blad']), huis_uk(292, 456, 86, 130, '#b5563a', C['honing']), telefooncel(410, 462, .9)])
    return svg(''.join([
    f'<circle cx="1110" cy="120" r="62" fill="{C["honing"]}"/>', wolk(120, 110, 170), wolk(560, 70, 130, .9), wolk(860, 170, 110, .8),
    # zee in het midden
    f'<rect x="0" y="430" width="1280" height="160" fill="{C["zee"]}"/>',
    ''.join(f'<path d="M{x} {y} q14 -10 28 0 t28 0" stroke="#fff" stroke-width="4" fill="none" opacity=".7" stroke-linecap="round"/>' for x, y in [(520, 470), (640, 500), (760, 465), (590, 540), (720, 550)]),
    # het oude land links
    f'<path d="M0 470 C 120 430, 300 420, 470 452 L470 600 H0Z" fill="{C["gras"]}"/>',
    *vertrek,
    # Spanje rechts
    f'<path d="M800 452 C 940 410, 1120 400, 1280 420 L1280 600 H800Z" fill="{C["zand"]}"/>',
    huis_es(880, 446, 90, 86), huis_es(980, 436, 110, 112, C['blad']), huis_es(1100, 432, 84, 80), huis_es(1186, 430, 80, 120, C['terra']), palm(920, 446, .9), palm(1250, 440, .7),
    # de route over het water
    route("M430 470 C 560 330, 740 330, 870 456"),
    f'<path d="M620 352 l-20 -8 l4 8 l-4 8z" fill="{C["navy"]}"/>',
    # voorgrond: pad met de route
    f'<path d="M0 560 C 300 540, 900 540, 1280 560 V720 H0Z" fill="{C["gras2"]}"/>',
    f'<path d="M0 640 C 300 600, 900 600, 1280 630 V720 H0Z" fill="#f1dcb6"/>',
    route("M40 672 C 360 628, 900 628, 1240 660", C['terra'], 7),
    # vlaggen: van het oude land naar Spanje
    vlag(455, 470, van),
    vlag(835, 456, 'es'),
    # het gezin onderweg
    fig('kiko', 860, 690, 1.0, flip=True),
    fig('teo', 690, 694, 1.2),
    koffer(560, 700, 1.0),
    fig('nesto', 560, 508, .62),
    fig('mila', 440, 700, 1.4),
]))

S['cover'] = cover('nl')

# 2. Schermtijd: Teo op de bank met de tablet, de speeltijdklok aan de muur
TABLET_APP = (f'<path d="M0 120 C 60 96, 120 104, 200 92 V200 H0Z" fill="{C["gras"]}"/><circle cx="170" cy="30" r="14" fill="{C["honing"]}"/>'
              f'<g transform="translate(20,40) scale(.32)">{F["nesto"]}</g>'
              f'<rect x="78" y="34" width="88" height="22" rx="11" fill="#fff"/><text x="122" y="51" text-anchor="middle" {FONT} font-weight="700" font-size="15" fill="{C["navy"]}">Hoi Teo!</text>')
S['schermtijd'] = svg(''.join([
    f'<rect width="1280" height="520" fill="#fdf1e6"/><rect y="520" width="1280" height="200" fill="#e9cfae"/>',
    # raam met landschap
    f'<rect x="120" y="90" width="300" height="230" rx="14" fill="{C["hemel"]}" stroke="#fff" stroke-width="14"/><path d="M127 260 C 200 230, 300 240, 413 220 V313 H127Z" fill="{C["gras"]}"/><circle cx="360" cy="150" r="26" fill="{C["honing"]}"/><path d="M270 97v216M127 205h286" stroke="#fff" stroke-width="10"/>',
    # speeltijdklok
    f'<g transform="translate(960,190)"><circle r="96" fill="#fff"/><path d="M0 0 L0 -84 A84 84 0 0 1 72.7 42 Z" fill="{C["blad"]}"/><circle r="84" fill="none" stroke="{C["navy"]}" stroke-width="8"/><path d="M0 0 V-56 M0 0 L38 20" stroke="{C["diep"]}" stroke-width="9" stroke-linecap="round"/><circle r="9" fill="{C["terra"]}"/></g>',
    f'<text x="960" y="330" text-anchor="middle" {FONT} font-weight="700" font-size="28" fill="{C["navy"]}">nog 20 minuten</text>',
    # lamp en plant
    f'<path d="M560 0 v70" stroke="{C["diep"]}" stroke-width="4"/><path d="M520 120 q40 -70 80 0z" fill="{C["honing"]}"/>',
    f'<rect x="1130" y="430" width="70" height="90" rx="10" fill="{C["terra"]}"/>' + ''.join(f'<path d="M1165 430 q{dx} -60 {dx*1.6} -110" stroke="{C["blad"]}" stroke-width="14" fill="none" stroke-linecap="round"/>' for dx in (-30, 0, 30)),
    # bank
    f'<rect x="300" y="360" width="680" height="120" rx="40" fill="{C["terra"]}"/><rect x="330" y="440" width="620" height="110" rx="26" fill="{C["perzik"]}"/><rect x="270" y="420" width="90" height="150" rx="36" fill="{C["terraD"]}"/><rect x="920" y="420" width="90" height="150" rx="36" fill="{C["terraD"]}"/>',
    f'<rect x="330" y="570" width="24" height="40" fill="{C["houtD"]}"/><rect x="930" y="570" width="24" height="40" fill="{C["houtD"]}"/>',
    f'<rect x="380" y="400" width="120" height="90" rx="22" fill="{C["honing"]}" transform="rotate(-10 440 445)"/>',
    fig('teo', 640, 600, 1.55),
    tablet(650, 560, 210, 148, TABLET_APP, rot=-4),
    fig('kiko', 860, 600, .9, flip=True),
]))

# 3. Taal: Mila en buurmeisje Lina aan tafel, samen Spaans
S['taal'] = svg(''.join([
    f'<rect width="1280" height="720" fill="#fff6e8"/>',
    # raam met olijfboom en wit huis
    f'<rect x="80" y="70" width="330" height="250" rx="14" fill="{C["hemel"]}" stroke="#fff" stroke-width="14"/>{huis_es(240, 300, 130, 110)}<circle cx="150" cy="210" r="56" fill="#7fa05a"/><rect x="144" y="240" width="12" height="70" fill="{C["houtD"]}"/><path d="M245 77v236M87 195h316" stroke="#fff" stroke-width="10" opacity="0"/>',
    # poster met woordjes
    f'<g transform="rotate(3 1010 190)"><rect x="880" y="80" width="260" height="220" rx="12" fill="#fff"/><circle cx="940" cy="150" r="34" fill="{C["terra"]}"/><text x="990" y="160" {FONT} font-weight="700" font-size="30" fill="{C["navy"]}">la manzana</text>'
    f'<circle cx="940" cy="240" r="30" fill="{C["honing"]}"/><text x="990" y="250" {FONT} font-weight="700" font-size="30" fill="{C["navy"]}">el sol</text></g>',
    bel(640, 250, '¡Hola, Mila!', C['honing'], C['diep'], 'r'),
    bel(440, 160, 'Hoi... ¡hola!', '#fff', C['navy'], 'l'),
    fig('mila', 420, 600, 1.65),
    fig('lina', 880, 600, 1.65, flip=True),
    # tafel
    f'<rect x="200" y="520" width="880" height="40" rx="12" fill="{C["hout"]}"/><rect x="220" y="560" width="840" height="200" fill="{C["houtD"]}"/>',
    tablet(650, 505, 230, 70, f'<text x="107" y="40" text-anchor="middle" {FONT} font-weight="700" font-size="26" fill="{C["navy"]}">hola = hoi</text>'),
    f'<g transform="translate(330,520)"><path d="M0 0 h110 v-14 h-110z" fill="{C["lucht"]}"/><path d="M6 -14 h100 v-12 h-100z" fill="{C["blad"]}"/></g>',
    f'<circle cx="960" cy="500" r="22" fill="#e85d4a"/><path d="M960 478 q6 -12 14 -12" stroke="{C["bladD"]}" stroke-width="5" fill="none"/>',
]))

# 4. Opa en oma: videobellen met oma Rosa en opa Max, met een spelletje erbij
SCHERM = (f'<rect width="100%" height="100%" fill="#fbe9dc"/><rect x="30" y="30" width="120" height="100" rx="8" fill="{C["hemel"]}"/><path d="M90 30v100M30 80h120" stroke="#fff" stroke-width="6"/>'
          f'<g transform="translate(170,30) scale(1.45)">{F["oma"]}</g><g transform="translate(400,24) scale(1.5)">{F["opa"]}</g>'
          f'<rect x="560" y="20" width="110" height="34" rx="17" fill="{C["terra"]}"/><text x="615" y="43" text-anchor="middle" {FONT} font-weight="700" font-size="20" fill="#fff">Utrecht</text>')
KAART = lambda x, y, kl, open_: (f'<rect x="{x}" y="{y}" width="56" height="70" rx="8" fill="{kl if open_ else C["navy"]}"/>' + ('' if open_ else f'<circle cx="{x+28}" cy="{y+35}" r="10" fill="none" stroke="#fff" stroke-width="3"/>'))
S['opaoma'] = svg(''.join([
    f'<rect width="1280" height="720" fill="#eaf4fd"/><rect y="560" width="1280" height="160" fill="#e9cfae"/>',
    wolk(80, 90, 120, .8),
    # groot scherm
    f'<rect x="250" y="60" width="780" height="470" rx="30" fill="{C["diep"]}"/>',
    f'<svg x="270" y="80" width="740" height="430" viewBox="0 0 740 430"><rect width="740" height="430" rx="14" fill="#fbe9dc"/>{SCHERM}</svg>',
    f'<rect x="600" y="530" width="80" height="40" fill="{C["diep"]}"/><rect x="520" y="560" width="240" height="18" rx="9" fill="{C["diep"]}"/>',
    # spelletje in de hoek van het scherm
    f'<rect x="800" y="360" width="200" height="130" rx="14" fill="#fff"/>' + KAART(815, 375, C['honing'], True) + KAART(877, 375, C['navy'], False) + KAART(939, 375, C['honing'], True),
    f'<text x="900" y="474" text-anchor="middle" {FONT} font-weight="700" font-size="20" fill="{C["blad"]}">Paar!</text>',
    bel(860, 150, 'Knap, Teo!', '#fff', C['navy'], 'l', 26) if False else '',
    fig('mila', 190, 700, 1.5),
    fig('teo', 1090, 700, 1.35, flip=True),
]))

# 5. Strand: nieuwe vriendjes in het nieuwe land
S['contacten'] = svg(''.join([
    f'<circle cx="1080" cy="110" r="60" fill="{C["honing"]}"/>', wolk(160, 90, 150), wolk(700, 130, 110, .8),
    f'<rect y="300" width="1280" height="200" fill="{C["zee"]}"/>',
    ''.join(f'<path d="M{x} {y} q14 -10 28 0 t28 0" stroke="#fff" stroke-width="4" fill="none" opacity=".7" stroke-linecap="round"/>' for x, y in [(100, 340), (420, 380), (760, 350), (1000, 400), (260, 430)]),
    f'<path d="M0 440 C 300 410, 900 420, 1280 450 V720 H0Z" fill="{C["zand"]}"/>',
    # parasol en handdoek
    f'<path d="M1010 640 L1060 330" stroke="{C["houtD"]}" stroke-width="10"/><path d="M930 360 Q1060 230 1190 360 Z" fill="{C["terra"]}"/><path d="M1060 255 L1010 360 M1060 255 L1110 360" stroke="#fff" stroke-width="8" opacity=".6"/>',
    f'<rect x="880" y="610" width="260" height="70" rx="10" fill="{C["lucht"]}" transform="rotate(-4 1010 645)"/><path d="M900 620 h220 M900 650 h220" stroke="#fff" stroke-width="8" transform="rotate(-4 1010 645)" opacity=".8"/>',
    # zandkasteel
    f'<g transform="translate(560,640)"><rect x="-80" y="-60" width="160" height="60" fill="#e8c993"/><rect x="-80" y="-100" width="44" height="40" fill="#e8c993"/><rect x="36" y="-100" width="44" height="40" fill="#e8c993"/><rect x="-24" y="-130" width="48" height="70" fill="#e8c993"/><path d="M0 -130 v-40" stroke="{C["houtD"]}" stroke-width="4"/><path d="M0 -170 l30 10 l-30 10z" fill="{C["terra"]}"/><rect x="-14" y="-34" width="28" height="34" rx="14" fill="#d9b277"/></g>',
    f'<g transform="translate(700,660) rotate(20)"><rect x="-10" y="-60" width="20" height="60" rx="4" fill="{C["honing"]}"/><path d="M-26 -60 h52 l-8 -40 h-36z" fill="{C["lucht"]}"/></g>',
    fig('lina', 380, 680, 1.4),
    fig('mila', 780, 680, 1.4, flip=True),
    fig('teo', 210, 690, 1.15),
    fig('kiko', 1050, 700, 1.0, flip=True),
]))

# 6. Klusjes: Teo dekt de tafel, het klusjesbord met plaatjes
VINK = lambda x, y: f'<circle cx="{x}" cy="{y}" r="18" fill="{C["blad"]}"/><path d="M{x-8} {y} l6 6 l11 -12" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
S['klusjes'] = svg(''.join([
    f'<rect width="1280" height="720" fill="#fdf1e6"/><rect y="560" width="1280" height="160" fill="#e9cfae"/>',
    # klusjesbord
    f'<rect x="80" y="70" width="380" height="330" rx="20" fill="#fff"/><text x="270" y="122" text-anchor="middle" {FONT} font-weight="700" font-size="34" fill="{C["navy"]}">Klusjes</text>',
    # pictogrammen: bord, bed, plant
    f'<circle cx="150" cy="180" r="30" fill="{C["perzikL"]}"/><circle cx="150" cy="180" r="18" fill="#fff" stroke="{C["perzik"]}" stroke-width="4"/>',
    f'<rect x="120" y="240" width="60" height="34" rx="8" fill="{C["luchtL"]}"/><rect x="120" y="230" width="24" height="18" rx="6" fill="#fff" stroke="{C["luchtL"]}" stroke-width="4"/>',
    f'<rect x="136" y="330" width="28" height="30" rx="5" fill="{C["terra"]}"/><path d="M150 330 q-14 -20 -4 -34 M150 330 q14 -22 6 -36" stroke="{C["blad"]}" stroke-width="7" fill="none" stroke-linecap="round"/>',
    f'<path d="M210 180 h120 M210 256 h120 M210 334 h120" stroke="#e3ebf3" stroke-width="14" stroke-linecap="round"/>',
    VINK(400, 180), VINK(400, 256), f'<circle cx="400" cy="334" r="18" fill="none" stroke="#c9d5e2" stroke-width="4"/>',
    # slinger
    ''.join(f'<path d="M{620+i*80} 40 l40 0 l-20 40z" fill="{[C["terra"], C["honing"], C["blad"], C["lucht"]][i % 4]}"/>' for i in range(8)),
    f'<path d="M600 40 H1260" stroke="{C["houtD"]}" stroke-width="3"/>',
    fig('nesto', 1110, 330, .9),
    bel(900, 110, 'Goed gedaan!', C['honing'], C['diep'], 'r', 28),
    # tafel met borden
    f'<rect x="560" y="430" width="660" height="36" rx="12" fill="{C["hout"]}"/><rect x="600" y="466" width="28" height="200" fill="{C["houtD"]}"/><rect x="1150" y="466" width="28" height="200" fill="{C["houtD"]}"/>',
    ''.join(f'<ellipse cx="{x}" cy="426" rx="46" ry="12" fill="#fff"/><ellipse cx="{x}" cy="424" rx="28" ry="6" fill="#eef2f6"/>' for x in (700, 900)),
    f'<rect x="1010" y="380" width="40" height="48" rx="8" fill="{C["lucht"]}"/><rect x="1070" y="390" width="34" height="38" rx="8" fill="{C["honing"]}"/>',
    fig('teo', 600, 690, 1.6),
    f'<ellipse cx="684" cy="628" rx="54" ry="15" fill="#fff" stroke="#e3ebf3" stroke-width="4"/><ellipse cx="684" cy="625" rx="30" ry="6" fill="#eef2f6"/>',
    fig('kiko', 330, 690, 1.05),
]))

# Teksten in de tekeningen per taal van de website. Nederlands staat in de scènes zelf.
# De taal-scène toont een Nederlands gezin dat Spaans leert; op de Engelse site een Engels gezin.
VERTAAL = {
    'en': {'>Hoi Teo!<': '>Hi Teo!<', '>nog 20 minuten<': '>20 minutes left<', "'Hoi... ¡hola!'": "'Hi... ¡hola!'",
           '>hola = hoi<': '>hola = hi<', '>Utrecht<': '>Leeds<', '>Paar!<': '>A pair!<', '>Klusjes<': '>Chores<', "'Goed gedaan!'": "'Well done!'"},
    'de': {'>Hoi Teo!<': '>Hallo Teo!<', '>nog 20 minuten<': '>noch 20 Minuten<', "'Hoi... ¡hola!'": "'Hallo... ¡hola!'",
           '>hola = hoi<': '>hola = hallo<', '>Utrecht<': '>München<', '>Paar!<': '>Ein Paar!<', '>Klusjes<': '>Aufgaben<', "'Goed gedaan!'": "'Gut gemacht!'"},
    'es': {'>Hoi Teo!<': '>¡Hola, Teo!<', '>nog 20 minuten<': '>quedan 20 minutos<', '>Paar!<': '>¡Pareja!<',
           '>Klusjes<': '>Tareas<', "'Goed gedaan!'": "'¡Muy bien!'"},
}

UIT = HIER / 'tekening-svg'

os.makedirs(UIT, exist_ok=True)
for k, v in S.items():
    open(UIT / f'{k}.svg', 'w').write(v)
# Per taal alleen de scènes die echt anders zijn: <naam>-en.svg, <naam>-es.svg
SCENES = {'nl': S}
for taal, tabel in VERTAAL.items():
    for k, v in S.items():
        if k == 'cover':
            v = {'en': cover('uk'), 'de': cover('de')}.get(taal, v)
        else:
            for oud, nieuw in tabel.items():
                v = v.replace(oud, nieuw)
        if v != S[k]:
            open(UIT / f'{k}-{taal}.svg', 'w').write(v)
            print(f'{k}-{taal}')
print(list(S))
