"""Eksport obudowy Williamsona: STEP, DXF, lista czesci, widoki -> ../../obudowa/
Uzycie: python3 narzedzia/obudowa/export.py (z katalogu glownego repozytorium albo z tego folderu)."""
import sys, os, shutil, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.chdir(HERE)
import stepw
orig = stepw.prism
REC = {}
RECW = {}                                                    # nazwa -> (w0, w1): polozenie warstwy w osi grubosci
def rec(name, color, outer, holes, w0, w1, frame="XY", ref=False, offset=(0, 0, 0)):
    REC[name] = (outer, holes, abs(w1 - w0)); RECW[name] = (w0, w1)
    return orig(name, color, outer, holes, w0, w1, frame, ref, offset)
stepw.prism = rec
import model
from zrender import render
OUT = os.path.normpath(os.path.join(HERE, "..", "..", "obudowa_alu" if model.ALU_FINISH else "obudowa"))
_keep = {}                                                   # rysunki porownawcze robione osobno - zachowac
if os.path.isdir(OUT):
    for _n in os.listdir(OUT):
        if _n.startswith(("porownanie_", "detal_")): _keep[_n] = open(os.path.join(OUT, _n), "rb").read()
shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(os.path.join(OUT, "DXF"))
for _n, _b in _keep.items(): open(os.path.join(OUT, _n), "wb").write(_b)

def dxf(path, loops, ox, oy, engr=()):
    L = ["0", "SECTION", "2", "ENTITIES"]
    for lp in engr:                                          # grawer: warstwa GRAWER, kontury zamkniete (wypelnienie parzysto-nieparzyste)
        L += ["0", "POLYLINE", "8", "GRAWER", "62", "1", "66", "1", "70", "1"]
        for (x, y) in lp:
            L += ["0", "VERTEX", "8", "GRAWER", "10", "%.4f" % (x - ox), "20", "%.4f" % (y - oy)]
        L += ["0", "SEQEND"]
    for lp in loops:
        if getattr(lp, "circ", None):
            cx, cy, r = lp.circ
            L += ["0", "CIRCLE", "8", "0", "10", "%.4f" % (cx - ox), "20", "%.4f" % (cy - oy), "40", "%.4f" % r]
            continue
        if getattr(lp, "segs", None):
            L += ["0", "POLYLINE", "8", "0", "66", "1", "70", "1"]
            for sg in lp.segs:
                st = stepw.seg_start(sg)
                bulge = math.tan((sg[4] - sg[3]) / 4) if sg[0] == "A" else 0.0
                L += ["0", "VERTEX", "8", "0", "10", "%.4f" % (st[0] - ox), "20", "%.4f" % (st[1] - oy), "42", "%.6f" % bulge]
            L += ["0", "SEQEND"]
            continue
        L += ["0", "POLYLINE", "8", "0", "66", "1", "70", "1"]
        for (x, y) in lp:
            L += ["0", "VERTEX", "8", "0", "10", "%.4f" % (x - ox), "20", "%.4f" % (y - oy)]
        L += ["0", "SEQEND"]
    L += ["0", "ENDSEC", "0", "EOF"]
    open(path, "w").write("\n".join(L) + "\n")

def mat(n):
    if n.startswith("ALF_"): return "aluminium 6082 T6 (plyta, frezowane, anoda)"
    if n.startswith("AL_"): return "aluminium 5754"
    if n.startswith("ST_"): return "profil stalowy prostokatny 40x20x1,5 ocynk/czarny - dlugosc"
    if n.startswith("SS_"): return "stal nierdzewna 2,5 mm (laser)"
    return "MDF + fornir"
rows = []
for S in model.parts:
    outer, holes, th = REC[S.name]
    xs = [p[0] for p in outer]; ys = [p[1] for p in outer]
    rows.append((S.name, mat(S.name), th, max(xs) - min(xs), max(ys) - min(ys), len(holes)))
    if not S.name.startswith("ST_"):
        dxf(os.path.join(OUT, "DXF", S.name + ".dxf"), [outer] + list(holes), min(xs), min(ys), model.ENGRAVE.get(S.name, ()))
with open(os.path.join(OUT, "lista_czesci.csv"), "w", encoding="utf-8-sig") as fh:
    fh.write("Czesc;Material;Grubosc [mm];Wymiar A [mm];Wymiar B [mm];Otwory/gniazda;Szt.\n")
    for r in rows:
        fh.write("%s;%s;%.1f;%.1f;%.1f;%d;1\n" % r)
stepw.write_step(os.path.join(OUT, "Williamson_obudowa.step"), model.parts, "Williamson_obudowa")
stepw.write_step(os.path.join(OUT, "Williamson_obudowa_tylko_aluminium.step"), [S for S in model.parts if S.name.startswith(("AL_", "ALF_"))], "Williamson_obudowa_tylko_aluminium")
stepw.write_step(os.path.join(OUT, "Williamson_obudowa_z_elementami.step"), model.parts + model.ref, "Williamson_obudowa_z_elementami")
allp = model.parts + model.ref
render(allp, os.path.join(OUT, "widok_przod.png"), azim=-62, elev=26, title="Williamson KT88 w obudowie Soloist - widok z przodu")
render(allp, os.path.join(OUT, "widok_tyl.png"), azim=118, elev=26, title="Widok z tylu")
render(allp, os.path.join(OUT, "widok_plytka.png"), azim=-58, elev=34, title="Bez pokrywy: plytka Onyxa pod pokrywa",
       skip=("AL_pokrywa", "SS_oslona", "REF_tuleja_M4", "REF_nakretka", "REF_sruba_M4", "DREWNO", "ALF_", "AL_trafo_dach", "REF_KT88", "REF_V", "REF_galka", "REF_przycisk", "REF_LED", "REF_wyswietl"))
render(allp, os.path.join(OUT, "widok_wnetrze.png"), azim=-58, elev=40, title="Wnetrze (bez pokrywy, plytki Onyxa, drewna i dachu trafo)",
       skip=("AL_pokrywa", "SS_oslona", "REF_tuleja_M4", "REF_nakretka", "REF_sruba_M4", "DREWNO", "ALF_", "AL_trafo_dach", "REF_plytka_Onyx", "REF_KT88", "REF_V", "REF_podstawka", "REF_kondensatory", "REF_potencjometr", "REF_tuleja_M3", "REF_galka", "REF_przycisk", "REF_LED", "REF_wyswietl"))
shutil.copy(os.path.join(HERE, "CZYTAJ_MNIE.txt"), OUT)
if model.ALU_FINISH:
    shutil.copy(os.path.join(HERE, "CZYTAJ_MNIE_ALU.txt"), OUT)
    import grawer_podglad; grawer_podglad.run(model, REC, OUT)
import nesting; nesting.run(model, REC, RECW, OUT)
nesting.run(model, REC, RECW, OUT, groups=[            # formatki dostepne w sklepie (material dostarcza klient)
    ("AL_3mm_5754_formatka_480x1000", "aluminium 5754, 3 mm - formatki 480 x 1000", lambda n: n.startswith("AL_"),
     [(480, 1000)], 5.0, 5.0, ("AL_pokrywa_gorna",)),
    ("SS_2.5mm_formatka_200x1490", "stal nierdzewna 2,5 mm - formatka 200 x 1490", lambda n: n.startswith("SS_"),
     [(200, 1490)], 5.0, 5.0, ())], sub="DXF_formatki", trim=False,
    note="Formatki z handlu: AL 3 mm 480 x 1000 mm (2 szt.), nierdzewka 200 x 1490 mm (1 szt.). Odstep 5 mm, margines 5 mm -\n"
         "formatki zmierzyc przed cieciem (musza miec pelny wymiar); przy odstepie 6 / marginesie 10 AL potrzebuje 3. formatki.")
# rysunki ramek oslony lamp z gory (z osiami potencjometrow) + wariant A jako DXF i widok
from PIL import Image, ImageDraw
def top_png(part, path):
    go, gh = part.exact[0], part.exact[1]
    S_, Y0 = 3, 320
    img = Image.new("RGB", (412 * S_, 190 * S_), "white"); dr = ImageDraw.Draw(img)
    def _p(segs): return [((x + 6) * S_, (Y0 - y - 2) * S_) for sg in segs for (x, y) in stepw.seg_pts(sg, 24)]
    dr.polygon(_p(go), fill=(205, 207, 212), outline="black")
    for h in gh: dr.polygon(_p(h), fill="white", outline="black")
    for (x, y) in model.POTS: dr.ellipse(((x + 4) * S_, (Y0 - y - 4) * S_, (x + 8) * S_, (Y0 - y) * S_), fill=(200, 30, 30))
    img.save(path)
cur = [p for p in model.parts if p.name.startswith("SS_oslona_lamp_") and p.name.endswith("srodkowa")][0]
top_png(cur, os.path.join(OUT, "oslona_lamp_wariant_%s_z_gory.png" % model.GUARD_VARIANT))
top_png([p for p in model.parts if p.name.endswith("gorna_KT88")][0], os.path.join(OUT, "oslona_lamp_gorna_KT88_z_gory.png"))
base = [p for p in model.parts if not p.name.startswith("SS_oslona")]
for v, fn in sorted(model.GUARDS.items()):
    if v == model.GUARD_VARIANT: continue
    other = fn()
    os.makedirs(os.path.join(OUT, "DXF", "oslona_inne_warianty"), exist_ok=True)
    for S in other:
        outer, holes, th = REC[S.name]
        xs = [p[0] for p in outer]; ys = [p[1] for p in outer]
        dxf(os.path.join(OUT, "DXF", "oslona_inne_warianty", S.name + ".dxf"), [outer] + list(holes), min(xs), min(ys))
    top_png([p for p in other if p.name.endswith("srodkowa")][0], os.path.join(OUT, "oslona_lamp_wariant_%s_z_gory.png" % v))
    render(base + other + model.ref, os.path.join(OUT, "widok_przod_oslona_%s.png" % v), azim=-62, elev=26, title="Oslona lamp - wariant %s" % v)
print(OUT, len(rows))
