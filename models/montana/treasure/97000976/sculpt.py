#!/usr/bin/env python3
"""MANUAL bespoke: Sanders Gymnasium and Community Hall (97000976), 1940.
Read S7 + Photos pp.1,3,5,7,9 (captions 2,4,6,8,10; outbuildings pp.13-20
viewed, NOT modeled - contributing privy/coal shed are separate resources).
Evidence: log one-story hall, 8-inch logs sawed 3 sides rustic/varnished outside,
concrete foundation extending ~1ft beyond logs; front (north) transom above
double-door entry + smaller window adjacent, ROUND window centred in front
gable (shingled gable, photo p.1), plain sign band on gable wall (lettering
not modeled); eight rectangular windows four high each side (pp.3,5); arched
ceiling 22ft clearance inside; east roof asphalt shingles, west original wood
shingles; support posts placed close outside side walls (pp.3,5); side doors
observed west near north end (p.3) and east (p.5), south door+2 windows (p.7),
small chimney east slope near south end (p.5), gabled entry hood on brackets
(p.1). Historical p.9 confirms form; school in p.11 is moved/demolished, not modeled.
FOOTPRINT FLAG: text quotes newspaper '50 by 70 feet' (15.2x21.3m) but Overture
polygon is 11.3x20.8m; length agrees, width does not. Photo door scale supports
narrower width, so model follows footprint width and flags the conflict rather
than overriding on a planned-size quote. Eave 4.0/ridge 7.1 estimated from photo
gable slope + 22ft interior clearance (manifest 5.0/7.76 generic). Front=north.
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
 {'gersId':'50e1dbc5-a05e-4822-94be-7db210b16659','version':1,
  'outline':[[-107.1020897,46.2905767],[-107.1020888,46.2907648],[-107.1022363,46.2907651],[-107.1022372,46.290577],[-107.1020897,46.2905767]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "97000976", "50e1dbc5-a05e-4822-94be-7db210b16659"
EAVE, RIDGE = 4.0, 7.1
HW, HL = 5.65, 10.4  # half width (E-W), half length (N-S), footprint-rooted

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # foundation slab proud of logs
    B.box("trim", -HW-0.3, HW+0.3, -HL-0.3, HL+0.3, 0, 0.28)
    faces = {"north": ([-HW, HL], [HW, HL]), "south": ([HW, -HL], [-HW, -HL]),
             "east": ([HW, HL], [HW, -HL]), "west": ([-HW, -HL], [-HW, HL])}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall", 0.2, 0)
        # horizontal log courses as geometry strips (rustic round-ish shadow lines)
        h = 0.55
        while h < EAVE - 0.1:
            B.strip(seg[0], seg[1], h, h+0.045, "accent", 0.035)
            h += 0.42
    # protruding log corner ends, alternating
    for cx in (-HW, HW):
        for cy in (-HL, HL):
            for i in range(3):
                hh = 0.55 + i*1.35
                if i % 2 == 0:
                    B.box("wall", cx-0.42, cx+0.42, cy-0.13, cy+0.13, hh, hh+0.24)
                else:
                    B.box("wall", cx-0.13, cx+0.13, cy-0.42, cy+0.42, hh, hh+0.24)
    # gable roof ridge N-S; shingled gable triangles N/S (roof material)
    B.roof_quad("roof", ([HW+0.35, -HL-0.3], EAVE), ([HW+0.35, HL+0.3], EAVE),
                ([0, HL+0.3], RIDGE), ([0, -HL-0.3], RIDGE))
    B.roof_quad("roof", ([-HW-0.35, HL+0.3], EAVE), ([-HW-0.35, -HL-0.3], EAVE),
                ([0, -HL-0.3], RIDGE), ([0, HL+0.3], RIDGE))
    for y in (HL, -HL):
        g.triangle("wall", P([-HW, y], EAVE), P([HW, y], EAVE), P([0, y], RIDGE))
    # exposed rafter tails along both eaves (pp.3,5)
    for sx in (-1, 1):
        y = -HL + 0.5
        while y < HL:
            B.box("accent", sx*HW-0.05, sx*(HW+0.38), y-0.05, y+0.05, EAVE-0.16, EAVE-0.04) \
                if sx > 0 else B.box("accent", sx*(HW+0.38), sx*HW+0.05, y-0.05, y+0.05, EAVE-0.16, EAVE-0.04)
            y += 2.55
    # support posts close outside side walls (text + pp.3,5)
    for sx in (-1, 1):
        for y in (-7.6, -3.8, 0.0, 3.8, 7.6):
            B.box("accent", sx*(HW+0.10)-0.09, sx*(HW+0.10)+0.09, y-0.09, y+0.09, 0.25, EAVE-0.05)
    f = faces["north"]
    # front: double door east-of-centre (left in p.1 looking south), transom, hood;
    # horizontal window west; sign band; round gable window
    dt=(2.9+HW)/(2*HW)
    B.rect(f[0], f[1], dt, 1.75, 2.52, 3.02, mullions=2)  # 4-light transom
    B.poly(f[0], f[1], dt, 1.95, [(-.5,0.24),(.5,0.24),(.5,2.5),(-.5,2.5)], "trim", 0.055)
    B.poly(f[0], f[1], dt, 1.75, [(-.5,0.28),(.5,0.28),(.5,2.45),(-.5,2.45)], "trim", 0.085)
    B.poly(f[0], f[1], dt, 0.07, [(-.5,0.28),(.5,0.28),(.5,2.45),(-.5,2.45)], "accent", 0.1)
    for sgn in (-1,1):  # glazed upper panels, white double door (p.1)
        B.poly(f[0], f[1], dt+sgn*0.44/(2*HW), 0.62, [(-.5,1.55),(.5,1.55),(.5,2.28),(-.5,2.28)], "accent", 0.1)
    B.rect(f[0], f[1], (-3.3+HW)/(2*HW), 1.55, 2.55, 3.35, mullions=2)
    B.poly(f[0], f[1], 0.5, 3.4, [(-.5,4.14),(.5,4.14),(.5,4.66),(-.5,4.66)], "trim", 0.05)  # sign band, no lettering
    B.disc(f[0], f[1], 0.5, 0.78, 5.75, mat="accent", ring=True)
    # gabled entry hood on brackets over front door
    dx = 2.9
    for sgn in (1, -1):
        B.roof_quad("roof", ([dx+sgn*1.35, HL+0.95], 3.05), ([dx+sgn*1.35, HL-0.05], 3.05),
                    ([dx, HL-0.05], 3.75), ([dx, HL+0.95], 3.75))
        B.box("accent", dx+sgn*1.12-0.06, dx+sgn*1.12+0.06, HL+0.55, HL+0.72, 2.35, 3.05)
    g.triangle("wall", P([dx-1.35, HL+0.95], 3.05), P([dx+1.35, HL+0.95], 3.05), P([dx, HL+0.95], 3.75))
    B.steps(f[0], f[1], (2.9+HW)/(2*HW), w=2.0, top=0.28, n=1)
    # sides: four high rectangular windows each (text), side doors observed
    for name in ("east", "west"):
        seg = faces[name]
        for y in (-7.4, -2.6, 2.6, 7.4):
            t = (HL-y)/(2*HL) if name == "east" else (y+HL)/(2*HL)
            B.rect(seg[0], seg[1], t, 1.6, 2.65, 3.45, mullions=2)
    wseg = faces["west"]  # door near north end (p.3)
    B.door(wseg[0], wseg[1], (8.9+HL)/(2*HL), w=0.95, h0=0.28, h1=2.35, transom=False)
    eseg = faces["east"]  # door south-of-centre (p.5)
    B.door(eseg[0], eseg[1], (HL-(-5.2))/(2*HL), w=0.95, h0=0.28, h1=2.35, transom=False)
    # south: two windows west/centre, door east (p.7 looking north)
    s = faces["south"]
    for x in (-3.4, 0.2):
        B.rect(s[0], s[1], (HW-x)/(2*HW), 1.6, 2.45, 3.3, mullions=2)
    B.door(s[0], s[1], (HW-3.9)/(2*HW), w=0.95, h0=0.28, h1=2.4, transom=False)
    # small chimney, east slope near south end (p.5)
    B.chimney(2.6, -8.2, 5.2, 7.35, w=0.62, mat="accent")
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Sanders Gymnasium and Community Hall", GERS, B,
        [0.34, 0.24, 0.16, 1], [0.26, 0.22, 0.19, 1], [0.14, 0.13, 0.12, 1],
        EAVE, 7.35,
        "Manual bespoke from S7+Photos pp.1,3,5,7,9 viewed. Log walls with course lines + protruding corner ends, shingled gables, round front-gable window, double door+transom under gabled hood, sign band without lettering, 4 high windows each side, support posts, eave 4.0 ridge 7.1 (22ft interior clearance; total 7.35 chimney). FOOTPRINT FLAG: text 50x70ft vs polygon 11.3x20.8m width conflict, model follows footprint. Contributing privy/coal shed not modeled. No generator, no photo textures.",
        texture="clapboard")
