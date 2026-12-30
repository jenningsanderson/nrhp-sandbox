#!/usr/bin/env python3
"""MANUAL bespoke: Northern Pacific Railway Depot, Miles City (10000132),
1923-24. Photos PDF is NPS not-digitized placeholder (1p, viewed); sculpted
from nomination Section 7 + continuation text only, labelled as such.
No generic generator.
Evidence: Second Renaissance Revival red-brick depot, SW-NE along tracks,
nomination compass: NW=north, SE=south (track/front), SW=west, NE=east.
Rectangular 1.5-story central bay flanked by 1-story bays, approx 40x145ft,
flanking bays ~3ft narrower; low-slung hipped roofs overhanging walls;
soldiered tan Hebron brick belt courses below first-story windows and below
each bay roofline; wood L-brackets at central eave, wide boxed cornices at
flanking bays; tall corbelled brick chimney at east/central junction, north
side, high above roof; central half-story 3 arched windows N+S (6-light
centre flanked 5-light), tripled first-story windows below, deep shingled
pent roof between, double-coursed tan brick around central openings,
circular concrete medallions with NP monad between arches, recessed
transomed pedestrian doors below medallions N+S; south ticket-booth
protrusion at centre with tall side windows; west bay paired windows S+N,
3 windows west end; east bay S pedestrian door + 2 overhead freight doors,
N single window + overhead door + pedestrian door with small shed extension,
single centred 6/1 window east end; medallions also on visible upper
central bay at west/east ends. Asphalt shingle roof (was wood).
FOOTPRINT: Overture 46.7x12.56m vs text 44.2x12.2m (145x40ft), slightly
long (roof overhang traced?); model rooted to footprint, flagged. Central
bay length not stated: set 19.0m, flanks 13.85m each by fenestration.
Heights not stated; Overture ML 3.72m ~ flanking eave. Set flank eave 4.0,
flank hip ridge 6.1, central eave 7.15, central ridge 8.6, chimney 9.7.
Local: x SW->NE (west -23.35, east +23.35), y SE->NW (south -6.28,
north +6.28); rotate 48.2deg to plan.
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
from manual_common import Builder, footprint, P
import footprints
FOOTPRINTS=[
 {'gersId':'92530787-4804-40d3-bfa2-a495ebb65e4f','version':4,
  'outline':[[-105.848592,46.4032863],[-105.8489973,46.4029712],[-105.8488745,46.4028961],[-105.8484691,46.4032112],[-105.848592,46.4032863]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import write_model

REF, GERS = "10000132", "92530787-4804-40d3-bfa2-a495ebb65e4f"
THETA = math.radians(48.2)
X0, X1, Y0, Y1 = -23.35, 23.35, -6.28, 6.28
CX0, CX1 = -9.5, 9.5                # central bay
FY = 5.82                           # flanking half-depth (3ft narrower)
FEAVE, FRIDGE = 4.0, 6.1
CEAVE, CRIDGE, CHIM = 7.15, 8.6, 9.7

def rotate(B):
    c, s = math.cos(THETA), math.sin(THETA)
    for bucket in B.g.materials.values():
        for key in ("positions", "normals"):
            v = bucket[key]
            for i in range(0, len(v), 3):
                px, py = v[i], -v[i + 2]
                v[i], v[i + 2] = px * c - py * s, -(px * s + py * c)

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g

    def block(x0, x1, y0, y1, h, h0=0.0):
        c = [(x0 + x1) / 2, (y0 + y1) / 2]
        for a, b in [([x0, y1], [x1, y1]), ([x1, y1], [x1, y0]),
                     ([x1, y0], [x0, y0]), ([x0, y0], [x0, y1])]:
            B.wall(a, b, h, "wall", h0, 0, ref=c)
        return c

    def hip(x0, x1, y0, y1, eave, ridge, over=0.85, inset=None):
        # low-slung hipped roof, ridge along x, deep overhang
        x0 -= over; x1 += over; y0 -= over; y1 += over
        inset = inset if inset is not None else (y1 - y0) / 2 - 0.4
        ry = (y0 + y1) / 2; rx0, rx1 = x0 + inset, x1 - inset
        for a, b, c, d in [(([x0, y0], eave), ([x1, y0], eave), ([rx1, ry], ridge), ([rx0, ry], ridge)),
                           (([x1, y1], eave), ([x0, y1], eave), ([rx0, ry], ridge), ([rx1, ry], ridge))]:
            g.quad("roof", P(a[0], a[1]), P(b[0], b[1]), P(c[0], c[1]), P(d[0], d[1]), u=6, v=2)
        g.triangle("roof", P([x1, y0], eave), P([x1, y1], eave), P([rx1, ry], ridge))
        g.triangle("roof", P([x0, y1], eave), P([x0, y0], eave), P([rx0, ry], ridge))
        # boxed cornice / eave soffit band
        c = [(x0 + x1) / 2, ry]
        for a, b in [([x0, y1], [x1, y1]), ([x1, y1], [x1, y0]),
                     ([x1, y0], [x0, y0]), ([x0, y0], [x0, y1])]:
            B.strip(a, b, eave - 0.34, eave, "trim", 0.02, ref=c)

    # massing: flanking 1-story bays (narrower) + central 1.5-story bay
    block(X0, CX0, -FY, FY, FEAVE)
    block(CX1, X1, -FY, FY, FEAVE)
    block(CX0, CX1, Y0, Y1, CEAVE)
    hip(X0, CX0, -FY, FY, FEAVE, FRIDGE)
    hip(CX1, X1, -FY, FY, FEAVE, FRIDGE)
    hip(CX0, CX1, Y0, Y1, CEAVE, CRIDGE, over=0.95)
    # tan belt courses: below first windows + below each roofline, all bays
    for (x0, x1, y0, y1, eave) in [(X0, CX0, -FY, FY, FEAVE), (CX1, X1, -FY, FY, FEAVE),
                                   (CX0, CX1, Y0, Y1, CEAVE)]:
        c = [(x0 + x1) / 2, (y0 + y1) / 2]
        for a, b in [([x0, y1], [x1, y1]), ([x1, y1], [x1, y0]),
                     ([x1, y0], [x0, y0]), ([x0, y0], [x0, y1])]:
            B.strip(a, b, 0.82, 1.06, "trim", 0.07, ref=c)
            B.strip(a, b, eave - 0.62, eave - 0.38, "trim", 0.07, ref=c)
            B.strip(a, b, 0.0, 0.28, "trim", 0.05, ref=c)   # soldier course on foundation
    # L-brackets under central eave, N+S
    for side in (Y1, Y0):
        for x in range(-8, 9, 2):
            g.box("trim", [x, CEAVE - 0.55, -(side + (0.42 if side > 0 else -0.42))],
                  [0.16, 0.75, 0.85])
    # pent roof between arches and first story, N+S central (shingled, deep)
    for sgn in (1, -1):
        y_wall = sgn * Y1; y_out = sgn * (Y1 + 0.95)
        g.quad("roof", P([CX0 - 0.2, y_out], 4.42), P([CX1 + 0.2, y_out], 4.42),
               P([CX1 + 0.2, y_wall], 5.02), P([CX0 - 0.2, y_wall], 5.02), u=6, v=1)
        g.box("trim", [0, 4.34, -y_out], [CX1 - CX0 + 0.4, 0.2, 0.2])
    # central bay N+S: 3 arches, medallions between, tripled windows, doors
    for sgn, y in [(1, Y1), (-1, Y0)]:
        seg = ([CX0, y], [CX1, y]); ref = [0, 0]
        for x in (-6.0, 0.0, 6.0):
            t = (x - CX0) / (CX1 - CX0)
            B.arch(seg[0], seg[1], t, 2.5, 5.05, 6.55, ref=ref, mullion=True)
            # tripled first-story window below (centre one south is ticket booth)
            if not (sgn < 0 and x == 0.0):
                for dx in (-0.85, 0.0, 0.85):
                    B.window(seg[0], seg[1], (x + dx - CX0) / (CX1 - CX0),
                             0.72, 1.15, 3.55, mullions=0, ref=ref)
        for x in (-3.0, 3.0):   # medallion + door below it
            t = (x - CX0) / (CX1 - CX0)
            B.disc(seg[0], seg[1], t, 1.05, 5.95, "trim", 0.09, ref=ref)
            B.disc(seg[0], seg[1], t, 0.62, 5.95, "accent", 0.12, ref=ref)  # monad
            B.door(seg[0], seg[1], t, w=1.15, h0=0.12, h1=2.85, ref=ref, transom_h=0.45)
            B.steps(seg[0], seg[1], t, w=1.7, top=0.24, nsteps=2, ref=ref)
    # ticket booth protrusion, south centre
    block(-1.5, 1.5, Y0 - 0.95, Y0, 3.9)
    g.box("roof", [0, 4.02, -(Y0 - 0.48)], [3.5, 0.22, 1.45])
    B.window([-1.5, Y0 - 0.95], [1.5, Y0 - 0.95], 0.5, 1.5, 1.15, 3.55, mullions=1, ref=[0, Y0])
    for sx in (-1.5, 1.5):
        B.window([sx, Y0 - 0.95], [sx, Y0], 0.5, 0.62, 1.15, 3.55, ref=[0, Y0])
    # west bay: paired windows S+N (off-centre east), 3 west end
    for y in (-FY, FY):
        seg = ([X0, y], [CX0, y])
        for x in (-16.6, -15.5, -13.4, -12.3):
            B.window(seg[0], seg[1], (x - X0) / (CX0 - X0), 0.85, 1.15, 3.35, ref=[-16, 0])
    seg = ([X0, -FY], [X0, FY])
    for yy in (-3.4, 0.0, 3.4):
        B.window(seg[0], seg[1], (yy + FY) / (2 * FY), 0.9, 1.15, 3.35, ref=[-16, 0])
    # east bay south: pedestrian door west, 2 overhead freight doors east
    seg = ([CX1, -FY], [X1, -FY])
    B.door(seg[0], seg[1], (11.6 - CX1) / (X1 - CX1), w=1.1, h0=0.12, h1=2.85,
           ref=[16, 0], transom_h=0.45)
    for x in (16.2, 20.6):
        t = (x - CX1) / (X1 - CX1)
        B.rect(seg[0], seg[1], t, 3.1, 0.12, 3.35, "trim", 0.06, ref=[16, 0])
        B.rect(seg[0], seg[1], t, 2.85, 0.2, 3.22, "accent", 0.09, ref=[16, 0])
        for hh in (0.95, 1.7, 2.45):
            B.rect(seg[0], seg[1], t, 2.85, hh, hh + 0.09, "trim", 0.11, ref=[16, 0])
        for dx in (-0.95, 0.0, 0.95):
            B.rect(seg[0], seg[1], (x + dx - CX1) / (X1 - CX1), 0.09, 0.2, 3.22,
                   "trim", 0.11, ref=[16, 0])
    # east bay north: single window west, overhead door, door east + shed ext.
    seg = ([CX1, FY], [X1, FY])
    B.window(seg[0], seg[1], (11.6 - CX1) / (X1 - CX1), 0.9, 1.15, 3.35, ref=[16, 0])
    t = (16.8 - CX1) / (X1 - CX1)
    B.rect(seg[0], seg[1], t, 3.1, 0.12, 3.35, "trim", 0.06, ref=[16, 0])
    B.rect(seg[0], seg[1], t, 2.85, 0.2, 3.22, "accent", 0.09, ref=[16, 0])
    for hh in (0.95, 1.7, 2.45):
        B.rect(seg[0], seg[1], t, 2.85, hh, hh + 0.09, "trim", 0.11, ref=[16, 0])
    B.door(seg[0], seg[1], (21.6 - CX1) / (X1 - CX1), w=1.1, h0=0.12, h1=2.85,
           ref=[16, 0], transom_h=0.45)
    block(20.7, 22.5, FY, FY + 0.85, 2.7)   # plywood shed extension (alteration)
    g.quad("roof", P([20.6, FY + 0.95], 2.72), P([22.6, FY + 0.95], 2.72),
           P([22.6, FY], 3.05), P([20.6, FY], 3.05), u=2, v=1)
    # east end single centred window; medallions on upper central ends
    seg = ([X1, -FY], [X1, FY])
    B.window(seg[0], seg[1], 0.5, 0.95, 1.15, 3.35, mullions=0, transom=True, ref=[16, 0])
    for x, ref in [(CX0, [0, 0]), (CX1, [0, 0])]:
        seg = ([x, Y0], [x, Y1])
        for yy in (-4.6, 4.6):
            B.disc(seg[0], seg[1], (yy - Y0) / (Y1 - Y0), 1.0, 5.95, "trim", 0.09, ref=ref)
            B.disc(seg[0], seg[1], (yy - Y0) / (Y1 - Y0), 0.58, 5.95, "accent", 0.12, ref=ref)
    # tall corbelled chimney, east/central junction north side
    g.box("wall", [CX1 + 0.55, (3.2 + CHIM) / 2, -4.35], [1.15, CHIM - 3.2, 1.15])
    g.box("wall", [CX1 + 0.55, CHIM - 0.55, -4.35], [1.45, 0.5, 1.45])   # corbel cap
    g.box("trim", [CX1 + 0.55, CHIM - 0.06, -4.35], [1.3, 0.14, 1.3])
    rotate(B)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Northern Pacific Railway Depot", GERS, B,
                [0.57, 0.29, 0.21, 1], [0.30, 0.28, 0.27, 1], [0.17, 0.20, 0.23, 1],
                CEAVE, CHIM,
                "Manual bespoke from nomination Section 7 text only (Photos PDF is NPS "
                "not-digitized placeholder). Red-brick 1.5-story central bay + 1-story "
                "flanks, low hipped roofs, tan belt courses, arched half-story windows, "
                "pent roof, NP medallions, ticket booth south, freight doors east bay, "
                "corbelled chimney; central eave 7.15m ridge 8.6m chimney 9.7m (heights "
                "estimated, Overture ML 3.72m ~ flank eave). Footprint 46.7x12.6m vs text "
                "145x40ft flagged. No generator, no photo textures.",
                texture="brick")
