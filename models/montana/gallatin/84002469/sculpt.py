#!/usr/bin/env python3
"""MANUAL bespoke: Hotel Baxter (84002469), 1929, Fred F. Willson,
105 W Main, Bozeman. Read nomination text + Photos pp.1,3,5
(captions 2,4,6: p.1 looking northwest, p.3 Robin Bar entrance detail,
p.5 lobby interior).
Evidence: seven-story light-buff brick (Lewistown Brick) hotel on NW corner
of Main + N Willson; two units - seven-story south section (hotel proper)
+ two-story north section (kitchen/banquet/dining-ballroom); gray-green
terra cotta trim outlines three arches on front (south) facade framing
semicircular transoms over double entry doors + large flanking windows;
terra cotta belt course with cartouches at ends above; six centre top-floor
windows with small iron balconies emphasized by terra cotta arcade of
arches (photo: five-arch loggia centre + flanking windows, medallions
above); receding terra cotta coping / stepped parapet; side entry off
N Willson with original cast-iron canopy; upper windows double-hung 1/1
wood; two-story lobby/mezzanine (interior, not modeled); three east-facade
dining-segment windows outlined by terra cotta arches (north annex).
Photo p.1: south facade nine bays (centre five pilastered), ground three
arches + storefronts each side (Robin Bar east, p.3 sign band), east
facade four bays, flat roof, rooftop sign scaffold (omitted, noted).
FOOTPRINT/HEIGHT FLAGS (MAJOR): Overture GERS polygon is only ~13.4m wide
(east portion) x 25m - roughly half the nine-bay south frontage implied
by text lots/photo; Overture ML height 4.32m is impossible for seven
stories. Model sculpted to evidence form anchored at footprint SE corner
(x=7.0 Main/Willson corner, south plane y=-11.6): south front 27m wide
(x -20..7), seven-story block depth 16m, two-story north annex 9m deep.
Parapet 23.2m, raised centre parapet 24.4m (7 floors by photo/text).
Plan: x east, y north; front (south) at -y, Willson/east at +x.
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
 {'gersId':'782a500f-1947-44c4-b19f-1758f81f2f1f','version':2,
  'outline':[[-111.077832,45.6793969],[-111.0776974,45.6793958],[-111.0776966,45.6794423],[-111.0776612,45.6794421],[-111.0776597,45.6795417],[-111.0776891,45.6795419],[-111.0776878,45.6796217],[-111.0777576,45.6796222],[-111.0777582,45.679585],[-111.077829,45.6795856],[-111.077832,45.6793969]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "84002469", "782a500f-1947-44c4-b19f-1758f81f2f1f"
PARAPET, TOTAL = 23.2, 24.4
X0, X1, Y0, Y1 = -20.0, 7.0, -11.6, 4.4     # seven-story south block
AX0, AY1 = -16.0, 13.4                       # two-story north annex
BAYS = [X0 + 1.5 + 3.0 * i for i in range(9)]   # nine south bays

def build():
    pts, b = footprint(GERS)
    B = Builder([[X0, Y0], [X1, Y0], [X1, Y1], [X0, Y1]])
    S = ([X0, Y0], [X1, Y0]); N = ([X0, Y1], [X1, Y1])
    E = ([X1, Y0], [X1, Y1]); W = ([X0, Y0], [X0, Y1])
    def tx(x): return (x - X0) / (X1 - X0)
    def ty(y): return (y - Y0) / (Y1 - Y0)
    # main block walls + flat roof + parapet coping
    for seg in (S, N, E, W):
        B.wall(seg[0], seg[1], PARAPET, "wall", 0)
        B.strip(seg[0], seg[1], 0, 0.7, "trim", 0.08)              # stone base
        B.strip(seg[0], seg[1], PARAPET - 0.55, PARAPET - 0.18, "wall", 0.16)
        B.strip(seg[0], seg[1], PARAPET - 0.18, PARAPET + 0.06, "trim", 0.22)  # coping
    B.box("roof", X0 + .3, X1 - .3, Y0 + .3, Y1 - .3, PARAPET - 0.35, PARAPET - 0.22)
    # dentil row under south/east coping
    for seg, n in [(S, 54), (E, 32)]:
        for i in range(n):
            B.rect(seg[0], seg[1], (i + .5) / n, 0.22, PARAPET - 0.95, PARAPET - 0.6,
                   mat="wall", trim=False, mullions=0)
    # raised centre parapet (photo stepped profile) + medallions
    B.box("wall", -14.6, 1.6, Y0 - 0.12, Y0 + 0.55, PARAPET - 0.1, TOTAL - 0.15)
    B.box("trim", -14.75, 1.75, Y0 - 0.2, Y0 + 0.62, TOTAL - 0.15, TOTAL)
    for x in BAYS[2:7]:
        B.disc([X0, Y0 - 0.12], [X1, Y0 - 0.12], tx(x), 0.55, 23.72, "accent", 0.1, ring=False)
    for x in (BAYS[0], BAYS[8]):
        B.disc(S[0], S[1], tx(x), 0.6, 21.9, "accent", 0.12)
    # ---- south facade ground: three terra-cotta arches (centre bays)
    for x in BAYS[3:6]:
        B.arch(S[0], S[1], tx(x), 2.35, 0.25, 4.55, mat="accent", keystone=True)
        B.rect(S[0], S[1], tx(x), 1.7, 0.25, 2.9, mat="accent", mullions=1)
    # entrance canopy slab before centre arch (photo)
    B.box("accent", BAYS[4] - 1.7, BAYS[4] + 1.7, Y0 - 1.25, Y0, 3.05, 3.22)
    # storefronts flanking (Robin Bar east w/ sign band, p.3; pharmacy west)
    for x in BAYS[:3] + BAYS[6:]:
        B.rect(S[0], S[1], tx(x), 2.3, 0.55, 3.35, mat="accent", mullions=1)
        B.rect(S[0], S[1], tx(x), 2.45, 3.45, 4.25, mat="trim", trim=False, mullions=0)
    B.door(S[0], S[1], tx(BAYS[7]), w=1.05, h0=0.25, h1=2.9, transom=False)  # Robin door
    # terra cotta belt course + cartouches above arches
    B.strip(S[0], S[1], 4.78, 5.08, "trim", 0.18)
    for x in (BAYS[2] - 1.5, BAYS[6] + 1.5):
        B.disc(S[0], S[1], tx(x), 0.85, 4.93, "accent", 0.24)
    # ---- upper floors: five rows 1/1 windows, centre pilasters
    rows = [(5.85, 7.75), (9.15, 11.05), (12.45, 14.35), (15.75, 17.65), (18.95, 20.75)]
    for x in BAYS:
        for h0, h1 in rows:
            B.rect(S[0], S[1], tx(x), 1.05, h0, h1, mullions=0)
    for x in [BAYS[2] - 1.5 + 3.0 * i for i in range(6)]:
        B.rect(S[0], S[1], tx(x), 0.42, 5.1, 21.0, mat="wall", trim=False, mullions=0)
    # ---- top floor: five-arch terra cotta loggia centre + iron balconies
    for x in BAYS[2:7]:
        B.arch(S[0], S[1], tx(x), 2.0, 20.9, 23.1, mat="accent", keystone=False)
        B.box("accent", x - .85, x + .85, Y0 - .4, Y0 + .02, 21.05, 21.5)  # balcony rail block
        B.box("trim", x - .92, x + .92, Y0 - .48, Y0 + .02, 20.9, 21.02)
    for x in BAYS[:2] + BAYS[7:]:
        B.rect(S[0], S[1], tx(x), 1.05, 21.15, 22.85, mullions=0)
    # ---- east facade (Willson): four bays, side entry + cast-iron canopy
    ebays = [Y0 + 2.2 + 3.9 * i for i in range(4)]
    for y in ebays:
        for h0, h1 in rows + [(21.15, 22.85)]:
            B.rect(E[0], E[1], ty(y), 1.05, h0, h1, mullions=0)
        B.rect(E[0], E[1], ty(y), 1.9, 0.7, 3.5, mat="accent", mullions=1)
    # vertical terra-cotta strip near NE corner (photo)
    B.rect(E[0], E[1], ty(Y1 - 1.1), 0.5, 5.1, 21.5, mat="trim", trim=False, mullions=0)
    B.door(E[0], E[1], ty(Y0 + 2.2), w=1.25, h0=0.25, h1=3.0, double=True, transom=True)
    B.box("accent", X1, X1 + 1.35, Y0 + 1.15, Y0 + 3.25, 3.35, 3.5)   # cast-iron canopy
    # ---- west facade (inferred mirror rhythm)
    for y in ebays:
        for h0, h1 in rows + [(21.15, 22.85)]:
            B.rect(W[0], W[1], ty(y), 1.05, h0, h1, mullions=0)
        B.rect(W[0], W[1], ty(y), 1.7, 0.8, 3.4, mat="accent", mullions=1)
    # ---- north face of tower block above annex
    for x in BAYS:
        for h0, h1 in rows[2:] + [(21.15, 22.85)]:
            B.rect(N[0], N[1], tx(x), 1.05, h0, h1, mullions=0)
    # ---- two-story north annex (dining/ballroom), stepped parapet
    AH = 8.6
    aE = ([X1, Y1], [X1, AY1]); aN = ([AX0, AY1], [X1, AY1]); aW = ([AX0, Y1], [AX0, AY1])
    for seg in (aE, aN, aW):
        B.wall(seg[0], seg[1], AH, "wall", 0)
        B.strip(seg[0], seg[1], AH - 0.5, AH - 0.15, "wall", 0.14)
        B.strip(seg[0], seg[1], AH - 0.15, AH + 0.05, "trim", 0.2)
    B.box("roof", AX0 + .3, X1 - .3, Y1 - .1, AY1 - .3, AH - 0.32, AH - 0.2)
    B.box("wall", AX0 + 6, X1 - 6, AY1 - .5, AY1 + .05, AH - .05, AH + 0.65)  # stepped centre
    # three terra-cotta arches on annex east facade (text) + tall windows
    for i, y in enumerate([Y1 + 2.0, Y1 + 4.6, Y1 + 7.2]):
        B.arch(aE[0], aE[1], (y - Y1) / (AY1 - Y1), 1.95, 1.2, 6.4, mat="accent", keystone=True)
    for x in [AX0 + 3 + 3.6 * i for i in range(6)]:
        B.rect(aN[0], aN[1], (x - AX0) / (X1 - AX0), 1.3, 4.6, 7.4, mullions=1)
        B.rect(aN[0], aN[1], (x - AX0) / (X1 - AX0), 1.3, 1.0, 3.6, mullions=1)
    for y in [Y1 + 2.4, Y1 + 5.6]:
        B.rect(aW[0], aW[1], (y - Y1) / (AY1 - Y1), 1.3, 4.6, 7.4, mullions=1)
    # rooftop penthouse (sign scaffold in photo omitted - see review)
    B.box("wall", -13.5, -8.5, -3.0, 1.5, PARAPET - 0.2, PARAPET + 1.5)
    B.box("roof", -13.7, -8.3, -3.2, 1.7, PARAPET + 1.5, PARAPET + 1.68)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Hotel Baxter", GERS, B,
                [0.79, 0.69, 0.53, 1], [0.34, 0.33, 0.32, 1], [0.20, 0.26, 0.28, 1],
                PARAPET, TOTAL,
                "Manual bespoke from nomination text + Photos pp.1,3,5 viewed. Seven-story "
                "light-buff brick hotel, nine-bay south front, three gray-green terra-cotta "
                "ground arches + belt course with cartouches, storefronts (Robin Bar east), "
                "five rows 1/1 windows between centre pilasters, top-floor five-arch terra "
                "cotta loggia with iron balconies + medallions, stepped/receding parapet, "
                "four-bay east (Willson) facade with cast-iron side-entry canopy, two-story "
                "north dining annex with three east terra-cotta arches. MAJOR flags: "
                "Overture footprint only ~13.4m wide (east portion) and ML height 4.32m; "
                "model evidence form 27m front anchored at footprint SE corner, parapet "
                "23.2m/total 24.4m for seven stories. Rooftop sign scaffold omitted. "
                "No generator, no photo textures.",
                texture="brick")
