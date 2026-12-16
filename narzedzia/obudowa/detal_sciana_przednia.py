"""Rysunek AL_przod_wewn z DXF -> obudowa/detal_sciana_przednia.png"""
import os, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "..", "..", "obudowa")
L = [l.strip() for l in open(os.path.join(OUT, "DXF", "AL_przod_wewn.dxf"))]
pairs = list(zip(L[0::2], L[1::2]))
fig, ax = plt.subplots(figsize=(12, 4), dpi=150)
i = 0; poly = None
while i < len(pairs):
    c, v = pairs[i]
    if c == "0" and v == "CIRCLE":
        d = {}; i += 1
        while pairs[i][0] != "0": d[pairs[i][0]] = float(pairs[i][1]) if pairs[i][0] in ("10", "20", "40") else 0; i += 1
        ax.add_patch(Circle((d["10"], d["20"]), d["40"], fill=False, lw=0.8)); continue
    if c == "0" and v == "POLYLINE": poly = []
    if c == "0" and v == "VERTEX":
        d = {}; i += 1
        while pairs[i][0] != "0": d[pairs[i][0]] = pairs[i][1]; i += 1
        poly.append((float(d["10"]), float(d["20"]))); continue
    if c == "0" and v == "SEQEND" and poly:
        ax.plot([p[0] for p in poly + poly[:1]], [p[1] for p in poly + poly[:1]], "k-", lw=0.8); poly = None
    i += 1
ax.set_aspect("equal"); ax.grid(alpha=0.3); ax.set_title("AL_przod_wewn - widok od przodu (DXF), luz 0,2")
plt.tight_layout(); plt.savefig(os.path.join(OUT, "detal_sciana_przednia.png"))
