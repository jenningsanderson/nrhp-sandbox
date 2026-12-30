#!/usr/bin/env python3
"""MANUAL bespoke: Parmly Billings Memorial Library (72000740), 1901, C.S. Haire.
TEXT-ONLY: Photos PDF is NPS not-yet-digitized placeholder (22151B); nomination
text PDF (6pp) has no photos. Read full text. Evidence: two-story Romanesque,
"massive walls of rubble faced square sandstone", "steep roof, turrets",
"Two turrets frame the staircase that leads to the central floor. One turret
is four stories, the fourth story being an open level encircled by a
colonade of seven corinthian columns. The other turret is three stories high
and lacks the open colonade." Present roof asphalt shingle, original red
Spanish tile. Cruciform reading room; east wing 1910, west wing 1936, both
Haire, in style.
Footprint (OSM, detailed): long block NE-SW; NW facade (Montana Ave side)
with two round turrets protruding NW, narrower east (NE) wing offset NW,
main/west block SW. Local u=NE along long axis, v=NW. Turret centres from
footprint bumps u~5.6/-3.5, v~7.7. Which turret is taller is NOT in text:
NE turret modeled as 4-story colonnade turret, flagged provisional.
Window counts/placement and turret cap form are inferred Romanesque
(inference labeled in REVIEW); no photo to verify. Eave 8.2m = Overture
height; steep ridge 12.6m, colonnade turret cap 16.2m by story proportion.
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
 {'gersId':'d1249c92-bacd-4642-8eab-76fec53df4c8','version':2,
  'outline':[[-108.505359,45.7806909],[-108.5054359,45.7807634],[-108.5055739,45.7806922],[-108.5055868,45.7807045],[-108.5055733,45.7807115],[-108.5055724,45.7807204],[-108.5055745,45.7807275],[-108.5055836,45.7807346],[-108.5055968,45.780736],[-108.505609,45.7807325],[-108.5056151,45.7807261],[-108.5056182,45.7807183],[-108.5056137,45.7807123],[-108.5056438,45.780697],[-108.5056733,45.7806814],[-108.5056802,45.7806878],[-108.5056964,45.7806878],[-108.5057096,45.7806835],[-108.5057147,45.7806729],[-108.5057107,45.7806644],[-108.5057015,45.7806602],[-108.5056883,45.780658],[-108.5056771,45.7806465],[-108.505812,45.780583],[-108.5057119,45.7804796],[-108.5054643,45.7805962],[-108.5054798,45.7806122],[-108.5054698,45.7806169],[-108.5054678,45.7806233],[-108.5054708,45.7806332],[-108.505359,45.7806909]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "72000740", "d1249c92-bacd-4642-8eab-76fec53df4c8"
EU = (0.831, 0.556); EV = (-0.556, 0.831)   # u NE, v NW
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE = 8.2

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def block(u0, u1, v0, v1, h1, h0=0.0, mat="wall"):
        B.c = T((u0+u1)/2, (v0+v1)/2)
        for seg in [S(u0, v1, u1, v1), S(u1, v1, u1, v0), S(u1, v0, u0, v0), S(u0, v0, u0, v1)]:
            B.wall(seg[0], seg[1], h1, mat, h0, 0)
            B.strip(seg[0], seg[1], 0, 0.7, "trim", 0.07)          # stone base
            B.strip(seg[0], seg[1], 4.35, 4.6, "trim", 0.09)       # string course
            B.strip(seg[0], seg[1], h1-0.45, h1-0.12, "wall", 0.16)  # corbel eave
    def gable_roof(u0, u1, v0, v1, eave, top):
        vm = (v0+v1)/2; ov = 0.35
        B.roof_quad("roof", (T(u0-ov, v1+ov), eave), (T(u1+ov, v1+ov), eave),
                    (T(u1+ov, vm), top), (T(u0-ov, vm), top))
        B.roof_quad("roof", (T(u1+ov, v0-ov), eave), (T(u0-ov, v0-ov), eave),
                    (T(u0-ov, vm), top), (T(u1+ov, vm), top))
        for u in (u0, u1):  # sandstone gable triangles
            g.triangle("wall", P(T(u, v0), eave), P(T(u, v1), eave), P(T(u, vm), top))
    # main + west block, east wing (narrower, offset NW per footprint)
    block(-16.6, 6.8, -8.2, 5.5, EAVE)
    gable_roof(-16.6, 6.8, -8.2, 5.5, EAVE, 12.6)
    block(6.8, 18.9, -3.9, 6.0, 7.5)
    gable_roof(6.8, 18.9, -3.9, 6.0, 7.5, 10.9)
    # turrets framing entrance staircase on NW facade
    def turret(u, v, r, shaft_top, colonnade):
        c = T(u, v)
        g.cylinder("wall", [c[0], 0, -c[1]], r, shaft_top, segments=20)
        for h in (0.7, 4.35):  # string rings
            g.cylinder("trim", [c[0], h, -c[1]], r+0.09, 0.25, segments=20)
        # arched windows facing NW / NE / SW on two levels
        B.c = c
        for ang_deg in (125, 90, 55):  # plan angle of outward dir (deg, x east)
            a = math.radians(ang_deg)
            d = (math.cos(a), math.sin(a)); tang = (-d[1], d[0])
            p0 = [c[0]+d[0]*r-tang[0]*0.8, c[1]+d[1]*r-tang[1]*0.8]
            p1 = [c[0]+d[0]*r+tang[0]*0.8, c[1]+d[1]*r+tang[1]*0.8]
            for h0, h1 in [(1.6, 3.9), (5.2, 7.5)]:
                if h1 < shaft_top: B.arch(p0, p1, 0.5, 0.85, h0, h1)
        if colonnade:
            g.cylinder("trim", [c[0], shaft_top, -c[1]], r+0.25, 0.35, segments=20)
            for i in range(7):  # seven Corinthian columns (text)
                a = 2*math.pi*i/7 + 0.4
                x, y = c[0]+(r-0.25)*math.cos(a), c[1]+(r-0.25)*math.sin(a)
                B.column(x, y, shaft_top+0.35, shaft_top+2.5, r=0.17)
            g.cylinder("wall", [c[0], shaft_top+2.5, -c[1]], r+0.2, 0.45, segments=20)
            g.cone("roof", [c[0], shaft_top+2.95, -c[1]], r+0.45, 2.3, segments=20)
            return shaft_top + 5.25
        g.cylinder("trim", [c[0], shaft_top, -c[1]], r+0.18, 0.35, segments=20)
        g.cone("roof", [c[0], shaft_top+0.35, -c[1]], r+0.4, 2.9, segments=20)
        return shaft_top + 3.25
    total = turret(5.6, 7.6, 2.7, 11.0, True)    # 4-story, provisional identity
    turret(-3.5, 7.8, 2.5, 10.1, False)          # 3-story
    # NW facade: entrance between turrets, raised, broad stair
    B.c = T(-5, -1.3)
    nw = S(-16.6, 5.5, 6.8, 5.5)
    def at(u): return (u+16.6)/23.4
    B.door(nw[0], nw[1], at(1.0), w=2.0, h0=1.5, h1=4.1, double=True, transom=True)
    B.arch(nw[0], nw[1], at(1.0), 2.6, 4.9, 7.6)  # great arch over entrance
    B.steps(nw[0], nw[1], at(1.0), w=3.4, top=1.5, n=6)
    for u in (-14.5, -11.5, -8.5, -6.8, 3.4):
        B.arch(nw[0], nw[1], at(u), 1.25, 1.7, 4.0)
        B.arch(nw[0], nw[1], at(u), 1.25, 5.2, 7.5)
    # SE facade (rear, inferred bays)
    se = S(6.8, -8.2, -16.6, -8.2)
    for i in range(7):
        t = (i+0.5)/7
        B.arch(se[0], se[1], t, 1.25, 1.7, 4.0); B.arch(se[0], se[1], t, 1.25, 5.2, 7.5)
    # SW gable end
    sw = S(-16.6, -8.2, -16.6, 5.5)
    for t in (0.28, 0.5, 0.72):
        B.arch(sw[0], sw[1], t, 1.2, 1.7, 4.0); B.arch(sw[0], sw[1], t, 1.2, 5.2, 7.5)
    B.disc(sw[0], sw[1], 0.5, 1.1, 10.2, mat="accent", ring=True)
    # east wing faces
    B.c = T(12.8, 1.0)
    enw = S(6.8, 6.0, 18.9, 6.0); ese = S(18.9, -3.9, 6.8, -3.9); ene = S(18.9, 6.0, 18.9, -3.9)
    for seg in (enw, ese):
        for i in range(4):
            t = (i+0.5)/4
            B.arch(seg[0], seg[1], t, 1.2, 1.6, 3.9); B.arch(seg[0], seg[1], t, 1.2, 5.0, 7.2)
    for t in (0.3, 0.7):
        B.arch(ene[0], ene[1], t, 1.2, 1.6, 3.9); B.arch(ene[0], ene[1], t, 1.2, 5.0, 7.2)
    B.disc(ene[0], ene[1], 0.5, 1.0, 9.4, mat="accent", ring=True)
    return B, total

if __name__ == "__main__":
    B, total = build()
    write_model(REF, "Parmly Billings Memorial Library", GERS, B,
        [0.72, 0.60, 0.44, 1], [0.30, 0.29, 0.28, 1], [0.16, 0.20, 0.20, 1],
        EAVE, round(total, 2),
        "Manual bespoke TEXT-ONLY (Photos PDF NPS not-digitized placeholder, no photos in nomination). "
        "Romanesque rubble sandstone, steep asphalt-shingle roof (original red Spanish tile), two round "
        "turrets framing NW entrance stair, taller turret open colonnade of 7 columns (which turret is "
        "taller not stated - NE modeled, provisional), east wing 1910 narrower/offset per OSM footprint, "
        "west/main block. Window bays and turret caps inferred, labeled. Eave 8.2m Overture height. "
        "No generator, no photo textures.", texture="ashlar")
