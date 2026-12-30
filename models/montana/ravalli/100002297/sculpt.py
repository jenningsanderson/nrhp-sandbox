#!/usr/bin/env python3
"""MANUAL bespoke: Gird Point Lookout (100002297), 1939, 1931-pattern L-4.
TEXT-ONLY: Photos PDF fetch returned the NPS not-digitized placeholder
(1965-byte PNG); sculpted from Section 7 text + photo-log captions only
(photo 1 looking north to SW front + SE sides; 2 NE wall; 3 NW wall).
Evidence: 14'x14' wood-frame cab, pyramidal roof, atop 10' log tower,
aligned 45deg to cardinal directions; drop wood siding lower walls, sawn
cedar shingle roof metal ridge caps, metal stove pipe above SE roof slope
at its north end; entry at east end of SW wall, modern board-and-batten
door; 4 nine-light windows west of entry on SW wall, other three walls 5
nine-light wood windows each (two slide sideways); each wall two
top-hinged shutters, struts to catwalk railing bottom rail when open;
lightning protection; four log legs cross-braced, cast-in-place battered
concrete footings; single-flight stair SE side, concrete footing base,
dimensional lumber stringers/treads, hog-wire + handrail on two posts
outside edge, storage box suspended under cab by stair, trapdoor to
catwalk at stair top, spring gate; catwalk surrounds cab.
Contributing outhouse ~120' NE, helipad + comms pole noncontributing:
NOT modelled (only matched building), flagged.
FOOTPRINT: OSM diamond 4.9x4.5m (walls NE/NW/SW/SE, 45deg alignment
confirmed) vs cab 4.27m square; footprint read as catwalk extent, cab
modelled 4.27m, catwalk 5.1m. Heights: tower 10ft=3.05m text; cab wall
2.35m + pyramid 1.3m estimated (no text height), eave 5.55m, apex 6.85m,
stove pipe 7.3m total (manifest area-default 3.0/6.74 superseded, flagged).
Local u=NE, v=NW; SW wall v=-2.135, SE wall u=+2.135, NE v=+2.135, NW u=-2.135.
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
 {'gersId':'25256328-6c01-41cd-a32b-60923447afc4','version':1,
  'outline':[[-113.9114291,46.2074674],[-113.911473,46.2074996],[-113.9115153,46.207472],[-113.9114715,46.2074398],[-113.9114291,46.2074674]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100002297", "25256328-6c01-41cd-a32b-60923447afc4"
A = math.radians(45.0); EU = (math.cos(A), math.sin(A)); EV = (-math.sin(A), math.cos(A))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
C = 2.135; DECK = 3.05; EAVE = 5.55; APEX = 6.85

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def box(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [abs(u1-u0), h1-h0, abs(v1-v0)], yaw=-A)
    def beam(mat, u0, v0, h0, u1, v1, h1, w=0.13):
        # square-section beam between two points (braces, stringers, rails, struts)
        p0, p1 = T(u0, v0), T(u1, v1)
        a = [p0[0], h0, -p0[1]]; bb = [p1[0], h1, -p1[1]]
        d = [bb[i]-a[i] for i in range(3)]; L = math.sqrt(sum(x*x for x in d)) or 1
        d = [x/L for x in d]
        # two perpendiculars
        ref = [0, 1, 0] if abs(d[1]) < 0.9 else [1, 0, 0]
        e1 = [d[1]*ref[2]-d[2]*ref[1], d[2]*ref[0]-d[0]*ref[2], d[0]*ref[1]-d[1]*ref[0]]
        l1 = math.sqrt(sum(x*x for x in e1)) or 1; e1 = [x/l1*w/2 for x in e1]
        e2 = [d[1]*e1[2]-d[2]*e1[1], d[2]*e1[0]-d[0]*e1[2], d[0]*e1[1]-d[1]*e1[0]]
        l2 = math.sqrt(sum(x*x for x in e2)) or 1; e2 = [x/l2*w/2 for x in e2]
        corners = []
        for base in (a, bb):
            corners.append([[base[i]+s1*e1[i]+s2*e2[i] for i in range(3)]
                            for s1, s2 in [(1, 1), (1, -1), (-1, -1), (-1, 1)]])
        for i in range(4):
            g.quad(mat, corners[0][i], corners[0][(i+1) % 4], corners[1][(i+1) % 4], corners[1][i])
    def at(a0, a1, a): return (a-a0)/(a1-a0)

    # --- tower: 4 log legs, battered concrete footings, cross bracing, girts ---
    legs = [(1.85, 1.85), (1.85, -1.85), (-1.85, -1.85), (-1.85, 1.85)]
    for u, v in legs:
        c = T(u, v); B.column(c[0], c[1], 0.25, DECK, r=0.15, mat="wall")
        box("trim", u-0.34, u+0.34, v-0.34, v+0.34, 0, 0.3)       # concrete footing
        box("trim", u-0.24, u+0.24, v-0.24, v+0.24, 0.3, 0.55)    # battered top
    for i in range(4):
        u0, v0 = legs[i]; u1, v1 = legs[(i+1) % 4]
        beam("wall", u0, v0, 0.55, u1, v1, DECK-0.15, 0.13)       # X brace
        beam("wall", u0, v0, DECK-0.15, u1, v1, 0.55, 0.13)
        beam("wall", u0, v0, 1.75, u1, v1, 1.75, 0.12)            # mid girt
        beam("wall", u0, v0, DECK-0.12, u1, v1, DECK-0.12, 0.14)  # top girt
    # storage box suspended under cab by stair (SE side)
    box("trim", 1.55, 2.35, -0.5, 0.7, 2.25, DECK-0.05)
    # --- catwalk deck + railing (gap at SE stair trapdoor, v 1.2..2.55 on u=+2.5) ---
    box("trim", -2.55, 2.55, -2.55, 2.55, DECK, DECK+0.16)
    for i in range(9):  # deck joists under catwalk edge
        t = -2.4 + i*0.6
        box("wall", t-0.07, t+0.07, -2.55, 2.55, DECK-0.18, DECK)
    rail_segs = [((-2.5, -2.5), (2.5, -2.5)), ((2.5, -2.5), (2.5, 1.15)),
                 ((2.5, 2.5), (-2.5, 2.5)), ((-2.5, 2.5), (-2.5, -2.5))]
    for (u0, v0), (u1, v1) in rail_segs:
        beam("trim", u0, v0, DECK+1.02, u1, v1, DECK+1.02, 0.09)  # top rail
        beam("trim", u0, v0, DECK+0.55, u1, v1, DECK+0.55, 0.07)  # mid rail
        n = max(2, int(math.hypot(u1-u0, v1-v0)/0.85))
        for i in range(n+1):
            u = u0 + (u1-u0)*i/n; v = v0 + (v1-v0)*i/n
            box("trim", u-0.045, u+0.045, v-0.045, v+0.045, DECK+0.16, DECK+1.05)
    # --- cab walls: drop siding below, nine-light window band, frieze ---
    faces = {"sw": S(-C, -C, C, -C), "se": S(C, -C, C, C),
             "ne": S(C, C, -C, C), "nw": S(-C, C, -C, -C)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall", DECK+0.16, 0)
        B.strip(seg[0], seg[1], DECK+0.16, DECK+0.95, "wall", 0.05)   # drop siding zone
        B.strip(seg[0], seg[1], EAVE-0.28, EAVE, "trim", 0.06)        # frieze
    for u, v in [(C, C), (C, -C), (-C, -C), (-C, C)]:                  # corner posts
        box("trim", u-0.09, u+0.09, v-0.09, v+0.09, DECK+0.16, EAVE)
    def nine_light(seg, t):
        B.rect(seg[0], seg[1], t, 0.62, DECK+1.0, EAVE-0.32, mat="accent", trim=True, mullions=2)
        # extra horizontal muntins for 3x3 nine-light grid (rect adds centre bar)
        for h in (DECK+1.42, EAVE-0.74):
            B.poly(seg[0], seg[1], t, 0.62, [(-.5, h-0.03), (.5, h-0.03), (.5, h+0.03), (-.5, h+0.03)], "trim", 0.095)
    for name in ("se", "ne", "nw"):                                     # 5 windows each
        seg = faces[name]
        for s in (-1.68, -0.84, 0.0, 0.84, 1.68):
            nine_light(seg, at(-C, C, s) if name != "ne" else at(C, -C, s))
    seg = faces["sw"]                                                   # 4 windows + door east end
    for s in (-1.72, -0.92, -0.12, 0.68):
        nine_light(seg, at(-C, C, s))
    B.door(seg[0], seg[1], at(-C, C, 1.62), w=0.82, h0=DECK+0.18, h1=EAVE-0.35, transom=False)
    for s in (1.38, 1.62, 1.86):                                       # board-and-batten strips
        B.poly(seg[0], seg[1], at(-C, C, s), 0.09,
               [(-.5, DECK+0.2), (.5, DECK+0.2), (.5, EAVE-0.38), (-.5, EAVE-0.38)], "trim", 0.095)
    # top-hinged shutters, 2 per wall, modelled open with struts to railing
    shutter_specs = [("sw", -1.3, (0, -1)), ("sw", 0.3, (0, -1)),
                     ("se", -1.25, (1, 0)), ("se", 1.25, (1, 0)),
                     ("ne", -1.25, (0, 1)), ("ne", 1.25, (0, 1)),
                     ("nw", -1.25, (-1, 0)), ("nw", 1.25, (-1, 0))]
    for name, s, (ou, ov) in shutter_specs:
        # panel centre in uv: on wall face, offset outward; panel spans 1.55 along wall
        if name in ("sw", "ne"):
            cu, cv = s, ov*C; du, dv = 1, 0
        else:
            cu, cv = ou*C, s; du, dv = 0, 1
        a = T(cu-du*0.78, cv-dv*0.78); bb = T(cu+du*0.78, cv+dv*0.78)
        a2 = T(cu-du*0.78+ou*1.05, cv-dv*0.78+ov*1.05); b2 = T(cu+du*0.78+ou*1.05, cv+dv*0.78+ov*1.05)
        g.quad("wall", P(a, EAVE-0.3), P(bb, EAVE-0.3), P(b2, EAVE+0.28), P(a2, EAVE+0.28))
        beam("trim", cu+ou*1.0, cv+ov*1.0, EAVE+0.24, ou*2.5 if ou else cu, ov*2.5 if ov else cv, DECK+0.55, 0.05)
        beam("trim", cu-du*0.78+ou*1.05, cv-dv*0.78+ov*1.05, EAVE+0.28, cu+du*0.78+ou*1.05, cv+dv*0.78+ov*1.05, EAVE+0.28, 0.07)
    # --- pyramidal cedar-shingle roof, metal hip caps, stove pipe, lightning rod ---
    e = 2.62
    corners = [T(-e, -e), T(e, -e), T(e, e), T(-e, e)]
    for i in range(4):
        g.triangle("roof", P(corners[i], EAVE), P(corners[(i+1) % 4], EAVE), P(T(0, 0), APEX))
        cu, cv = [(-e, -e), (e, -e), (e, e), (-e, e)][i]
        beam("accent", cu, cv, EAVE+0.03, 0, 0, APEX+0.03, 0.09)      # metal ridge cap
    box("trim", -e, e, -e-0.06, -e+0.06, EAVE-0.12, EAVE)              # eave fascia SW
    box("trim", e-0.06, e+0.06, -e, e, EAVE-0.12, EAVE)
    box("trim", -e, e, e-0.06, e+0.06, EAVE-0.12, EAVE)
    box("trim", -e-0.06, -e+0.06, -e, e, EAVE-0.12, EAVE)
    c = T(1.45, 0.75)                                                  # stove pipe, SE slope north end
    g.cylinder("accent", [c[0], 6.0, -c[1]], 0.09, 1.3, segments=10)
    c = T(0, 0)
    g.cylinder("accent", [c[0], APEX, -c[1]], 0.025, 0.55, segments=6)  # lightning rod
    # --- single-flight stair, SE side (u~+3.0), rising S to N to trapdoor ---
    nsteps = 13
    for i in range(nsteps):
        v = -2.75 + i*0.38; h = 0.28 + i*(DECK-0.1)/nsteps
        box("trim", 2.62, 3.42, v, v+0.36, h-0.09, h)
    beam("trim", 2.68, -2.85, 0.15, 2.68, 2.35, DECK+0.1, 0.16)        # stringers
    beam("trim", 3.36, -2.85, 0.15, 3.36, 2.35, DECK+0.1, 0.16)
    box("trim", 2.6, 3.45, -3.25, -2.8, 0, 0.22)                       # concrete footing
    for v, h in [(-2.6, 0.3), (0.2, 1.85), (2.2, DECK)]:               # railing posts
        box("trim", 3.36, 3.46, v-0.05, v+0.05, h, h+0.95)
    beam("trim", 3.41, -2.65, 1.28, 3.41, 2.25, DECK+0.98, 0.09)       # handrail
    beam("accent", 3.41, -2.65, 0.75, 3.41, 2.25, DECK+0.45, 0.04)     # hog-wire mid line
    box("trim", 2.55, 3.45, 2.3, 2.62, DECK, DECK+0.14)                # trapdoor landing
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Gird Point Lookout", GERS, B,
      [0.62, 0.55, 0.44, 1], [0.42, 0.36, 0.30, 1], [0.18, 0.23, 0.28, 1], EAVE, 7.4,
      "Manual bespoke, TEXT-ONLY (Photos PDF = NPS not-digitized placeholder). "
      "S7: 14x14ft L-4 cab at 45deg on 10ft cross-braced log tower, pyramidal cedar roof, "
      "5 nine-light windows x3 walls + 4+door SW, open top-hinged shutters, catwalk, "
      "SE single-flight stair, stove pipe. Outhouse/helipad/comms pole not modelled. "
      "No generator, no photo textures.", texture="clapboard")
