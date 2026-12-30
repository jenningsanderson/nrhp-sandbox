#!/usr/bin/env python3
"""MANUAL bespoke: Hotel Norden (94000892), 24 First Ave W, Kalispell, 1903.
Read nomination text (Sec.7 + continuation) and Photos PDF pp.1,3,5,7,9,11
(captions pp.2,4,6,8,10,12), cache-first. NOT the generic generator.
Evidence: two-story brick commercial; front part flat roof, long rear brick
wing gabled roof, small hipped dormers N+S of rear wing (metal roofs, wood
shingle siding), rear gable end wood shingles, two wooden exterior stairways
at rear, one-story brick addition on south of rear wing adjoining front wing
(1910-27), front divided into three vertical bays, 3-1-3 upper fenestration
wooden 1/1 double-hung, brick pilasters separate bays, cornice corbeled
brick, historic two large fabric awnings, street level remodeled/infilled,
painted HOTEL NORDEN sign on north side. Photos: front faces ENE (p.5),
north sign wall + rear wing extending WSW (p.1), stepped parapet on south
side (p.3), rear gable + switchback exterior stairs (pp.7,9), sign (p.11).
Footprint (OSM via Overture, in u=ENE 14deg / v=NNW coords): L-shape
u[-20.4,15.9] v[-8.5,7.0] with SW notch; decomposed as front block
u[3.2,15.9] full width, rear gabled wing u[-20.4,3.2] v[-1.5,6.9], and the
one-story south addition u[-7.9,3.2] v[-8.5,-1.5] filling the rest.
HEIGHT FLAG: Overture num_floors=1 gives manifest 3.2m, impossible for the
two-story front in photos; parapet 7.5m / rear ridge 8.7m set by photo
proportion against the 15.5m front width. Sign lettering/awning fabric not
modeled (dark sign panel + awning geometry only, no photo textures).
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
 {'gersId':'96e86cf8-b3e4-4f03-95d8-db50e063e72c','version':1,
  'outline':[[-114.3155942,48.1977413],[-114.3152833,48.1977943],[-114.3153352,48.1979298],[-114.3158085,48.1978491],[-114.3157802,48.1977755],[-114.3156179,48.1978032],[-114.3155942,48.1977413]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "94000892", "96e86cf8-b3e4-4f03-95d8-db50e063e72c"
TH = math.radians(14)
EU = (math.cos(TH), math.sin(TH)); EV = (-math.sin(TH), math.cos(TH))
def T(u, v): return [u * EU[0] + v * EV[0], u * EU[1] + v * EV[1]]
PARAPET, RIDGE = 7.5, 8.7

def build():
    pts, _b = footprint(GERS)
    B = Builder(pts); g = B.g
    def center(u, v): B.c = tuple(T(u, v))
    def seg(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    def uvbox(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0 + u1) / 2, (v0 + v1) / 2)
        g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [u1 - u0, h1 - h0, v1 - v0], yaw=-TH)
    def walls(u0, u1, v0, v1, h, mat="wall"):
        center((u0 + u1) / 2, (v0 + v1) / 2)
        for s in [seg(u0, v0, u1, v0), seg(u1, v0, u1, v1),
                  seg(u1, v1, u0, v1), seg(u0, v1, u0, v0)]:
            B.wall(s[0], s[1], h, mat)
    def flat_roof(u0, u1, v0, v1, h, mat="roof"):
        g.quad(mat, P(T(u0, v0), h), P(T(u1, v0), h), P(T(u1, v1), h),
               P(T(u0, v1), h), u=6, v=4, normal=[0, 1, 0])

    # ---- front block: flat roof behind parapet, 3-bay front (ENE) ----
    walls(3.2, 15.9, -8.5, 7.0, PARAPET)
    flat_roof(3.4, 15.7, -8.3, 6.8, 7.12)
    center(9.5, -0.75)
    front = seg(15.9, -8.5, 15.9, 7.0)
    def tf(v): return (v + 8.5) / 15.5
    # corbeled brick cornice: stepped strips + dentil row, front/north/south
    for s in [front, seg(15.9, 7.0, 3.2, 7.0), seg(3.2, -8.5, 15.9, -8.5)]:
        for h0, h1, off in [(6.85, 7.08, 0.14), (7.08, 7.32, 0.26), (7.32, PARAPET, 0.18)]:
            B.strip(s[0], s[1], h0, h1, "wall", off)
    for i in range(36):
        B.rect(front[0], front[1], (i + 0.5) / 36, 0.22, 7.08, 7.32,
               mat="wall", trim=False, mullions=0)
    B.strip(front[0], front[1], 0, 0.45, "trim", 0.06)          # base
    B.strip(front[0], front[1], 3.95, 4.18, "accent", 0.10)     # sign/frieze band
    # dark pilasters separating the three bays (photos pp.1,3,5)
    for v in (-7.9, -2.6, 2.6, 6.55):
        B.rect(front[0], front[1], tf(v), 0.72, 0.45, 6.85,
               mat="accent", trim=False, mullions=0)
    # upper 3-1-3 fenestration, 1/1 double-hung
    for v in (-6.6, -5.25, -3.9, 0.0, 3.85, 4.95, 6.0):
        B.rect(front[0], front[1], tf(v), 0.75, 4.35, 6.65, mullions=0)
    # ground storefronts (remodeled/infilled): plate glass + transom, awnings
    for vc in (-5.25, 4.6):
        B.rect(front[0], front[1], tf(vc), 3.7, 0.55, 3.35, mullions=2)
        B.rect(front[0], front[1], tf(vc), 3.7, 3.22, 3.78, mat="trim",
               trim=False, mullions=3)
        # fabric awning: sloped quad out from wall
        a, b = T(15.95, vc - 2.1), T(15.95, vc + 2.1)
        a2, b2 = T(17.15, vc - 2.1), T(17.15, vc + 2.1)
        g.quad("accent", P(a, 4.05), P(b, 4.05), P(b2, 3.55), P(a2, 3.55), u=3, v=1)
    B.door(front[0], front[1], tf(0), w=1.9, h0=0.12, h1=3.15, double=True)
    B.steps(front[0], front[1], tf(0), w=2.4, top=0.24, n=2)
    B.door(front[0], front[1], tf(-3.35), w=1.0, h0=0.12, h1=2.9)
    # north side of front block: painted sign panel (lettering not modeled)
    north = seg(15.9, 7.0, 3.2, 7.0)
    def tn(u): return (15.9 - u) / 12.7
    B.poly(north[0], north[1], tn(10.6), 8.6,
           [(-.5, 3.55), (.5, 3.55), (.5, 6.75), (-.5, 6.75)], "trim", 0.06)
    for h in (4.35, 5.15, 5.95):  # painted sign text lines, abstracted
        B.poly(north[0], north[1], tn(10.6), 7.6,
               [(-.5, h), (.5, h), (.5, h + 0.22), (-.5, h + 0.22)], "accent", 0.085)
    for u in (13.5, 8.0):
        B.rect(north[0], north[1], tn(u), 0.95, 1.0, 2.7, mullions=0)
    B.door(north[0], north[1], tn(4.6), w=1.05, h0=0.12, h1=2.85)
    # south side of front block: stepped parapet (p.3), sparse windows
    south = seg(3.2, -8.5, 15.9, -8.5)
    def ts(u): return (u - 3.2) / 12.7
    uvbox("wall", 11.8, 15.9, -8.62, -8.28, 7.0, PARAPET)
    uvbox("wall", 7.6, 11.8, -8.62, -8.28, 7.0, 7.28)
    for u in (6.0, 10.0, 13.8):
        B.rect(south[0], south[1], ts(u), 0.95, 4.5, 6.5, mullions=0)
    B.rect(south[0], south[1], ts(13.8), 2.6, 0.7, 3.1, mullions=1)
    B.door(south[0], south[1], ts(9.0), w=1.05, h0=0.12, h1=2.9)

    # ---- rear gabled wing (WSW), eave 6.1, ridge along u ----
    walls(-20.4, 3.2, -1.5, 6.9, 6.1)
    center(-8.6, 2.7)
    # gable roof with overhang; west gable triangle wood shingles (trim)
    B.roof_quad("roof", (T(-20.75, 7.25), 6.1), (T(3.2, 7.25), 6.1),
                (T(3.2, 2.7), RIDGE), (T(-20.75, 2.7), RIDGE))
    B.roof_quad("roof", (T(3.2, -1.85), 6.1), (T(-20.75, -1.85), 6.1),
                (T(-20.75, 2.7), RIDGE), (T(3.2, 2.7), RIDGE))
    g.triangle("trim", P(T(-20.4, -1.5), 6.1), P(T(-20.4, 6.9), 6.1),
               P(T(-20.4, 2.7), RIDGE))
    # hipped dormers N+S (wood-shingle cheeks = trim, metal cap = roof)
    def dormer(uc, side):  # side +1 north face v=6.9, -1 south face v=-1.5
        vf = 6.9 if side > 0 else -1.5
        vb = vf - side * 1.7
        s = seg(uc - 0.8, vf, uc + 0.8, vf) if side > 0 else seg(uc + 0.8, vf, uc - 0.8, vf)
        B.wall(s[0], s[1], 6.95, "trim", 4.95, 0.02)
        B.rect(s[0], s[1], 0.5, 0.95, 5.2, 6.7, mullions=0)
        for uu in (uc - 0.8, uc + 0.8):  # cheeks
            g.triangle("trim", P(T(uu, vf), 4.95), P(T(uu, vb), 7.0), P(T(uu, vf), 6.95))
        B.roof_quad("roof", (T(uc - 0.95, vf + side * 0.15), 7.0),
                    (T(uc + 0.95, vf + side * 0.15), 7.0),
                    (T(uc + 0.5, vb), 7.7), (T(uc - 0.5, vb), 7.7))
    for uc in (-14.5, -6.5): dormer(uc, +1)
    for uc in (-15.5, -7.5): dormer(uc, -1)
    # rear wing windows: north row of small upper windows (pp.1,9), south row
    rn = seg(3.2, 6.9, -20.4, 6.9)
    def trn(u): return (3.2 - u) / 23.6
    for u in (-17, -13.5, -10, -6.5, -3, 0.5):
        B.rect(rn[0], rn[1], trn(u), 0.9, 3.95, 5.55, mullions=0)
    for u in (-15, -9, -3):
        B.rect(rn[0], rn[1], trn(u), 0.95, 1.0, 2.75, mullions=0)
    rs = seg(-20.4, -1.5, 3.2, -1.5)
    def trs(u): return (u + 20.4) / 23.6
    for u in (-17, -13, -9, -5, -1):
        B.rect(rs[0], rs[1], trs(u), 0.9, 4.05, 5.6, mullions=0)
    for u in (-18, -14, -10.5):  # ground south, west of the addition
        B.rect(rs[0], rs[1], trs(u), 0.95, 1.0, 2.75, mullions=0)
    # west rear gable: upper door to stair landing, ground + attic windows
    west = seg(-20.4, 6.9, -20.4, -1.5)
    def tw(v): return (6.9 - v) / 8.4
    B.door(west[0], west[1], tw(2.7), w=1.1, h0=3.45, h1=5.65, transom=False)
    B.rect(west[0], west[1], tw(0.6), 0.95, 1.0, 2.75, mullions=0)
    B.rect(west[0], west[1], tw(2.7), 0.8, 6.65, 7.65, mullions=0)
    # two wooden exterior stairways (pp.7,9): landing + switchback flights
    uvbox("accent", -21.7, -20.4, 1.1, 4.3, 3.28, 3.45)          # landing
    uvbox("accent", -21.7, -21.55, 1.1, 4.3, 4.25, 4.38)         # landing rail
    for i in range(11):  # flight down southward along west face
        v = 0.95 - i * 0.34; h = 3.28 - i * 0.30
        uvbox("accent", -21.55, -20.5, v - 0.34, v, h - 0.16, h)
    for i in range(11):  # second flight along south face rising east
        u = -20.2 + i * 0.42; h = 0.35 + i * 0.30
        uvbox("accent", u, u + 0.42, -2.75, -1.65, h - 0.16, h)
    uvbox("accent", -15.6, -14.4, -2.75, -1.65, 3.55, 3.72)      # upper landing S
    B.door(rs[0], rs[1], trs(-15.0), w=1.05, h0=3.72, h1=5.75, transom=False)
    # large brick chimney near rear of north slope (pp.1,9)
    uvbox("wall", -18.0, -17.1, 3.8, 4.7, 6.8, 9.55)
    uvbox("trim", -18.12, -16.98, 3.68, 4.82, 9.42, 9.58)

    # ---- one-story brick south addition (1910-27) ----
    walls(-7.9, 3.2, -8.5, -1.5, 3.4)
    flat_roof(-8.05, 3.35, -8.65, -1.35, 3.48)
    center(-2.35, -5.0)
    asouth = seg(-7.9, -8.5, 3.2, -8.5)
    def tas(u): return (u + 7.9) / 11.1
    for u in (-5.2, -1.2, 2.0):
        B.rect(asouth[0], asouth[1], tas(u), 1.15, 1.0, 2.65, mullions=0)
    awest = seg(-7.9, -1.5, -7.9, -8.5)
    B.door(awest[0], awest[1], 0.5, w=1.05, h0=0.12, h1=2.7, transom=False)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Hotel Norden", GERS, B,
                [0.68, 0.55, 0.44, 1], [0.38, 0.36, 0.34, 1], [0.16, 0.20, 0.22, 1],
                PARAPET, RIDGE,
                "Manual bespoke from nomination text + Photos pp.1,3,5,7,9,11 viewed. "
                "Two-story brick, flat-roof front block 3 bays 3-1-3 with pilasters, "
                "corbeled cornice, awnings, painted-sign panel on north wall (lettering "
                "abstracted); long rear gabled wing with hipped dormers, wood-shingle "
                "rear gable, exterior stairways, chimney; one-story south addition. "
                "Parapet 7.5m/ridge 8.7m by photo proportion; Overture 1-floor 3.2m "
                "rejected (flagged). No generator, no photo textures.",
                texture="brick")
