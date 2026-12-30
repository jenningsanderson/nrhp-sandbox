#!/usr/bin/env python3
"""MANUAL bespoke: St. Mark's Episcopal Church (95000900), Big Timber, 1895.
Read S7 + Photos pp.1,3,5,7,9,11 (captions 2,4,6,8,10,12; p.13 Dallman Hall
is the separate moved schoolhouse, NOT modeled).
Evidence: Gothic Revival cut-block native limestone mauve-gray, yellowish
stone window dressings, concrete water table with sloping top around base,
main nave rectangular, front gable roof wood shingles flush eaves on gable
ends, rectangular apse one-bay deep inset on southeast gable end with own
gable roof, northwest gable single bay with large circular window high in
gable in projecting stone surround, northeast elevation is the front: pair of
shallow gable-roof ells at corners of NE wall flanking 3-bay nave; NW ell =
vestibule, entrance pair of two-panel red wood doors in Gothic arch in its NE
gable end, inset triangular panel above with date/name, white molded surround;
SE ell projects from NE side of apse = sacristy, gable roof, brick flue-stack
where its roof meets main roof, single red 4-panel door in its NW side, small
stained window in NE gable; Gothic arch tops with yellowish stone
enframements/sills, brown-painted surrounds; SW side 4 bays each stained
window + apse SW window; principal window center of apse SE gable, 3-part with
round-arch transom. Plans in text: stone building 52x36 ft.
Footprint (OSM w336603244, named Saint Marks Episcopal Church): rotated
rectangle 18.0x7.9m, long axis NW-SE. Length fits nave+apse; width is nave
only -- NE ells project beyond footprint and apse inset is not in polygon,
flagged. 36ft width in text likely includes ells; nave width kept at
footprint 7.9m (photo gable width/eave ratio agrees). Heights: eave 4.8,
ridge 8.3, flue 9.0 by photo proportion; Overture ML 4.62m ~ eave only.
Local: u toward NW gable (EU), v toward NE front (EV).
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
 {'gersId':'f8bd0a4a-fceb-441c-b538-a22479132fa2','version':2,
  'outline':[[-109.9535592,45.8314643],[-109.9537089,45.8315881],[-109.9537872,45.8315421],[-109.9536375,45.8314183],[-109.9535592,45.8314643]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "95000900", "f8bd0a4a-fceb-441c-b538-a22479132fa2"
EU = (-0.648, 0.761); EV = (0.761, 0.648)   # NW, NE unit vectors (plan)
EAVE, RIDGE, TOTAL = 4.8, 8.3, 9.0
def T(u, v): return [u * EU[0] + v * EV[0], u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def gable_local(B, u0, u1, v0, v1, eave, top, axis="u", over=0.22):
    """Gable roof over local rectangle; axis u = ridge NW-SE, gables at u ends."""
    g = B.g
    if axis == "u":
        vm = (v0 + v1) / 2
        B.roof_quad("roof", (T(u0 - 0.06, v0 - over), eave), (T(u1 + 0.06, v0 - over), eave),
                    (T(u1 + 0.06, vm), top), (T(u0 - 0.06, vm), top))
        B.roof_quad("roof", (T(u1 + 0.06, v1 + over), eave), (T(u0 - 0.06, v1 + over), eave),
                    (T(u0 - 0.06, vm), top), (T(u1 + 0.06, vm), top))
        for u in (u0, u1):
            g.triangle("wall", P(T(u, v0), eave), P(T(u, v1), eave), P(T(u, vm), top))
    else:  # ridge along v, gables at v ends (ells)
        um = (u0 + u1) / 2
        B.roof_quad("roof", (T(u1 + over, v0 - 0.06), eave), (T(u1 + over, v1 + 0.06), eave),
                    (T(um, v1 + 0.06), top), (T(um, v0 - 0.06), top))
        B.roof_quad("roof", (T(u0 - over, v1 + 0.06), eave), (T(u0 - over, v0 - 0.06), eave),
                    (T(um, v0 - 0.06), top), (T(um, v1 + 0.06), top))
        for v in (v0, v1):
            g.triangle("wall", P(T(u0, v), eave), P(T(u1, v), eave), P(T(um, v), top))

def box_local(B, mat, u0, u1, v0, v1, h0, h1):
    c = T((u0 + u1) / 2, (v0 + v1) / 2)
    yaw = math.atan2(-EU[1], EU[0])
    B.g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [u1 - u0, h1 - h0, v1 - v0], yaw=yaw)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # nave u-5.5..9 (NW gable u=9), v-3.97..3.97; apse u-9..-5.5 inset v-2.6..2.6
    volumes = [
        # (u0,u1,v0,v1,eave,ridge,axis)
        (-5.5, 9.0, -3.97, 3.97, EAVE, RIDGE, "u"),      # nave
        (-9.0, -5.5, -2.6, 2.6, 4.4, 7.3, "u"),          # apse
        (5.9, 8.7, 3.97, 6.3, 3.55, 5.55, "v"),          # vestibule ell NE/NW
        (-8.7, -5.9, 2.6, 5.5, 3.55, 5.55, "v"),         # sacristy ell NE/SE
    ]
    for (u0, u1, v0, v1, eave, ridge, axis) in volumes:
        B.c = T((u0 + u1) / 2, (v0 + v1) / 2)
        for seg in [S(u0, v0, u1, v0), S(u1, v0, u1, v1),
                    S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.wall(seg[0], seg[1], eave, "wall", 0, 0)
            B.strip(seg[0], seg[1], 0, 0.65, "trim", 0.07)   # concrete water table
        gable_local(B, u0, u1, v0, v1, eave, ridge, axis)
    def lancet(seg, t, w=0.85, h0=1.75, h1=4.05):
        B.gothic(seg[0], seg[1], t, w, h0, h1)
    # SW nave side: 4 bays; apse SW window
    B.c = T(1.75, 0)
    sw = S(-5.5, -3.97, 9.0, -3.97)
    for u in (-3.6, -0.4, 2.8, 6.0):
        lancet(sw, (u + 5.5) / 14.5)
    lancet(S(-9.0, -2.6, -5.5, -2.6), 0.5, h1=3.8)
    # NE nave side: 3 bays between ells
    ne = S(9.0, 3.97, -5.5, 3.97)
    for u in (-3.2, 0.2, 3.6):
        lancet(ne, (9.0 - u) / 14.5)
    # NW gable: large circular window high, stone ring + cross mullions
    nw = S(9.0, -3.97, 9.0, 3.97)
    B.disc(nw[0], nw[1], 0.5, 1.75, 6.35, "accent", 0.08, ring=True, seg=20)
    B.disc(nw[0], nw[1], 0.5, 0.55, 6.35, "trim", 0.11, seg=12)
    B.rect(nw[0], nw[1], 0.5, 0.1, 5.55, 7.15, mat="trim", trim=False, mullions=0)
    B.rect(nw[0], nw[1], 0.5, 1.6, 6.3, 6.4, mat="trim", trim=False, mullions=0)
    # apse SE gable: principal 3-part window + round transom
    se = S(-9.0, 2.6, -9.0, -2.6)
    B.arch(se[0], se[1], 0.5, 1.5, 1.7, 4.55)
    B.disc(se[0], se[1], 0.5, 1.1, 5.35, "accent", 0.08, ring=True, seg=16)
    for t in (0.38, 0.62):
        B.rect(se[0], se[1], t, 0.09, 1.7, 4.3, mat="trim", trim=False, mullions=0)
    # vestibule ell: Gothic-arch red double doors NE gable, panel, steps
    B.c = T(7.3, 5.1)
    ve = S(5.9, 6.3, 8.7, 6.3)
    B.gothic(ve[0], ve[1], 0.5, 1.65, 0.85, 3.6)
    B.door(ve[0], ve[1], 0.5, w=1.45, h0=0.85, h1=3.05, double=True, transom=False)
    B.poly(ve[0], ve[1], 0.5, 1.5, [(-.5, 3.75), (.5, 3.75), (0, 4.55)], "trim", 0.08)
    B.steps(ve[0], ve[1], 0.5, w=2.0, top=0.85, n=4)
    lancet(S(8.7, 3.97, 8.7, 6.3), 0.5, w=0.7, h0=1.8, h1=3.6)   # ell NW side
    # sacristy ell: small stained window NE gable, red door NW side
    B.c = T(-7.3, 4.05)
    lancet(S(-8.7, 5.5, -5.9, 5.5), 0.5, w=0.75, h0=1.8, h1=3.7)
    sd = S(-5.9, 5.5, -5.9, 2.6)
    B.gothic(sd[0], sd[1], 0.5, 1.05, 0.55, 3.0)
    B.door(sd[0], sd[1], 0.5, w=0.95, h0=0.55, h1=2.55, transom=False)
    B.steps(sd[0], sd[1], 0.5, w=1.5, top=0.55, n=3)
    lancet(S(-8.7, 2.6, -8.7, 5.5), 0.5, w=0.7, h0=1.8, h1=3.6)   # ell SE side
    # brick flue-stack at sacristy/main roof intersection (accent = brick red)
    box_local(B, "accent", -6.45, -5.85, 3.1, 3.7, 5.2, TOTAL)
    box_local(B, "trim", -6.52, -5.78, 3.03, 3.77, TOTAL - 0.14, TOTAL)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "St. Mark's Episcopal Church", GERS, B,
                [0.71, 0.65, 0.61, 1], [0.46, 0.42, 0.38, 1], [0.38, 0.19, 0.16, 1],
                EAVE, TOTAL,
                "Manual bespoke from S7+Photos pp.1,3,5,7,9,11 viewed. Mauve-gray "
                "cut limestone, steep wood-shingle gable eave 4.8/ridge 8.3m, "
                "inset SE apse, NW circular gable window, NE vestibule+sacristy "
                "ells with red Gothic doors, brick flue 9.0m, concrete water "
                "table. Footprint is nave rectangle only; ells project beyond "
                "it (flagged). Dallman Hall not modeled. No generator, no "
                "photo textures.",
                texture="ashlar")
