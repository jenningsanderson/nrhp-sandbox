#!/usr/bin/env python3
"""MANUAL bespoke: United Methodist Episcopal Church, Park City (10000497).
Photos PDF is NPS not-digitized placeholder; nomination Text PDF embeds
photos - viewed Text pp.27-29 (Photos #0002 west elevation drawing/photo,
#0003 west+south elevations view NE, #0004 rear view SSW). Read S7.
Evidence: 1898 irregularly coursed rough-cut sandstone, rectangular chapel
gable roof moderate pitch/overhang/open rake, two-story NW corner bell
tower, shingled pyramidal roof w/ flared eaves + vented bell enclosure +
lower shingled apron + metal cross, reddish-brown asphalt shingles, main
facade west, diamond wood-slat vent in west gable, tower arched doorway on
north elevation w/ segmental stone arch + paired doors + iron bell above,
concrete stair/ramp, tower windows W/E single-light, north elevation 3
tall narrow pointed-arch windows east of tower, south 3 mirroring, east
elevation blank stone wall + PVC chimney pipe, pointed-arch wood cutouts
above sash, flat cut-stone sills, white vinyl rake/eaves trim.
FOOTPRINT: Overture polygon decodes cleanly (rotated ~20deg): nave
11.5 x 9.2 m, tower 3.9 x 3.9 m projecting north at west end - fits text.
Heights by photo proportion: nave eave 4.6, ridge 7.8, tower top/cross
11.59; Overture height 2.62 m rejected as impossible for church+tower.
Local: u west->east (20deg), v south->north; origin footprint centroid.
Nave u -5.3..6.2, v -5.4..3.8; tower u -5.3..-1.4, v 3.8..7.7.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'a53fa712-7730-4ac0-8d47-1243d43eab3f','version':2,
  'outline':[[-108.9152805,45.6305106],[-108.9152222,45.6303996],[-108.9150839,45.6304352],[-108.9151249,45.6305132],[-108.9152154,45.6304899],[-108.9152327,45.6305228],[-108.9152805,45.6305106]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "10000497", "a53fa712-7730-4ac0-8d47-1243d43eab3f"
A = math.radians(20); EU = (math.cos(A), math.sin(A)); EV = (-math.sin(A), math.cos(A))
def T(u, v): return [u * EU[0] + v * EV[0], u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 4.6, 7.8
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = tuple(T(0.4, -0.8))
    # nave walls (west gable end, south, east blank, north east of tower)
    nave = {"west": S(-5.3, 3.8, -5.3, -5.4), "south": S(-5.3, -5.4, 6.2, -5.4),
            "east": S(6.2, -5.4, 6.2, 3.8), "north": S(6.2, 3.8, -1.4, 3.8),
            "northwest_stub": S(-1.4, 3.8, -5.3, 3.8)}
    for seg in nave.values():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 0.55, "wall", 0.10)          # stone foundation
        B.strip(seg[0], seg[1], EAVE - 0.22, EAVE, "trim", 0.14)  # white eaves trim
    # gable triangles west/east (stone), ridge along u at v=-0.8
    for u in (-5.3, 6.2):
        g.triangle("wall", P(T(u, -5.4), EAVE), P(T(u, 3.8), EAVE), P(T(u, -0.8), RIDGE))
    # roof slopes w/ overhang
    B.roof_quad("roof", (T(-5.75, -5.85), EAVE + 0.05), (T(6.65, -5.85), EAVE + 0.05),
                (T(6.65, -0.8), RIDGE + 0.12), (T(-5.75, -0.8), RIDGE + 0.12))
    B.roof_quad("roof", (T(6.65, 4.25), EAVE + 0.05), (T(-5.75, 4.25), EAVE + 0.05),
                (T(-5.75, -0.8), RIDGE + 0.12), (T(6.65, -0.8), RIDGE + 0.12))
    for i in range(6):  # ventilator covers below ridgeline (south slope, text)
        u = -3.5 + i * 1.7; c = T(u, -1.55)
        g.box("roof", [c[0], RIDGE - 0.42, -c[1]], [0.42, 0.3, 0.42], yaw=math.atan2(-EU[1], EU[0]))
    # tower walls to bell stage
    B.c = tuple(T(-3.35, 5.75))
    tower = {"west": S(-5.3, 7.7, -5.3, 3.8), "north": S(-5.3, 7.7, -1.4, 7.7),
             "east": S(-1.4, 7.7, -1.4, 3.8)}
    for seg in tower.values():
        B.wall(seg[0], seg[1], 7.4, "wall")
        B.strip(seg[0], seg[1], 0, 0.55, "wall", 0.10)
        B.strip(seg[0], seg[1], 4.35, 4.6, "trim", 0.10)        # string course at nave eave
    # shingled apron (flared skirt) 7.0-7.55, vented bell enclosure, pyramidal roof
    def frustum(u0, u1, v0, v1, h0, h1, shrink, mat):
        a = [T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)]
        bb = [T(u0 + shrink, v0 + shrink), T(u1 - shrink, v0 + shrink),
              T(u1 - shrink, v1 - shrink), T(u0 + shrink, v1 - shrink)]
        for k in range(4):
            B.roof_quad(mat, (a[k], h0), (a[(k + 1) % 4], h0), (bb[(k + 1) % 4], h1), (bb[k], h1))
        return bb
    frustum(-5.55, -1.15, 3.55, 7.95, 7.4, 7.9, 0.38, "roof")   # apron flare
    # bell enclosure: louvered panels (accent) inset, corner posts trim
    for seg in [S(-5.05, 7.45, -1.65, 7.45), S(-5.05, 4.05, -5.05, 7.45), S(-1.65, 7.45, -1.65, 4.05)]:
        B.wall(seg[0], seg[1], 8.7, "accent", 7.9, 0)
        for i in range(4):
            B.strip(seg[0], seg[1], 8.05 + i * 0.17, 8.13 + i * 0.17, "trim", 0.05)
    frustum(-5.5, -1.2, 3.6, 7.9, 8.7, 9.2, 0.30, "roof")     # flared eave stage
    apex = T(-3.35, 5.75)
    corners = [T(-5.2, 3.9), T(-1.5, 3.9), T(-1.5, 7.6), T(-5.2, 7.6)]
    for k in range(4):
        g.triangle("roof", P(corners[k], 9.2), P(corners[(k + 1) % 4], 9.2), P(apex, 11.0))
    # metal cross
    c = apex; g.box("accent", [c[0], 11.28, -c[1]], [0.09, 0.62, 0.09])
    g.box("accent", [c[0], 11.38, -c[1]], [0.44, 0.09, 0.09], yaw=math.atan2(-EU[1], EU[0]))
    # fenestration
    B.c = tuple(T(0.4, -0.8))
    w = nave["west"]
    B.gothic(w[0], w[1], 0.72, 0.95, 1.7, 3.9)                   # west window south of tower axis
    B.gothic(w[0], w[1], 0.30, 0.95, 1.7, 3.9)
    # diamond vent in west gable: rotated square via poly outline
    B.poly(w[0], w[1], 0.5, 0.85, [(0, 6.85), (0.5, 6.35), (0, 5.85), (-0.5, 6.35)], "accent", 0.09)
    B.poly(w[0], w[1], 0.5, 1.05, [(0, 6.98), (0.5, 6.35), (0, 5.72), (-0.5, 6.35)], "trim", 0.06)
    for name in ("south", "north"):
        seg = nave[name]
        for u in (0.2, 2.7, 5.0) if name == "south" else (0.4, 2.8, 5.1):
            t = (u + 5.3) / 11.5 if name == "south" else (6.2 - u) / 7.6
            B.gothic(seg[0], seg[1], t, 0.9, 1.55, 3.95)
    # tower: north arched double door + bell above + steps/ramp; W/E windows
    B.c = tuple(T(-3.35, 5.75))
    n = tower["north"]
    B.arch(n[0], n[1], 0.5, 1.7, 0.55, 3.35, mat="accent", keystone=True)
    B.rect(n[0], n[1], 0.5, 0.08, 0.55, 3.1, mat="trim", trim=False, mullions=0)
    B.disc(n[0], n[1], 0.5, 0.55, 4.15, mat="accent", ring=True)  # iron bell / roundel above door
    B.steps(n[0], n[1], 0.5, w=2.2, top=0.55, n=3)
    B.rect(tower["west"][0], tower["west"][1], 0.5, 0.8, 2.0, 3.6, mullions=0)
    B.rect(tower["east"][0], tower["east"][1], 0.5, 0.8, 2.0, 3.6, mullions=0)
    B.rect(n[0], n[1], 0.82, 0.55, 1.5, 2.1, mat="trim", trim=False, mullions=0)  # plaques
    # east blank wall: PVC chimney pipe + meter (text), basement door south-east
    B.c = tuple(T(0.4, -0.8))
    e = nave["east"]; cc = T(6.45, -0.8); B.column(cc[0], cc[1], 0, 5.2, r=0.09, mat="trim")
    B.rect(e[0], e[1], 0.72, 0.5, 1.2, 1.9, mat="accent", trim=False, mullions=0)
    s = nave["south"]; B.door(s[0], s[1], (5.6 + 5.3) / 11.5, w=0.9, h0=0.05, h1=1.9, transom=False)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "United Methodist Episcopal Church", GERS, B,
      [0.66, 0.55, 0.42, 1], [0.42, 0.28, 0.22, 1], [0.16, 0.20, 0.24, 1], EAVE, 11.59,
      "Manual bespoke from S7 + Text-PDF embedded photos pp.27-29 viewed (Photos PDF is NPS not-digitized placeholder). Rough-cut sandstone nave 11.5x9.2m eave 4.6 ridge 7.8, NW bell tower 3.9sq, flared pyramidal shingle roof, vented bell stage, cross 11.59m, pointed-arch windows, diamond gable vent, blank east wall. Overture height 2.62m rejected. No generator, no photo textures.",
      texture="stone")
