#!/usr/bin/env python3
"""MANUAL bespoke model: Mountain States Telephone & Telegraph Co. (88001118).

Read Section 7 + Photos PDF pp.1-8 (photos odd, captions even).
Evidence: "detached, two-story masonry building designed in the Renaissance
Revival style. Built in 1914, the body of the building is of pressed red
brick, with rusticated piers of buff-colored brick... full daylight basement
and a tall, finely detailed, pressed metal cornice with a high parapet
above." "main entrance ... ornate, pressed metal canopy. A small bell motif
... directly above the wooden entry door... canopy ... hangs out about 4'
from the facade... Above the entry, the bell motif is repeated in a small,
buff-colored terra cotta bas relief panel." "front ... divided into four
bays, separated by heavy, rusticated, buff-colored brick piers. Stone belt
courses run at ground level, at the first floor window sills, and beneath
the panelled frieze... massive, metal cornice is supported by pressed metal
consoles rising from the pier caps. The facade cornice line is echoed by
five-course brick corbelling that surrounds the building on the secondary
elevations." "windows are one-over-one ... regular 1-2-2-1 rhythm on the
first and second floors of the facade... daylight basement ... infilled
with glass block. Windows of the east and west elevations are also
one-over-one, while those of the south (rear) elevation are three-over-
three." "iron fire escape provides egress from the first and second floors
to the rear" "one-story, flat-roofed, three-bay, wood frame, stucco-covered
garage located to the rear ... 1931" (separate, excluded).
Photos: p.1 looking SW at north+east (front NE face 1-2-2-1, canopy at SE
end, NW side 3 windows/floor, rusticated piers, cornice+parapet);
p.3 looking NW at south+east rear (fire escape, tall chimney, corbelling);
p.5 looking east at entrance canopy (chains/brackets, bell); p.7 garage
south elevation (2 wide multi-lite overhead doors).
FOOTPRINT: GERS 14.1 (front, NW-SE) x 12.25 m (depth), front SW to Main St.
Garage to rear not in footprint, not fabricated. Local u=NW along front, v=SW outward. No generator, no photo textures.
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
from manual_lib import Builder, footprint, P, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'654d4c20-353d-4846-b774-3192c7cb02d5','version':2,
  'outline':[[-105.8463292,46.4073413],[-105.846252,46.4072256],[-105.8461069,46.4072717],[-105.846184,46.4073873],[-105.8463292,46.4073413]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "88001118", "654d4c20-353d-4846-b774-3192c7cb02d5"
A = math.radians(114.9)  # u axis points NW along SW front (Main St); v=SW outward
U, V = (math.cos(A), math.sin(A)), (-math.sin(A), math.cos(A))
CORNICE, PARAPET = 9.05, 9.55

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    def L(u, v): return [u * U[0] + v * V[0], u * U[1] + v * V[1]]
    def face(u0, v0, u1, v1): return L(u0, v0), L(u1, v1)
    def box(mat, u, v, su, sv, h0, h1):
        c = L(u, v)
        g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [su, h1 - h0, sv], yaw=-A)

    u0, u1, vr, vf = -7.05, 7.05, -6.12, 6.12  # rear NE, front SW; u- = SE end
    sides = [face(u0, vr, u1, vr), face(u1, vr, u1, vf),
             face(u1, vf, u0, vf), face(u0, vf, u0, vr)]
    front, rear, se, nw = sides[2], sides[0], sides[1], sides[3]
    for a, b in sides:
        B.wall(a, b, PARAPET, "wall")
        B.strip(a, b, 0.0, 0.35, "trim", 0.10)        # stone base / ground belt
        B.strip(a, b, 1.5, 1.72, "trim", 0.12)        # belt at 1st-floor sills
        B.strip(a, b, 7.75, 7.95, "trim", 0.12)       # belt beneath frieze
        B.strip(a, b, 7.95, 8.5, "wall", 0.06)        # panelled frieze
    # cornice front (pressed metal, projecting) + corbelling elsewhere
    B.strip(front[0], front[1], 8.32, CORNICE, "trim", 0.55)
    for a, b in (rear, se, nw):
        for i in range(3):
            B.strip(a, b, 8.5 + i * 0.15, 8.62 + i * 0.15, "wall", 0.1 + i * 0.09)
    B.strip(front[0], front[1], PARAPET - 0.14, PARAPET, "trim", 0.16)
    box("roof", 0, 0, 13.6, 11.75, 8.95, 9.12)        # flat roof behind parapet

    # rusticated buff piers on front + consoles under cornice
    pier_u = [-6.85, -3.55, 0.0, 3.55, 6.85]
    for pu in pier_u:
        t = (pu - u1) / (u0 - u1)  # front face runs u1->u0
        B.poly(front[0], front[1], t, 0.72,
               [(-.5, 0.35), (.5, 0.35), (.5, 8.5), (-.5, 8.5)], "trim", 0.16)
        for h in [1.25 + 0.85 * i for i in range(9)]:  # rustication grooves
            B.poly(front[0], front[1], t, 0.74,
                   [(-.5, h), (.5, h), (.5, h + 0.04), (-.5, h + 0.04)], "accent", 0.175)
        box("trim", pu, vf + 0.28, 0.5, 0.55, 8.05, 8.55)  # console + pier cap
    # corner piers wrap NW/SE sides
    for a, b in (nw, se):
        for t in (0.04, 0.96):
            B.poly(a, b, t, 0.85, [(-.5, 0.35), (.5, 0.35), (.5, 8.5), (-.5, 8.5)], "trim", 0.14)

    def win(a, b, t, h0, h1, w=0.95):
        B.rect(a, b, t, w, h0, h1, mullions=1)
        B.poly(a, b, t, w + 0.1, [(-.5, h1 + 0.04), (.5, h1 + 0.04),
                                  (.5, h1 + 0.42), (-.5, h1 + 0.42)], "trim", 0.06)  # infilled transom

    # front 1-2-2-1 both floors; ground SE single = entrance
    bays = [(-5.3, [0]), (-1.78, [-0.68, 0.68]), (1.78, [-0.68, 0.68]), (5.3, [0])]
    for bu, offs in bays:
        for o in offs:
            t = (bu + o - u1) / (u0 - u1)
            win(front[0], front[1], t, 5.15, 7.55)                 # 2nd floor
            if not (bu < -5 and o == 0):  # entrance at SE end (p.1)
                win(front[0], front[1], t, 1.95, 4.35)             # 1st floor
            # glass-block basement light
            B.rect(front[0], front[1], t, 0.95, 0.55, 1.3, mullions=2)
    # entrance: wooden door, bell panel, canopy on chains (p.5)
    t = (-5.3 - u1) / (u0 - u1)
    B.door(front[0], front[1], t, w=1.5, h0=0.1, h1=2.95, double=True, transom=False)
    B.poly(front[0], front[1], t, 0.95, [(-.5, 3.85), (.5, 3.85), (.5, 4.7), (-.5, 4.7)], "trim", 0.1)
    B.disc(front[0], front[1], t, 0.5, 4.28, "accent", 0.14, seg=12)  # bell relief
    box("trim", -5.3, vf + 0.62, 2.3, 1.25, 3.18, 3.42)             # canopy slab ~4ft
    box("accent", -5.3, vf + 1.22, 2.3, 0.08, 3.02, 3.42)           # canopy fascia
    B.disc(face(-6.45, vf + 1.28, -4.15, vf + 1.28)[0], face(-6.45, vf + 1.28, -4.15, vf + 1.28)[1],
           0.5, 0.42, 3.22, "trim", 0.02, seg=12)                  # bell on canopy
    for du in (-0.95, 0.95):                                       # chains (segmented)
        for i in range(5):
            f = i / 5
            box("accent", -5.3 + du, vf + 1.15 - f * 1.05, 0.06, 0.3,
                3.42 + f * 1.15, 3.55 + f * 1.15)

    # NW + SE side windows 3/floor, basement lights
    for a, b in (nw, se):
        for t in (0.25, 0.5, 0.75):
            win(a, b, t, 1.95, 4.35); win(a, b, t, 5.15, 7.55)
            B.rect(a, b, t, 0.9, 0.55, 1.3, mullions=2)
    # rear 3/3 windows 4 bays/floor
    for bu in (-5.0, -1.7, 1.7, 5.0):
        t = (bu - u0) / (u1 - u0)
        for h0, h1 in ((1.95, 4.35), (5.15, 7.55)):
            B.rect(rear[0], rear[1], t, 1.0, h0, h1, mullions=2)
        B.rect(rear[0], rear[1], t, 0.9, 0.55, 1.3, mullions=2)
    B.door(rear[0], rear[1], 0.5, w=1.1, h0=0.1, h1=2.6, transom=False)

    # iron fire escape rear (p.3): landings + diagonal stairs
    for h in (4.55, 7.75):
        box("accent", 0.8, vr - 0.55, 4.6, 1.1, h - 0.08, h)
        box("accent", 0.8, vr - 1.08, 4.6, 0.06, h + 0.95, h + 1.02)
        for du in (-2.2, -1.1, 0, 1.1, 2.2):
            box("accent", 0.8 + du, vr - 1.08, 0.06, 0.06, h, h + 1.0)
    for (ua, ha, ub, hb) in ((-1.2, 4.55, 2.8, 7.75), (2.8, 1.35, -1.2, 4.55)):
        for i in range(9):
            f = i / 8
            box("accent", ua + (ub - ua) * f, vr - 0.55, 0.55, 0.95,
                ha + (hb - ha) * f - 0.07, ha + (hb - ha) * f)
    # tall brick chimney rear NW (p.3)
    box("wall", 6.1, vr + 0.9, 1.0, 1.0, 8.6, 11.35)
    box("trim", 6.1, vr + 0.9, 1.2, 1.2, 11.35, 11.55)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Mountain States Telephone and Telegraph Company", GERS, B,
                [0.56, 0.29, 0.23, 1], [0.32, 0.31, 0.30, 1], [0.16, 0.18, 0.20, 1],
                CORNICE, PARAPET,
                "Manual bespoke from Section 7 + Photos pp.1,3,5,7 viewed. GERS footprint 14.1x12.25m, front NE "
                "to Main St, 4 bays 1-2-2-1, rusticated buff piers, stone belt courses, pressed-metal cornice on "
                "consoles + high parapet, entrance canopy with bell motif + terra-cotta bell panel, glass-block "
                "daylight basement, rear 3/3 windows + iron fire escape + tall chimney. 1931 stucco garage to rear "
                "(p.7) is a separate building not in footprint, not fabricated. Cornice 9.05/parapet 9.55m by photo "
                "(Overture ML 8.11 below cornice); chimney to 11.55m. No generic generator, no photo textures.",
                texture="brick")
