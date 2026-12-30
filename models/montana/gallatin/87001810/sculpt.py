#!/usr/bin/env python3
"""MANUAL bespoke: Bohart House (87001810), 510 N Church, Bozeman, c.1889.
Read inventory/nomination text + Photo p.1 (caption p.2: looking W).
Evidence: detached 1-story brick residence, T-shaped plan, two hipped-roof
porches extending from combination gable-hipped roof, porches with wooden
decks/chamfered posts/knee braces/inset spindle work, symmetrical two-bay
facade with central front entrance + 1-over-1 double-hung windows (2-over-2
storm sash), stone foundation, asphalt shingles, roof axis parallel to
street (N-S), two small gablets with stagger-butt shingles protruding at
ends of gable roof line, rear ell gable peak crowning roof. Garage/shed
outbuildings NOT modeled. Photo: twin porches flanking centre, steep roof.
Footprint (13.6x15.2m) fits T plan incl. porch decks at east edge; main
walls set back behind porches. Height: Overture/USGS 6.7m taken as TOTAL
(ridge), eave 3.5m for 1 story - prior 6.7 eave/8.99 total rejected.
Plan: x east (front +x, Church St), y north.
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
 {'gersId':'bffc0ee2-406b-4894-9b76-e62fcd2f9be2','version':1,
  'outline':[[-111.0298602,45.6851427],[-111.0299482,45.6851453],[-111.0299533,45.6850594],[-111.0298762,45.6850571],[-111.0298785,45.6850187],[-111.0297871,45.6850161],[-111.029779,45.6851514],[-111.0298595,45.6851538],[-111.0298602,45.6851427]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87001810", "bffc0ee2-406b-4894-9b76-e62fcd2f9be2"
EAVE, RIDGE = 3.5, 6.7
# front block main walls; porches east of x=4.2; rear ell west
FX0, FX1, FY0, FY1 = -1.5, 4.2, -7.6, 6.6
EX0, EY0, EY1 = -7.2, -3.5, 5.9

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    front = ([FX1, FY0], [FX1, FY1]); back = ([FX0, FY1], [FX0, FY0])
    south = ([FX0, FY0], [FX1, FY0]); north = ([FX1, FY1], [FX0, FY1])
    ell_w = ([EX0, EY1], [EX0, EY0]); ell_s = ([EX0, EY0], [FX0, EY0])
    ell_n = ([FX0, EY1], [EX0, EY1])
    for seg in (front, south, north, ell_w, ell_s, ell_n):
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.6, "trim", 0.07)       # stone foundation
        B.strip(seg[0], seg[1], EAVE-0.18, EAVE, "trim", 0.10)
    B.wall(back[0], back[1], EAVE, "wall", 0, 0)            # ell junction wall
    # main combination gable-hipped roof: ridge N-S x=1.35, hips at ends
    rx, ry0, ry1 = 1.35, -5.4, 4.4
    B.roof_quad("roof", ([FX1+0.35, FY0-0.3], EAVE), ([FX1+0.35, FY1+0.3], EAVE),
                ([rx, ry1], RIDGE), ([rx, ry0], RIDGE))                       # east slope
    B.roof_quad("roof", ([FX0-0.35, FY1+0.3], EAVE), ([FX0-0.35, FY0-0.3], EAVE),
                ([rx, ry0], RIDGE), ([rx, ry1], RIDGE))                       # west slope
    g.triangle("roof", P([FX0-0.35, FY1+0.3], EAVE), P([FX1+0.35, FY1+0.3], EAVE), P([rx, ry1], RIDGE))
    g.triangle("roof", P([FX1+0.35, FY0-0.3], EAVE), P([FX0-0.35, FY0-0.3], EAVE), P([rx, ry0], RIDGE))
    # small gablets protruding at both ends of ridge (stagger-butt shingles=accent)
    for ry, sgn in [(ry1, 1), (ry0, -1)]:
        ytip = ry + sgn*0.8
        g.triangle("accent", P([rx-0.45, ytip], RIDGE-0.95), P([rx+0.45, ytip], RIDGE-0.95), P([rx, ytip], RIDGE-0.18))
        B.roof_quad("roof", ([rx-0.45, ytip], RIDGE-0.95), ([rx, ytip], RIDGE-0.18),
                    ([rx, ry], RIDGE+0.05), ([rx-0.45, ry], RIDGE-0.8))
        B.roof_quad("roof", ([rx, ytip], RIDGE-0.18), ([rx+0.45, ytip], RIDGE-0.95),
                    ([rx+0.45, ry], RIDGE-0.8), ([rx, ry], RIDGE+0.05))
    # rear ell gable roof: ridge E-W, gable peak facing west
    ey = (EY0+EY1)/2; etop = 6.05
    B.roof_quad("roof", ([EX0-0.3, EY1+0.3], EAVE), ([FX0+1.2, EY1+0.3], EAVE),
                ([FX0+1.2, ey], etop), ([EX0-0.3, ey], etop))
    B.roof_quad("roof", ([FX0+1.2, EY0-0.3], EAVE), ([EX0-0.3, EY0-0.3], EAVE),
                ([EX0-0.3, ey], etop), ([FX0+1.2, ey], etop))
    g.triangle("wall", P([EX0, EY0], EAVE), P([EX0, EY1], EAVE), P([EX0, ey], etop))
    B.disc(ell_w[0], ell_w[1], 0.5, 0.55, 4.7, "accent", 0.08, ring=True)
    # twin hipped porches flanking central entrance (south + north)
    for py0, py1 in [(FY0, -2.7), (1.7, FY1)]:
        B.box("wall", FX1, 6.15, py0, py1, 0.45, 0.62)                 # wooden deck
        # hipped porch roof: high at wall, low east eave, hip ends
        B.roof_quad("roof", ([6.35, py0-0.15], 2.95), ([6.35, py1+0.15], 2.95),
                    ([FX1-0.1, py1-0.7], 3.95), ([FX1-0.1, py0+0.7], 3.95))
        g.triangle("roof", P([6.35, py1+0.15], 2.95), P([FX1-0.1, py1+0.15], 3.15), P([FX1-0.1, py1-0.7], 3.95))
        g.triangle("roof", P([FX1-0.1, py0-0.15], 3.15), P([6.35, py0-0.15], 2.95), P([FX1-0.1, py0+0.7], 3.95))
        for py in (py0+0.25, (py0+py1)/2, py1-0.25):
            B.column(6.0, py, 0.62, 2.95, r=0.10, mat="trim", square=True)  # chamfered posts
            # knee braces + spindle frieze hint
            B.box("trim", 5.72, 6.05, py-0.05, py+0.05, 2.55, 2.68)
        B.box("trim", 5.98, 6.08, py0+0.2, py1-0.2, 2.72, 2.86)
        B.box("trim", 6.28, 6.42, py0-0.15, py1+0.15, 2.82, 2.98)  # porch fascia          # spindle band
        # porch back-wall window
        B.rect(front[0], front[1], ((py0+py1)/2-FY0)/(FY1-FY0), 1.05, 1.05, 2.85, mullions=0)
    # central entrance + flanking 1-over-1 window (symmetrical facade)
    B.door(front[0], front[1], (-0.5-FY0)/(FY1-FY0), w=1.15, h0=0.62, h1=2.85, transom=False)
    B.rect(front[0], front[1], (0.9-FY0)/(FY1-FY0), 1.05, 1.05, 2.85, mullions=0)
    B.steps(front[0], front[1], (-0.5-FY0)/(FY1-FY0), w=1.7, top=0.62, n=3)
    # side windows: front block N/S, ell sides + west
    for seg, ts in [(south, [0.3, 0.7]), (north, [0.3, 0.7]),
                    (ell_s, [0.35, 0.7]), (ell_n, [0.35, 0.7])]:
        for t in ts:
            B.rect(seg[0], seg[1], t, 1.0, 1.05, 2.85, mullions=0)
    for t in (0.28, 0.72):
        B.rect(ell_w[0], ell_w[1], t, 1.0, 1.05, 2.85, mullions=0)
    B.door(ell_s[0], ell_s[1], 0.85, w=1.0, h0=0.15, h1=2.5, transom=False)
    # brick chimney on main ridge
    B.chimney(rx, 2.6, RIDGE-1.2, RIDGE+0.85, w=0.75, mat="wall")
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Bohart House", GERS, B,
        [0.55, 0.33, 0.27, 1], [0.30, 0.28, 0.27, 1], [0.18, 0.20, 0.22, 1],
        EAVE, RIDGE,
        "Manual bespoke from text+Photo p.1 viewed. 1-story brick T-plan, combination "
        "gable-hipped roof ridge N-S with end gablets, rear ell gable, twin hipped "
        "porches with posts/decks flanking central entrance, stone foundation. "
        "Eave 3.5m, ridge 6.7m (Overture/USGS height as total). Garage/shed not "
        "modeled. No generator, no photo textures.",
        texture="brick")
