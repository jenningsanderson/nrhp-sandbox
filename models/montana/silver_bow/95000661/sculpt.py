#!/usr/bin/env python3
"""MANUAL bespoke model: Socialist Hall, Butte (95000661).

Read nomination Section 7 (.cache-nrhp-text/95000661.txt) + viewed Photos
PDF pp.1,3,5,7 (east facade, pediment detail, north, south) and caption
pp.2,4,6,8. NOT the generic generator; no photo textures.
Evidence: 1916 two-story two-part commercial block, east primary facade
"clad with chocolate colored and beige brick", horizontal banding of
"four courses of beige brick with one recessed course of chocolate
brick", quoin detailing at both sides, four large six-over-six windows
with "beige segmental arches with chocolate brick eyebrows" and a
continuous sill, flanked by small four-over-four windows; sandstone
pediment projecting beyond parapet with circular clasped-hands logo,
"19"/"16" numerals and "Socialist Hall" panel; stone piers framing a
1950s-altered storefront, main door off-center toward south, hall door
against north pier, sign band across storefront (photo epoch: Fran
Johnson's Sport Shop; neon sign in text absent in photo, not modeled).
North elevation common brick, nine openings (six second floor, three
first) boarded; west three second-floor windows + two doors; south
seven openings; "roof is flat with built up roofing materials".
Footprint (Overture 2026-11-18.0, GERS fc841b41-bd2f-4ab4-83b1-
7ca02f7342e4): 30.2 x 9.2 m rectangle rotated 23.5 deg; short SE end
is the east facade, long NW side the north elevation. Local coords
u=along long axis to east end, v=across to north side.
Height: Overture 6.59 m is too low for storefront + high-ceiling hall
+ parapet; parapet 8.6 m from photo p.1 height/width ratio on the
9.19 m facade, pediment top 9.5 m (estimate, labeled).
Materials palette: wall=beige brick, accent=chocolate brick,
trim=sandstone/cream, roof=dark (roof + window glass + boarded dark).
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
from manual_lib import Builder, footprint, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'fc841b41-bd2f-4ab4-83b1-7ca02f7342e4','version':2,
  'outline':[[-112.5128878,45.9938892],[-112.5132462,45.9937802],[-112.5131983,45.9937041],[-112.5128398,45.9938131],[-112.5128878,45.9938892]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "95000661", "fc841b41-bd2f-4ab4-83b1-7ca02f7342e4"
PARAPET, PEDIMENT = 8.6, 9.5
U = (math.cos(math.radians(23.5)), math.sin(math.radians(23.5)))   # to east end
V = (-U[1], U[0])                                                  # to north side
HL, HW = 15.11, 4.6        # half length / half width from footprint

def pt(u, v):
    return [u * U[0] + v * V[0], u * U[1] + v * V[1]]

class SB(Builder):
    ref = None
    def outward(self, a, b):
        n, L = super().outward(a, b)
        if self.ref is not None:
            mid = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]
            if (mid[0] - self.ref[0]) * n[0] + (mid[1] - self.ref[1]) * n[1] < 0:
                n = [-n[0], -n[1]]
        return n, L

def build():
    pts, _ = footprint(GERS)
    B = SB(pts)
    # faces in local coords: east (v -HW..HW at u=HL), north, south, west
    E = (pt(HL, -HW), pt(HL, HW))
    N = (pt(HL, HW), pt(-HL, HW))
    S = (pt(-HL, -HW), pt(HL, -HW))
    W = (pt(-HL, HW), pt(-HL, -HW))
    for a, b in (E, N, S, W):
        B.ref = [0, 0]
        B.wall(a, b, 0.5, "roof", 0.0, 0.04)          # stone foundation / parch coat
        B.wall(a, b, PARAPET, "wall", 0.5, 0.0)
        B.strip(a, b, PARAPET - 0.18, PARAPET, "trim", 0.12)   # parapet cap
    B.ref = None
    # flat built-up roof, slightly below parapet
    B.roof_quad("roof", (pt(-HL, -HW), PARAPET - 0.25), (pt(HL, -HW), PARAPET - 0.25),
                (pt(HL, HW), PARAPET - 0.25), (pt(-HL, HW), PARAPET - 0.25))

    # ---- east primary facade ----
    B.ref = [0, 0]
    a, b = E
    # horizontal dichromatic banding, upper zone (sign band to parapet)
    h = 4.35
    while h < PARAPET - 0.35:
        B.strip(a, b, h, h + 0.13, "accent", 0.055)   # recessed chocolate course
        h += 0.52
    # quoin detailing: vertical chocolate strips with alternating blocks
    for t in (0.045, 0.955):
        B.poly(a, b, t, 0.85, [(-.5, 4.3), (.5, 4.3), (.5, PARAPET - 0.18),
                               (-.5, PARAPET - 0.18)], "accent", 0.07)
        for i in range(7):
            hh = 4.55 + i * 0.58
            B.poly(a, b, t, 0.85, [(-.5, hh), (.5, hh), (.5, hh + 0.26),
                                   (-.5, hh + 0.26)], "trim", 0.09)
    # four main six-over-six windows, segmental arches, continuous sill
    for v in (-2.45, -0.82, 0.82, 2.45):
        t = (v + HW) / (2 * HW)
        B.arch(a, b, t, 1.05, 4.95, 7.05, mat="roof", keystone=False)
        B.poly(a, b, t, 1.35, [(-.5, 7.02), (.5, 7.02), (.5, 7.22), (-.5, 7.22)],
               "accent", 0.10)                        # chocolate eyebrow
    B.strip(a, b, 4.72, 4.88, "accent", 0.10)         # continuous chocolate sill
    # flanking small four-over-four windows, jack arches
    for v in (-3.8, 3.8):
        t = (v + HW) / (2 * HW)
        B.rect(a, b, t, 0.62, 5.25, 6.75, mat="roof")
        B.poly(a, b, t, 0.85, [(-.5, 6.78), (.5, 6.78), (.5, 6.95), (-.5, 6.95)],
               "accent", 0.10)
    # sandstone pediment panel + arched top + clasped-hands disc + diamonds
    B.poly(a, b, 0.5, 5.0, [(-.5, 7.55), (.5, 7.55), (.5, 8.75), (-.5, 8.75)],
           "trim", 0.14)
    B.disc(a, b, 0.5, 2.3, 8.35, "trim", 0.14, seg=18)
    B.disc(a, b, 0.5, 1.25, 8.55, "accent", 0.18, seg=18)   # logo ring
    B.disc(a, b, 0.5, 0.85, 8.55, "trim", 0.21, seg=14)     # clasped hands field
    for v in (-1.95, 1.95):                                  # 19 / 16 numeral blocks
        t = (v + HW) / (2 * HW)
        B.poly(a, b, t, 0.95, [(-.5, 8.28), (.5, 8.28), (.5, 8.72), (-.5, 8.72)],
               "accent", 0.17)
    for v in (-2.25, 0.0, 2.25):                             # diamond separators
        t = (v + HW) / (2 * HW)
        B.poly(a, b, t, 0.34, [(0, 7.72), (.5, 7.92), (0, 8.12), (-.5, 7.92)],
               "accent", 0.17)
    B.poly(a, b, 0.5, 4.4, [(-.5, 7.68), (.5, 7.68), (.5, 7.76), (-.5, 7.76)],
           "accent", 0.16)                                   # inscription line (no lettering)
    # storefront: stone piers, sign band, large windows, two doors
    for t in (0.05, 0.95):
        B.poly(a, b, t, 0.95, [(-.5, 0.0), (.5, 0.0), (.5, 3.35), (-.5, 3.35)],
               "accent", 0.12)
    B.poly(a, b, 0.5, 2 * HW - 0.4, [(-.5, 3.35), (.5, 3.35), (.5, 4.28), (-.5, 4.28)],
           "trim", 0.13)                                     # 1950s sign band, blank
    B.poly(a, b, 0.5, 2 * HW - 0.4, [(-.5, 3.35), (.5, 3.35), (.5, 3.48), (-.5, 3.48)],
           "accent", 0.15)
    for v in (-2.7, 2.35):
        t = (v + HW) / (2 * HW)
        B.rect(a, b, t, 2.5, 0.75, 3.05, mat="roof", mullions=2)
    B.door(a, b, ( -0.65 + HW) / (2 * HW), w=1.05, h0=0.08, h1=2.75, transom=True)
    B.door(a, b, (3.45 + HW) / (2 * HW), w=0.85, h0=0.08, h1=2.6, transom=False)

    # ---- north elevation: common brick, boarded openings, billboard ----
    a, b = N   # t: 0 at east end -> 1 at west end; u = HL - t*2HL
    def t_n(u): return (HL - u) / (2 * HL)
    for u in (8.5, 4.5, 0.5, -3.5, -7.5, -11.5):      # six second-floor
        B.arch(a, b, t_n(u), 1.05, 4.9, 6.95, mat="trim")
    for u in (2.0, -4.0, -10.0):                      # three first-floor
        B.arch(a, b, t_n(u), 1.05, 1.25, 3.15, mat="trim")
    B.door(a, b, t_n(13.4), w=0.95, h0=0.08, h1=2.6, transom=False)  # NE door
    B.poly(a, b, t_n(11.8), 5.2, [(-.5, 4.55), (.5, 4.55), (.5, 7.45), (-.5, 7.45)],
           "accent", 0.14)
    B.poly(a, b, t_n(11.8), 4.8, [(-.5, 4.75), (.5, 4.75), (.5, 7.25), (-.5, 7.25)],
           "trim", 0.17)                               # billboard / mural panel p.5

    # ---- south elevation: seven openings, boarded ----
    a, b = S   # t: 0 at west -> 1 at east; u = -HL + t*2HL
    def t_s(u): return (u + HL) / (2 * HL)
    for u in (-12.0, -8.0, -4.0, 0.0, 4.0):
        B.arch(a, b, t_s(u), 1.05, 4.9, 6.95, mat="trim")
    for u in (-10.0, -5.0):
        B.arch(a, b, t_s(u), 1.05, 1.25, 3.15, mat="trim")

    # ---- west elevation: three upper windows, two doors ----
    a, b = W   # t: 0 north -> 1 south
    for t in (0.25, 0.5, 0.75):
        B.arch(a, b, t, 1.05, 4.9, 6.95, mat="trim")
    B.door(a, b, 0.16, w=0.95, h0=0.08, h1=2.6, transom=False)   # NW, boarded
    B.door(a, b, 0.84, w=0.95, h0=0.28, h1=2.75, transom=False)  # SW, cement stoop
    B.steps(a, b, 0.84, w=1.4, top=0.28, n=2)
    B.ref = None
    return B

if __name__ == "__main__":
    write_model(REF, "Socialist Hall", GERS, build(),
                [0.72, 0.60, 0.45, 1],    # beige brick (text)
                [0.30, 0.29, 0.28, 1],    # built-up roof / glass
                [0.34, 0.21, 0.16, 1],    # chocolate brick (text)
                PARAPET, PEDIMENT,
                "Manual model from nomination Section 7 + Photos pp.1,3,5,7; "
                "parapet 8.6m by photo height/width ratio on 9.19m east facade "
                "(Overture height 6.59m superseded as too low for storefront + "
                "hall + parapet), sandstone pediment to 9.5m. Dichromatic "
                "banded brick east facade, flat roof, boarded side openings.",
                texture="brick")
