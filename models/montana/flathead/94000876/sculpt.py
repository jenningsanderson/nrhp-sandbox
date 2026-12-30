#!/usr/bin/env python3
"""MANUAL bespoke: City Water Department (94000876), Kalispell, 1927.
Read S7 + Photos pp.1,3,5,7,9,11 (captions 2,4,6,8,10,12: E detail, E,
NE, N, W, W alley).
Evidence: 1-story Georgian Revival red brick + white concrete, architect
Fred Brinkman; round-arched windows w/ fanlights+sidelights, arched
balustrade (5 openings, photo) over projecting entry, pilasters with
Corinthian capitals flanking doorway, bracketed concrete cornice, concrete
name plate above (modeled BLANK, no lettering), white concrete basement
below first-floor windows, front finish brick, rear wing local pink/orange
brick (same wall material in glTF palette - color split noted as gap),
ribbon of 4 arched windows on north of front block + 1 large arch near
front corner (photos pp.5,7), rear wing north small rectangular windows,
west rear garage door + awnings (p.9), roof ventilators, asphalt flat roof
behind parapet, designed for future 2nd story. Depth 85ft=25.9m from text
(width OCR-garbled; front width taken from footprint segment, below).
FOOTPRINT FLAG (MAJOR): Overture/OSM polygon is a merged 46x73m complex
incl. adjoining City Hall/public-works buildings. The 13.31m ENE-facing
segment (16.05,-4.64)-(12.62,8.21) is taken as this building's First Ave E
frontage; model is 13.31 x 25.9m extending WSW from it, rest of polygon
left empty. Heights by photo proportion: cornice 5.65m, parapet/nameplate
6.4m, rear wing parapet 5.7m; Overture ML 5.30m is a complex-wide mean.
Local u=south->north along front, v=east->west depth.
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
 {'gersId':'7f756414-070e-49a8-8348-7e31ae20dcdc','version':2,
  'outline':[[-114.3114433,48.1956639],[-114.3117347,48.1956125],[-114.3115916,48.1952525],[-114.3114753,48.195273],[-114.3114139,48.1951186],[-114.3111091,48.1951725],[-114.3111907,48.1953777],[-114.3111986,48.1953764],[-114.3112091,48.1954028],[-114.3112553,48.1955191],[-114.3112806,48.1955826],[-114.3113036,48.1956405],[-114.3113602,48.1957829],[-114.3114923,48.1957596],[-114.3114865,48.195745],[-114.3116847,48.19571],[-114.3116577,48.195642],[-114.3114492,48.1956789],[-114.3114433,48.1956639]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "94000876", "7f756414-070e-49a8-8348-7e31ae20dcdc"
EU = (-0.258, 0.966); EV = (-0.966, -0.258); ORIGIN = (16.05, -4.64)
def T(u, v): return [ORIGIN[0] + u * EU[0] + v * EV[0], ORIGIN[1] + u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
CORNICE, PARAPET = 5.65, 6.4
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = tuple(T(6.65, 12.95))  # building centre, NOT merged-complex centroid (flips N/S offsets)
    W, FB, D = 13.31, 12.5, 25.9
    front = S(0, 0, W, 0)
    B.wall(front[0], front[1], PARAPET, "wall")
    B.strip(front[0], front[1], 0, 0.85, "trim", 0.07)          # white concrete basement
    # north + south walls: front block taller, rear wing lower
    for u_side, flip in ((W, False), (0, True)):
        for (v0, v1, h) in [(0, FB, PARAPET), (FB, D, 5.7)]:
            seg = S(u_side, v1, u_side, v0) if flip else S(u_side, v0, u_side, v1)
            B.wall(seg[0], seg[1], h, "wall")
            if v0 == 0:
                B.strip(seg[0], seg[1], 0, 0.85, "trim", 0.07)
            B.strip(seg[0], seg[1], h - 0.22, h, "trim" if v0 == 0 else "wall", 0.13)
    rear = S(W, D, 0, D); B.wall(rear[0], rear[1], 5.7, "wall")
    # flat roofs behind parapets
    for (v0, v1, h) in [(0, FB, 5.95), (FB, D, 5.32)]:
        a, bb, c, d = T(0, v0), T(W, v0), T(W, v1), T(0, v1)
        g.quad("roof", P(a, h), P(bb, h), P(c, h), P(d, h), u=5, v=5, normal=[0, 1, 0])
    # bracketed concrete cornice around front block (front+north+south) + brackets
    for seg, length in [(front, W), (S(W, 0, W, FB), FB), (S(0, FB, 0, 0), FB)]:
        B.strip(seg[0], seg[1], 5.12, 5.38, "trim", 0.16)
        B.strip(seg[0], seg[1], 5.38, CORNICE, "trim", 0.28)
        n = int(length / 0.62)
        for i in range(n):
            B.rect(seg[0], seg[1], (i + 0.5) / n, 0.2, 4.82, 5.14,
                   mat="trim", trim=False, mullions=0)
    def at(u): return u / W
    # blank concrete name plate above cornice, center front
    B.rect(front[0], front[1], 0.5, 8.2, 5.78, 6.28, mat="trim", trim=False, mullions=0)
    # projecting entry: pilasters w/ capitals, arched door+fanlight, balustrade above
    for u in (5.35, 7.96):
        B.rect(front[0], front[1], at(u), 0.62, 0.25, 3.62, mat="trim", trim=False, mullions=0)
        B.rect(front[0], front[1], at(u), 0.85, 3.32, 3.66, mat="trim", trim=False, mullions=0)
        B.rect(front[0], front[1], at(u), 0.8, 0.25, 0.62, mat="trim", trim=False, mullions=0)
    B.arch(front[0], front[1], 0.5, 1.65, 0.25, 3.55)            # door + fanlight arch
    B.rect(front[0], front[1], 0.5, 3.35, 3.68, 4.82, mat="trim", trim=False, mullions=0)
    for i in range(5):                                            # balustrade arched openings
        B.arch(front[0], front[1], at(6.65 + (i - 2) * 0.58), 0.4, 3.95, 4.62)
    B.steps(front[0], front[1], 0.5, w=2.2, top=0.25, n=2)
    # front round-arched windows w/ sidelights
    for u in (2.85, 10.46):
        B.arch(front[0], front[1], at(u), 2.05, 1.0, 4.38)
        for du in (-0.62, 0.62):
            B.rect(front[0], front[1], at(u + du), 0.09, 1.05, 3.7,
                   mat="trim", trim=False, mullions=0)
        B.rect(front[0], front[1], at(u), 1.9, 3.62, 3.74, mat="trim", trim=False, mullions=0)
    # north: large arch near front + ribbon of 4 arches (front block)
    north = S(W, 0, W, D)
    def atv(v): return v / D
    B.arch(north[0], north[1], atv(2.7), 1.9, 1.0, 4.3)
    for v in (5.6, 7.45, 9.3, 11.15):
        B.arch(north[0], north[1], atv(v), 1.3, 1.55, 3.95)
    B.rect(north[0], north[1], atv(8.38), 7.6, 1.32, 1.5, mat="trim", trim=False, mullions=0)
    # rear wing north: larger pair + small rectangular windows (photo p.7)
    B.rect(north[0], north[1], atv(14.2), 1.9, 1.5, 3.1, mullions=1)
    for v in (17.2, 19.6, 21.8, 23.9):
        B.rect(north[0], north[1], atv(v), 0.95, 1.9, 3.2, mullions=0)
    # south: arched window front block, small windows + later door (text)
    south = S(0, D, 0, 0)
    def ats(v): return 1 - v / D
    B.arch(south[0], south[1], ats(3.2), 1.7, 1.1, 4.1)
    for v in (8.5, 16.5, 21.5):
        B.rect(south[0], south[1], ats(v), 1.0, 1.7, 3.2, mullions=0)
    B.door(south[0], south[1], ats(6.0), w=1.05, h0=0.2, h1=2.5, transom=False)
    # west rear: garage door + awnings + window/door (photo p.9)
    def atr(u): return (W - u) / W
    B.rect(rear[0], rear[1], atr(6.6), 3.1, 0.15, 2.95, mat="accent", mullions=1)
    B.rect(rear[0], rear[1], atr(2.6), 1.15, 1.6, 3.0, mullions=0)
    B.door(rear[0], rear[1], atr(10.6), w=1.05, h0=0.15, h1=2.45, transom=False)
    for u, wdt, h in [(6.6, 3.5, 3.25), (2.6, 1.5, 3.3)]:
        seg = S(u - wdt / 2, D + 0.85, u + wdt / 2, D + 0.85)
        B.roof_quad("roof", (seg[0], h - 0.32), (seg[1], h - 0.32),
                    (T(u + wdt / 2, D), h), (T(u - wdt / 2, D), h))
    # roof ventilators (text: large roof ventilators)
    for (u, v, h) in [(6.6, 6.0, 5.95), (6.6, 19.0, 5.32)]:
        c = T(u, v)
        g.cylinder("trim", [c[0], h, -c[1]], 0.42, 0.75, segments=12)
        g.cone("roof", [c[0], h + 0.75, -c[1]], 0.58, 0.42, segments=12)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "City Water Department", GERS, B,
        [0.52, 0.30, 0.24, 1], [0.32, 0.31, 0.30, 1], [0.14, 0.17, 0.20, 1],
        CORNICE, PARAPET,
        "Manual bespoke from S7+Photos pp.1,3,5,7,9,11 viewed. Georgian Revival red brick/white concrete, bracketed cornice 5.65m, parapet+blank name plate 6.4m by photo proportion, arched entry balustrade+pilasters, arched windows, north ribbon, rear wing, garage rear. Merged-complex footprint flagged; model 13.31x25.9m on ENE frontage segment. No generator, no photo textures.",
        texture="brick")
