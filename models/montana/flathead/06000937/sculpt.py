#!/usr/bin/env python3
"""MANUAL bespoke: Bruyer Granary (06000937), 1909, Kalispell.
Photos PDF is NPS not-digitized placeholder (viewed p.1); Text PDF has no
building photo (family photos + 2004 aerial p.14 viewed). Sculpted from
Section 7 text + aerial + Overture square footprint 10.9x11.1m (OSM).
Evidence: tall two-story square, stacked 2x4, concrete foundation,
pyramidal cedar-shake roof pierced by large pyramid-roofed square cupola,
wide boxed eaves, cupola 6/6 window centered each side, cream horizontal
siding, belt course between stories, green trim (frieze/cornice/eaves,
window/door trim, corner boards w/ stepped caps), large cross-braced
vertical-plank sliding doors E+W (west faces Whitefish Stage Rd = principal
facade), centered 5-panel pedestrian doors N+S, 6/6 window S east of door
and E south of sliding door, 'A.D. 1909' frieze N+W (plaque only, no text
geometry). Heights estimated from tall 2-story proportion: eave 7.8m,
cupola cap 13.5m; manifest area-default 5.0/9.8m rejected as too squat
for 'tall' granary + large cupola (flagged).
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'c5d43719-d47c-4e6c-9a90-d873b12a6955','version':1,
  'outline':[[-114.307259,48.228111],[-114.307112,48.228111],[-114.307112,48.228211],[-114.307259,48.228211],[-114.307259,48.228111]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "06000937", "c5d43719-d47c-4e6c-9a90-d873b12a6955"
EAVE, ROOF_TOP, CUP_EAVE, TOTAL = 7.8, 10.8, 12.1, 13.5
def build():
    pts, b = footprint(GERS); B = Builder(pts)
    x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts)
    y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts)
    # faces: S y0, E x1, N y1, W x0 (principal, road)
    faces = {"S": ([x0, y0], [x1, y0]), "E": ([x1, y0], [x1, y1]),
             "N": ([x1, y1], [x0, y1]), "W": ([x0, y1], [x0, y0])}
    for a, bb in faces.values():
        B.wall(a, bb, EAVE, "wall", 0, 0)
        B.strip(a, bb, 0, 0.55, "trim", 0.07)          # concrete foundation
        B.strip(a, bb, 3.85, 4.08, "accent", 0.10)     # green belt course
        B.strip(a, bb, 7.35, 7.8, "accent", 0.10)      # green frieze/cornice
    # green corner boards with stepped caps
    for cx, cy in [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]:
        B.box("accent", cx-0.16, cx+0.16, cy-0.16, cy+0.16, 0.5, 3.85)
        B.box("accent", cx-0.24, cx+0.24, cy-0.24, cy+0.24, 3.85, 4.15)
        B.box("accent", cx-0.16, cx+0.16, cy-0.16, cy+0.16, 4.15, 7.35)
    # pyramidal main roof, wide boxed eaves (hip inset = half width -> pyramid)
    B.hip(x0, x1, y0, y1, EAVE, ROOF_TOP, (x1-x0)/2+0.55, mat="roof", over=0.55)
    B.box("accent", x0-0.55, x1+0.55, y0-0.55, y1+0.55, EAVE-0.18, EAVE+0.02)
    # large square cupola, cream, green trim, 6/6 window each side
    c = 1.65
    cup = {"S": ([-c, -c], [c, -c]), "E": ([c, -c], [c, c]),
           "N": ([c, c], [-c, c]), "W": ([-c, c], [-c, -c])}
    for a, bb in cup.values():
        B.wall(a, bb, CUP_EAVE, "wall", ROOF_TOP-0.7, 0)
        B.strip(a, bb, CUP_EAVE-0.32, CUP_EAVE, "accent", 0.08)
        B.rect(a, bb, 0.5, 0.95, 10.65, 11.85, mullions=2)
    B.hip(-c, c, -c, c, CUP_EAVE, TOTAL, c+0.4, mat="roof", over=0.4)
    B.box("accent", -c-0.4, c+0.4, -c-0.4, c+0.4, CUP_EAVE-0.15, CUP_EAVE+0.02)
    # sliding wagon doors E + W: cream vertical plank, green frame, X brace
    def sliding(face):
        a, bb = faces[face]
        B.poly(a, bb, 0.5, 3.6, [(-.5, 0.45), (.5, 0.45), (.5, 3.55), (-.5, 3.55)], "accent", 0.06)
        B.poly(a, bb, 0.5, 3.3, [(-.5, 0.55), (.5, 0.55), (.5, 3.45), (-.5, 3.45)], "trim", 0.09)
        for i in range(7):  # vertical planks
            t = 0.5 + (i-3)*0.42/10.9
            B.poly(a, bb, t, 0.05, [(-.5, 0.55), (.5, 0.55), (.5, 3.45), (-.5, 3.45)], "accent", 0.11)
        for s in (1, -1):  # cross braces as diagonal strips in elevation
            o = [(-0.48*s, 0.65), (-0.38*s, 0.55), (0.48*s, 3.35), (0.38*s, 3.45)]
            B.poly(a, bb, 0.5, 3.3, o, "accent", 0.12)
        B.poly(a, bb, 0.5, 3.3, [(-.5, 1.92), (.5, 1.92), (.5, 2.08), (-.5, 2.08)], "accent", 0.12)
    sliding("W"); sliding("E")
    # pedestrian doors N + S centered, molded cap; windows per text
    for face in ("N", "S"):
        a, bb = faces[face]
        B.door(a, bb, 0.5, w=1.05, h0=0.5, h1=2.75, transom=False)
        B.poly(a, bb, 0.5, 1.5, [(-.5, 2.85), (.5, 2.85), (.5, 3.05), (-.5, 3.05)], "accent", 0.10)
    a, bb = faces["S"]; B.rect(a, bb, 0.72, 0.95, 1.35, 2.75, mullions=2)   # E of S door
    a, bb = faces["E"]; B.rect(a, bb, 0.22, 0.95, 1.35, 2.75, mullions=2)   # S side of E elev
    # 'A.D. 1909' frieze plaque N + W (lettering not modeled)
    for face in ("N", "W"):
        a, bb = faces[face]
        B.poly(a, bb, 0.5, 2.4, [(-.5, 7.42), (.5, 7.42), (.5, 7.73), (-.5, 7.73)], "trim", 0.13)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Bruyer Granary", GERS, B,
        [0.96, 0.92, 0.80, 1], [0.42, 0.34, 0.26, 1], [0.16, 0.38, 0.24, 1],
        EAVE, TOTAL,
        "Manual bespoke from S7 text; Photos PDF NPS not-digitized placeholder, no building photo in Text PDF (aerial only). Cream siding, green trim, pyramidal shake roof, large pyramid cupola, belt course, cross-braced sliding doors E/W, pedestrian doors N/S. Eave 7.8m/total 13.5m estimated tall-granary proportion (manifest defaults rejected, flagged). No generator, no photo textures.",
        texture="clapboard")
