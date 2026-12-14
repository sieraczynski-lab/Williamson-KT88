"""Grawer: napisy i symbole jako zamkniete kontury (mm) do DXF (warstwa GRAWER) - laser / frez V.
Czcionka Poppins (SIL Open Font License) w fonts/."""
import os, math
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = {"regular": os.path.join(HERE, "fonts", "Poppins-Regular.ttf"),
         "light": os.path.join(HERE, "fonts", "Poppins-Light.ttf"),
         "kursywa": os.path.join(HERE, "fonts", "texgyrechorus-mediumitalic.otf")}   # TeX Gyre Chorus (Zapf Chancery)

def _glyph(ch, size, weight):
    fp = FontProperties(fname=FONTS[weight])
    tp = TextPath((0, 0), ch, size=size, prop=fp)
    return [[(float(x), float(y)) for (x, y) in poly] for poly in tp.to_polygons(closed_only=True) if len(poly) > 2]

def text(s, cx, cy, cap, spacing=0.25, weight="regular"):
    """Napis wysrodkowany w (cx, cy) - cy = srodek wysokosci wersalikow; cap = wysokosc wersalikow [mm];
    spacing = dodatkowy odstep miedzy literami jako ulamek cap. Zwraca liste konturow."""
    size = cap / 0.70                                 # Poppins: wysokosc wersalikow ok. 0,70 em
    fp = FontProperties(fname=FONTS[weight])
    polys, x = [], 0.0
    for ch in s:
        if ch == " ":
            x += size * 0.28 + cap * spacing; continue
        g = _glyph(ch, size, weight)
        adv = TextPath((0, 0), ch + "|", size=size, prop=fp).get_extents().width - TextPath((0, 0), "|", size=size, prop=fp).get_extents().width
        polys += [[(px + x, py) for (px, py) in p] for p in g]
        x += adv + cap * spacing
    x -= cap * spacing
    ys = [p[1] for g in polys for p in g]
    capc = cap / 2.0
    return [[(px - x / 2 + cx, py - capc + cy) for (px, py) in p] for p in polys]

def power(cx, cy, d, w):
    """Symbol zasilania IEC 5009 (kolo z przerwa u gory + kreska), srednica d, grubosc linii w."""
    r0, r1, gap, n = d / 2 - w, d / 2, math.radians(40), 48
    a0, a1 = math.pi / 2 + gap, math.pi / 2 + 2 * math.pi - gap
    outer = [(cx + r1 * math.cos(a0 + (a1 - a0) * k / n), cy + r1 * math.sin(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]
    inner = [(cx + r0 * math.cos(a1 - (a1 - a0) * k / n), cy + r0 * math.sin(a1 - (a1 - a0) * k / n)) for k in range(n + 1)]
    bar = [(cx - w / 2, cy + 0.05 * d), (cx + w / 2, cy + 0.05 * d), (cx + w / 2, cy + d * 0.62), (cx - w / 2, cy + d * 0.62)]
    return [outer + inner, bar]

def hline(x0, x1, y, w):
    return [[(x0, y - w / 2), (x1, y - w / 2), (x1, y + w / 2), (x0, y + w / 2)]]

def word(s, cx, cy, width, font="kursywa"):
    """Napis z kerningiem czcionki (kursywa), szerokosc calosci = width [mm], srodek obrysu w (cx, cy)."""
    tp = TextPath((0, 0), s, size=10.0, prop=FontProperties(fname=FONTS[font]))
    e = tp.get_extents(); k = width / e.width
    mx, my = (e.x0 + e.x1) / 2, (e.y0 + e.y1) / 2
    return [[((x - mx) * k + cx, (y - my) * k + cy) for (x, y) in p] for p in tp.to_polygons(closed_only=True) if len(p) > 2]
