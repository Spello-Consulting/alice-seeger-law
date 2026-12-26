"""Hand-drawn SVG scenes, generated so trees and windows stay easy to adjust."""

def fir(x, y, h, c, light=None):
    """A fir whose trunk base is at (x, y) and whose height is h."""
    w = h * .23
    pts = [(0, -h)]
    tiers = 5
    for i in range(1, tiers + 1):
        t = i / tiers
        pts += [(w * t, -h + h * .92 * t), (w * t * .55, -h + h * .92 * t - h * .015)]
    right = pts[:-1]
    left = [(-a, b) for a, b in reversed(right[1:])]
    p = lambda s: ' '.join(f'{x+a:.0f},{y+b:.0f}' for a, b in s)
    out = f'<path d="M{x-h*.02:.0f} {y-h*.1:.0f}h{h*.04:.0f}v{h*.1:.0f}h-{h*.04:.0f}z" fill="#0a2226"/><polygon points="{p(right+left)}" fill="{c}"/>'
    if light:
        out += f'<polygon points="{p(right+[(0, -h*.08)])}" fill="{light}"/>'
    return out

DEFS = '''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#10363b"/><stop offset=".5" stop-color="#285a60"/><stop offset=".68" stop-color="#b98f80"/><stop offset=".8" stop-color="#f6bd8d"/></linearGradient>
<linearGradient id="river" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3b98d"/><stop offset="1" stop-color="#3d6f75"/></linearGradient>
<linearGradient id="room" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe49a"/><stop offset="1" stop-color="#ffc24d"/></linearGradient>
<linearGradient id="spill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffcf5a" stop-opacity=".55"/><stop offset="1" stop-color="#ffcf5a" stop-opacity="0"/></linearGradient>
</defs>'''

def person(x, y, hair, top, flip=1, bun=False):
    """Seated figure, seen from the waist up; (x, y) is the table line."""
    b = '<circle cx="-24" cy="-122" r="11" fill="%s"/>' % hair if bun else ''
    return f'''<g transform="translate({x} {y}) scale({flip} 1)">{b}
<path d="M-36 0c-4-52 8-76 36-78 24 0 34 22 38 46l26 24-8 10-34-16v14z" fill="{top}"/>
<path d="M-8-88h15v16c-4 6-11 6-15 0z" fill="#c98d68"/>
<ellipse cx="2" cy="-105" rx="19" ry="22" fill="#dca37d"/>
<path d="M-20-98c-6-24 6-36 24-34 12 0 19 8 18 16-14 2-24-2-28-4 0 10-4 18-8 24z" fill="{hair}"/></g>'''

def table_scene():
    """What you see through the kitchen window: lamp, two people, papers, mugs. 300 x 210."""
    return f'''<rect width="300" height="210" fill="url(#room)"/>
<rect x="14" y="34" width="62" height="7" fill="#b9762f"/><path d="M22 34v-18h9v18zM34 34v-22h7v22zM44 34v-15h11v15zM58 34v-20h8v20z" fill="#d98b3d"/>
<path d="M232 20h50v44h-50z" fill="#fff3cf"/><path d="M237 59l14-22 10 13 6-7 10 16z" fill="#7da396"/>
<path d="M149 0h2v32h-2z" fill="#7a4a1f"/><path d="M122 54c2-16 12-24 28-24s26 8 28 24z" fill="#10363b"/><ellipse cx="150" cy="54" rx="28" ry="4" fill="#fffbe8"/>
{person(78,164,'#7b4a2b','#c4553b',1,True)}{person(224,164,'#3a2c28','#2c6a70',-1)}
<rect x="24" y="162" width="252" height="12" rx="2" fill="#8a5427"/><rect x="24" y="172" width="252" height="4" fill="#6c3f1b"/>
<path d="M44 176h10v34h-10zM246 176h10v34h-10z" fill="#6c3f1b"/>
<path d="M126 162l8-7h44l6 7z" fill="#fff"/><path d="M138 158.500h34M140 156.500h28" stroke="#8fa7a5" stroke-width="1"/>
<path d="M104 146h15v16h-15z" fill="#fff8e6"/><path d="M119 149q8 0 0 9" fill="none" stroke="#fff8e6" stroke-width="3"/>
<path d="M194 146h15v16h-15z" fill="#10363b"/><path d="M194 149q-8 0 0 9" fill="none" stroke="#10363b" stroke-width="3"/>'''

def house():
    boards = ''.join(f'<path d="M1010 {y}h470" stroke="#d9e3dc" stroke-opacity=".10" stroke-width="2"/>' for y in range(500, 790, 18))
    return f'''<path d="M1390 300h52v120h-52z" fill="#7d4a3c"/><path d="M1424 300h18v120h-18z" fill="#5f362c"/><path d="M1384 292h64v14h-64z" fill="#8f5848"/>
<path d="M1010 480h470v310h-470z" fill="#3a6468"/>{boards}
<path d="M960 492L1245 322l285 170z" fill="#0b282c"/><path d="M960 492l285-170 12 7-273 163z" fill="#f0b68a"/>
<circle cx="1245" cy="430" r="27" fill="#ffcf5a"/><path d="M1245 403v54M1218 430h54" stroke="#e9efe9" stroke-width="5"/><circle cx="1245" cy="430" r="27" fill="none" stroke="#e9efe9" stroke-width="6"/>
<path d="M1010 492h470v14h-470z" fill="#071e21" opacity=".55"/>
<g transform="translate(1040 530)">{table_scene()}<path d="M-6-6h312v222h-312z" fill="none" stroke="#eef3ee" stroke-width="12"/><path d="M-16 216h332v12h-332z" fill="#fff"/></g>
<path d="M1382 556h76v234h-76z" fill="#eef3ee"/><path d="M1390 564h60v226h-60z" fill="#b8472f"/><path d="M1400 576h40v66h-40z" fill="#ffd777"/><path d="M1420 576v66M1400 609h40" stroke="#b8472f" stroke-width="4"/><circle cx="1441" cy="690" r="4" fill="#ffcf5a"/>
<path d="M1360 534h110l-12-20h-86z" fill="#0b282c"/><circle cx="1470" cy="586" r="8" fill="#ffe49a"/><circle cx="1470" cy="586" r="30" fill="#ffcf5a" opacity=".22"/>
<path d="M1366 790h108v14h-108z" fill="#93a7a2"/><path d="M1354 804h132v14h-132z" fill="#b6c4be"/>
<path d="M1040 776h300l60 124h-420z" fill="url(#spill)"/>
<path d="M1014 792q14-34 40-18 14-28 44-6 22-20 44 2 26-22 48 4 28-20 46 2 30-16 46 16z" fill="#1c4c43"/>'''

def dusk():
    far = ''.join(fir(x, 706 + (x * 7 % 13), 70 + (x * 13 % 46), '#23595b') for x in range(-10, 1010, 27))
    near = ''.join(fir(x, y, h, '#0b2d31', '#12403f') for x, y, h in [(28,880,330),(118,900,250),(210,905,180),(905,850,300),(976,846,210),(1545,860,430),(1610,880,330)])
    return f'''<svg class="scene" viewBox="0 0 1600 900" preserveAspectRatio="xMaxYMax slice" aria-hidden="true">{DEFS}
<rect width="1600" height="900" fill="url(#sky)"/>
<g transform="translate(470 250) scale(.62)"><path d="M300 640L560 372l34-24 26 16 40 44 230 232z" fill="#8a8e93"/><path d="M560 372l34-24 26 16 40 44 230 232H650l-26-120-30-60z" fill="#6f7a82"/>
<path d="M480 455l80-83 34-24 26 16 40 44 58 58-34-10-22 28-30-34-26 40-28-44-30 30-24-28z" fill="#fff1e2"/><path d="M594 348l26 16 40 44 58 58-34-10-22 28-30-34-14 18z" fill="#dfc9c1"/></g>
<path d="M0 640q190-70 420-22t440-14 400-30 340 30v220H0z" fill="#56797b"/>
<path d="M0 690q250-46 520-14t560-10 520-6v200H0z" fill="#2f6365"/>{far}
<path d="M0 724q380-26 1040 0v90H0z" fill="url(#river)"/><path d="M150 750h230M420 764h170M90 776h140M640 748h190" stroke="#ffe3c4" stroke-width="3" stroke-linecap="round" opacity=".55"/>
<path d="M0 806q380-46 780-26 420 10 820 0v130H0z" fill="#16423f"/>{house()}
<path d="M0 860q300-44 720-10t880 0v50H0z" fill="#0c2c2f"/>{near}</svg>'''

def table():
    return f'''<svg class="spot" viewBox="-14 -14 328 246" role="img" aria-label="Illustration of two people talking over papers at a kitchen table">{DEFS}{table_scene()}<path d="M-6-6h312v222h-312z" fill="none" stroke="#eef3ee" stroke-width="12"/><path d="M-14 214h328v14h-328z" fill="#fff"/></svg>'''

def loaf(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-34 0c-8-26 10-36 34-36s42 10 34 36z" fill="#c97b35"/><path d="M0-36c24 0 42 10 34 36H14c6-16 0-28-14-36z" fill="#a85f24"/><path d="M-18-25l9 13M-3-29l9 14M12-27l8 13" stroke="#f3cf95" stroke-width="4" stroke-linecap="round"/></g>'

def shop():
    stripes = ''.join(f'<path d="M{60+i*48} 150h48l{(i-5)*1.6:.0f} 56a24 18 0 0 1-48 0z" fill="{"#b8472f" if i%2 else "#fff4e2"}"/>' for i in range(10))
    return f'''<svg class="spot" viewBox="0 0 600 470" role="img" aria-label="Illustration of a small neighborhood bakery">{DEFS}
<path d="M40 60h520v390H40z" fill="#1c4f54"/><path d="M500 60h60v390h-60z" fill="#153f44"/><path d="M26 44h548v22H26z" fill="#0b282c"/>
<path d="M90 82h420v52H90z" fill="#0f343a"/><text x="300" y="118" text-anchor="middle" font-family="Young Serif,Georgia,serif" font-size="29" fill="#ffcf5a">Upper Crust Bread</text>
<path d="M76 200h300v190H76z" fill="url(#room)"/><path d="M76 200h300v190H76z" fill="none" stroke="#eef3ee" stroke-width="10"/>
<path d="M84 300h284v8H84z" fill="#8a5427"/><path d="M84 376h284v10H84z" fill="#8a5427"/>
{loaf(130,300)}{loaf(212,300)}{loaf(294,300)}{loaf(150,376,1.15)}{loaf(240,376,1.15)}{loaf(328,376,1.0)}
<path d="M406 200h108v250H406z" fill="#eef3ee"/><path d="M416 210h88v240h-88z" fill="#b8472f"/><path d="M430 226h60v110h-60z" fill="#ffd777"/><path d="M440 258h40v24h-40z" fill="#fff"/><text x="460" y="275" text-anchor="middle" font-family="Figtree,sans-serif" font-weight="700" font-size="14" fill="#10363b">OPEN</text><circle cx="494" cy="352" r="5" fill="#ffcf5a"/>
{stripes}<path d="M56 144h488v10H56z" fill="#0b282c"/>
<path d="M0 450h600v20H0z" fill="#0b282c"/><path d="M76 390h300l30 60H46z" fill="url(#spill)" opacity=".6"/></svg>'''

def ridge():
    t = ''.join(fir(x, 120, 44 + (x * 17 % 52), '#0b2a2e') for x in range(-10, 1620, 34))
    return f'<svg class="ridge" viewBox="0 0 1600 120" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><path d="M0 74q400-46 800-16t800-14v80H0z" fill="#1f5257"/>{t}</svg>'
