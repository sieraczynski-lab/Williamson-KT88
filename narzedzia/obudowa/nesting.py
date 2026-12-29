"""Rozkroj: wszystkie czesci jednego materialu / grubosci na arkuszach -> DXF_arkusze/*.dxf + podglad PNG.
Warstwy DXF: CIECIE (kontury i otwory przelotowe), FREZ_gl_<od>-<do> (kieszenie / otwory nieprzelotowe,
glebokosc liczona od strony WIDOCZNEJ: czolo frontu, zewnetrzna strona boku), GRAWER, OPIS (nazwy - nie ciac), ARKUSZ."""
import os, math
import stepw

# material: (prefiksy / grupy, arkusz [mm] do wyboru, odstep miedzy czesciami, margines od brzegu, czesci bez obracania)
GROUPS = [
    ("AL_3mm_5754", "aluminium 5754, 3 mm (laser)", lambda n: n.startswith("AL_"),
     [(1000, 2000), (1250, 2500), (1500, 3000)], 6.0, 10.0, ("AL_pokrywa_gorna",)),
    ("SS_2.5mm_nierdzewna", "stal nierdzewna 2,5 mm (laser)", lambda n: n.startswith("SS_"),
     [(1000, 2000), (1250, 2500)], 6.0, 10.0, ()),
    ("AL_10mm_6082", "aluminium 6082 T6, plyta 10 mm (frezowanie CNC, anoda)", lambda n: n.startswith("ALF_"),
     [(1000, 2000), (1250, 2500)], 15.0, 15.0, ("ALF_front", "ALF_bok_lewy", "ALF_bok_prawy")),
]

def _key(lp):
    if getattr(lp, "circ", None): return ("C",) + tuple(round(v, 3) for v in lp.circ)
    if getattr(lp, "segs", None): return ("S",) + tuple(tuple(round(v, 3) for v in stepw.seg_start(sg)) for sg in lp.segs)
    return ("P",) + tuple((round(x, 3), round(y, 3)) for (x, y) in lp)

def _pts(lp):
    if getattr(lp, "circ", None):
        cx, cy, r = lp.circ; return [(cx + r * math.cos(a * math.pi / 18), cy + r * math.sin(a * math.pi / 18)) for a in range(36)]
    if getattr(lp, "segs", None): return [p for sg in lp.segs for p in stepw.seg_pts(sg, 12)]
    return list(lp)

def _pip(x, y, poly):
    c = False; n = len(poly)
    for i in range(n):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1): c = not c
    return c

def logical_parts(model, REC, RECW, pred):
    """Czesci logiczne: wielowarstwowe ALF_* sklejone w jedna czesc z warstwami frezowania."""
    names = [p.name for p in model.parts if pred(p.name)]
    groups = {}
    for n in names:
        base = n
        for b in ("ALF_front", "ALF_bok_lewy", "ALF_bok_prawy"):
            if n.startswith(b): base = b
        groups.setdefault(base, []).append(n)
    out = []
    for base, layers in groups.items():
        outer = REC[layers[0]][0]
        if len(layers) == 1:
            feats = [("CIECIE", lp) for lp in REC[layers[0]][1]]
        else:                                                  # glebokosc od strony widocznej
            ws = [RECW[l] for l in layers]
            lo = min(min(w) for w in ws); hi = max(max(w) for w in ws)
            vis = lo if base in ("ALF_front", "ALF_bok_lewy") else hi
            dep = lambda w: abs(w - vis)
            span, geo = {}, {}
            for l in layers:
                a, b = sorted((dep(RECW[l][0]), dep(RECW[l][1])))
                for lp in REC[l][1]:
                    k = _key(lp); geo[k] = lp
                    s = span.get(k, (a, b)); span[k] = (min(s[0], a), max(s[1], b))
            T = hi - lo; feats = []
            def inside(k1, k2):                                # otwor k1 lezy w otworze k2
                poly = _pts(geo[k2])
                return all(_pip(x, y, poly) for (x, y) in _pts(geo[k1]))
            for k, (a, b) in span.items():
                through = a < 1e-6 and b > T - 1e-6
                if not through and a < 1e-6:                   # otwor od czola + wieksze kieszenie od tylu = przelot
                    cov = sorted(span[k2] for k2 in span if k2 != k and inside(k, k2))
                    reach = b
                    for (c0, c1) in cov:
                        if c0 <= reach + 1e-6: reach = max(reach, c1)
                    through = reach > T - 1e-6
                lay = "CIECIE" if through else "FREZ_gl_%.1f-%.1f" % (a, b)
                feats.append((lay, geo[k]))
        eng = []
        for l in layers: eng += model.ENGRAVE.get(l, [])
        xs = [p[0] for p in _pts(outer)]; ys = [p[1] for p in _pts(outer)]
        out.append(dict(name=base, outer=outer, feats=feats, eng=eng, x0=min(xs), y0=min(ys), w=max(xs) - min(xs), h=max(ys) - min(ys)))
    return out

def maxrects(parts, W, H, gap, margin, norot, order=0):
    """MaxRects (best short side fit), obrot o 90 st. dozwolony poza czesciami widocznymi. Zwraca liste arkuszy."""
    keys = [lambda p: -p["w"] * p["h"], lambda p: -max(p["w"], p["h"]), lambda p: (-min(p["w"], p["h"]), -max(p["w"], p["h"])),
            lambda p: -(p["w"] + p["h"])]
    todo = sorted(parts, key=keys[order % len(keys)])
    sheets = []
    while todo:
        free = [(margin, margin, W - 2 * margin + gap, H - 2 * margin + gap)]
        placed, rest = [], []
        for p in todo:
            best = None
            for rot in ((False, True) if not p["name"].startswith(norot) else (False,)):
                w, h = (p["h"], p["w"]) if rot else (p["w"], p["h"])
                w += gap; h += gap
                for (fx, fy, fw, fh) in free:
                    if w <= fw + 1e-6 and h <= fh + 1e-6:
                        sc = (min(fw - w, fh - h), max(fw - w, fh - h), fy, fx)
                        if best is None or sc < best[0]: best = (sc, fx, fy, w, h, rot)
            if best is None: rest.append(p); continue
            _, x, y, w, h, rot = best
            placed.append((p, x, y, rot))
            nf = []
            for (fx, fy, fw, fh) in free:
                if x >= fx + fw or x + w <= fx or y >= fy + fh or y + h <= fy: nf.append((fx, fy, fw, fh)); continue
                if x > fx: nf.append((fx, fy, x - fx, fh))
                if x + w < fx + fw: nf.append((x + w, fy, fx + fw - x - w, fh))
                if y > fy: nf.append((fx, fy, fw, y - fy))
                if y + h < fy + fh: nf.append((fx, y + h, fw, fy + fh - y - h))
            free = [a for a in nf if not any(a != b and a[0] >= b[0] and a[1] >= b[1] and a[0] + a[2] <= b[0] + b[2] and a[1] + a[3] <= b[1] + b[3] for b in nf)]
        if not placed: raise RuntimeError("czesc wieksza niz arkusz: %s" % rest[0]["name"])
        sheets.append(placed); todo = rest
    return sheets

class Writer:
    def __init__(self): self.L = ["0", "SECTION", "2", "ENTITIES"]
    def poly(self, pts, layer, bulges=None, color=None):
        self.L += ["0", "POLYLINE", "8", layer] + (["62", str(color)] if color else []) + ["66", "1", "70", "1"]
        for i, (x, y) in enumerate(pts):
            self.L += ["0", "VERTEX", "8", layer, "10", "%.4f" % x, "20", "%.4f" % y] + (["42", "%.6f" % bulges[i]] if bulges else [])
        self.L += ["0", "SEQEND"]
    def circle(self, x, y, r, layer): self.L += ["0", "CIRCLE", "8", layer, "10", "%.4f" % x, "20", "%.4f" % y, "40", "%.4f" % r]
    def text(self, x, y, h, s, layer, ang=0): self.L += ["0", "TEXT", "8", layer, "10", "%.3f" % x, "20", "%.3f" % y, "40", "%.2f" % h, "50", "%.1f" % ang, "1", s]
    def save(self, path): open(path, "w").write("\n".join(self.L + ["0", "ENDSEC", "0", "EOF"]) + "\n")

COLORS = {"CIECIE": 7, "GRAWER": 1, "OPIS": 3, "ARKUSZ": 8}

def best_pack(parts, W, H, gap, margin, norot):
    return min((maxrects(parts, W, H, gap, margin, norot, o) for o in range(4)), key=lambda sh: (len(sh), sum(max(y + (p["w"] if r else p["h"]) for (p, x, y, r) in pl) for pl in sh)))

def run(model, REC, RECW, OUT, groups=None, sub="DXF_arkusze", trim=True, note=""):
    groups = groups or GROUPS
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.path import Path
    from matplotlib.patches import PathPatch
    d = os.path.join(OUT, sub); os.makedirs(d, exist_ok=True)
    summary = []
    for (tag, desc, pred, sizes, gap, margin, norot) in groups:
        parts = logical_parts(model, REC, RECW, pred)
        if not parts: continue
        for (W, H) in sizes:                                   # najmniejszy arkusz, na ktorym wszystko miesci sie na jednym
            sheets = best_pack(parts, W, H, gap, margin, norot)
            if len(sheets) == 1: break
        used = [max(y + (p["w"] if rot else p["h"]) for (p, x, y, rot) in pl) + margin for pl in sheets]
        HU = [min(H, int(math.ceil(u / 50.0)) * 50) for u in used] if trim else [H] * len(sheets)  # potrzebny pas arkusza (zaokraglony do 50 mm)
        wr = Writer()
        fig, axs = plt.subplots(1, len(sheets), figsize=(10 * len(sheets), 10 * max(HU) / W + 0.8), dpi=200, squeeze=False)
        for si, placed in enumerate(sheets):
            SX = si * (W + 100)
            Hs = HU[si]
            wr.poly([(SX, 0), (SX + W, 0), (SX + W, Hs), (SX, Hs)], "ARKUSZ", color=8)
            wr.text(SX, Hs + 15, 12, "%s - arkusz %d/%d: potrzebny pas %d x %d mm (z arkusza %d x %d), odstep %.0f mm, margines %.0f mm" % (desc, si + 1, len(sheets), W, Hs, W, H, gap, margin), "OPIS")
            ax = axs[0][si]; ax.add_patch(plt.Rectangle((0, 0), W, Hs, fc=(0.95, 0.95, 0.96), ec="k", lw=0.8))
            for (p, x, y, rot) in placed:
                def T(px, py, p=p, x=x, y=y, rot=rot):
                    u, v = px - p["x0"], py - p["y0"]
                    if rot: u, v = p["h"] - v, u                # obrot o 90 st. przeciwnie do wskazowek zegara
                    return (SX + x + u, y + v)
                def draw(lp, layer):
                    if getattr(lp, "circ", None):
                        cx, cy, r = lp.circ; X, Y = T(cx, cy); wr.circle(X, Y, r, layer)
                    elif getattr(lp, "segs", None):
                        pts = [T(*stepw.seg_start(sg)) for sg in lp.segs]
                        bl = [math.tan((sg[4] - sg[3]) / 4) if sg[0] == "A" else 0.0 for sg in lp.segs]
                        wr.poly(pts, layer, bl)
                    else:
                        wr.poly([T(*q) for q in lp], layer)
                    P = [T(*q) for q in _pts(lp)]
                    ax.add_patch(plt.Polygon([(a - SX, b) for (a, b) in P], closed=True, fill=False,
                                             ec=("k" if layer == "CIECIE" else (0.1, 0.4, 0.9)), lw=0.35 if layer == "CIECIE" else 0.3))
                draw(p["outer"], "CIECIE")
                for (lay, lp) in p["feats"]: draw(lp, lay)
                verts, codes = [], []
                for e in p["eng"]:
                    P = [T(*q) for q in e]; wr.poly(P, "GRAWER", color=1)
                    verts += [(a - SX, b) for (a, b) in P] + [(P[0][0] - SX, P[0][1])]
                    codes += [Path.MOVETO] + [Path.LINETO] * (len(P) - 1) + [Path.CLOSEPOLY]
                if verts: ax.add_patch(PathPatch(Path(verts, codes), fc=(0.85, 0.1, 0.1), ec="none"))
                cxy = T(p["x0"] + p["w"] / 2, p["y0"] + p["h"] / 2)
                fs = max(3.0, min(10.0, min(p["w"], p["h"]) / 6))
                wr.text(cxy[0] - len(p["name"]) * fs * 0.3, cxy[1] - fs / 2, fs, p["name"], "OPIS")
                ax.text(cxy[0] - SX, cxy[1], p["name"].replace("_", " "), fontsize=4.5, ha="center", va="center", color=(0.1, 0.5, 0.1))
            ax.set_xlim(-20, W + 20); ax.set_ylim(-20, Hs + 20); ax.set_aspect("equal"); ax.axis("off")
            ax.set_title("%s\narkusz %d/%d: potrzebny pas %d x %d mm" % (desc, si + 1, len(sheets), W, Hs), fontsize=8)
        fn = "ARKUSZ_%s.dxf" % tag
        wr.save(os.path.join(d, fn))
        plt.tight_layout(); fig.savefig(os.path.join(d, "ARKUSZ_%s.png" % tag), facecolor="white"); plt.close(fig)
        area = sum(p["w"] * p["h"] for p in parts)
        summary.append("%-34s %2d czesci, %d arkusz(e) %d x %d mm, potrzebny pas %s mm" % (fn, len(parts), len(sheets), W, H, " + ".join("%d x %d" % (W, h) for h in HU)))
    with open(os.path.join(d, "CZYTAJ_MNIE.txt"), "w") as fh:
        fh.write(__doc__ + "\n" + note + "\n\n" + "\n".join(summary) + "\n\n"
                 "Kazda czesc ma nazwe na warstwie OPIS (nie ciac). Warstwa CIECIE: kontury zewnetrzne i otwory przelotowe.\n"
                 "Plyta 10 mm: CIECIE = kontur + otwory przelotowe; FREZ_gl_a-b = material usuwany od glebokosci a do b,\n"
                 "liczac od strony widocznej (front: czolo; boki: strona zewnetrzna) - frez 0-a nie dotyczy (zostaje material);\n"
                 "male otwory FREZ (fi 1,6 / fi 3,3) to wiercenia pod gwint M2 / M4.\n"
                 "Czesci widoczne (pokrywa, front, boki) nie sa obracane - kierunek szczotkowania / walcowania wzdluz X arkusza.\n"
                 "Odstepy: laser 6 mm (szczelina ciecia + mostek), frezowanie 15 mm (frez fi 6-8 + zapas).\n")
    return summary
