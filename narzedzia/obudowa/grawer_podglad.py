"""Podglad grawerunku (front, pokrywa) w wariancie aluminiowym -> PNG."""
import os, math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.path import Path
from matplotlib.patches import PathPatch, Circle
import stepw

def _pts(lp):
    if getattr(lp, "circ", None): return None
    if getattr(lp, "segs", None): return [p for sg in lp.segs for p in stepw.seg_pts(sg, 24)]
    return list(lp)

def _draw(ax, loops, color, ec):
    for lp in loops:
        if getattr(lp, "circ", None):
            cx, cy, r = lp.circ; ax.add_patch(Circle((cx, cy), r, fc=color, ec=ec, lw=0.4))
        else:
            p = _pts(lp); ax.add_patch(plt.Polygon(p, closed=True, fc=color, ec=ec, lw=0.4))

def _engr(ax, polys, color):
    verts, codes = [], []
    for p in polys:
        verts += p + [p[0]]; codes += [Path.MOVETO] + [Path.LINETO] * (len(p) - 1) + [Path.CLOSEPOLY]
    ax.add_patch(PathPatch(Path(verts, codes), fc=color, ec="none"))

def one(REC, name, engr, extra_holes, path, title, bg=(0.17, 0.17, 0.19), eng=(0.86, 0.87, 0.9)):
    outer, holes, th = REC[name]
    xs = [p[0] for p in _pts(outer)]; ys = [p[1] for p in _pts(outer)]
    w, h = max(xs) - min(xs), max(ys) - min(ys)
    fig = plt.figure(figsize=(w / 25.4 * 0.9, h / 25.4 * 0.9 + 0.5), dpi=200)
    ax = fig.add_axes([0.02, 0.02, 0.96, 0.96 * h / (h + 12.7)])
    _draw(ax, [outer], bg, "black")
    _draw(ax, list(holes) + list(extra_holes), "white", "black")
    _engr(ax, engr, eng)
    ax.set_xlim(min(xs) - 2, max(xs) + 2); ax.set_ylim(min(ys) - 2, max(ys) + 2); ax.set_aspect("equal"); ax.axis("off")
    fig.suptitle(title, fontsize=9, y=0.995)
    fig.savefig(path, facecolor="white"); plt.close(fig)

def run(model, REC, OUT):
    for name, polys in model.ENGRAVE.items():
        if name.startswith("ALF_front"):
            one(REC, name, polys, [], os.path.join(OUT, "grawer_front.png"),
                "Front %d mm - widok od przodu, grawer (czarna anoda, grawer laserem)" % model.AF)
        elif name == "AL_pokrywa_gorna":
            one(REC, name, polys, [], os.path.join(OUT, "grawer_pokrywa.png"),
                "Pokrywa gorna - widok z gory (przod na dole), grawer", bg=(0.17, 0.17, 0.19))
