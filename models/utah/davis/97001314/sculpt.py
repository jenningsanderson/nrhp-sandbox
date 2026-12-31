#!/usr/bin/env python3
"""Harris--Tingey House (269 E. Center St., Centerville).
Evidence: c.1869 one-story Classical stone hall-parlor, symmetrical facade, fieldstone uncoursed no quoins, small gable porch between front windows over central entry, sandstone lintels/sills, simple cornice, gable-end brick chimneys, rear brick/vinyl additions. Photo p.1 viewed (south facade, central gable porch).
MATCH: Point-in-footprint score 90, 0.0 m, 131 m2; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above, sculpt_lib primitives only. Stages: massing()/openings()/materials();
build() = final candidate. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF = "97001314"; NAME = 'Harris--Tingey House'; GERS = "915cdb18-5443-4ad4-8e31-d38e3cacd6b7"
ANG = 0; EAVE = 3.6; TOTAL = 5.8
WALL = [0.62, 0.58, 0.52, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "stone"
ANCHOR = (-111.87506166, 40.91735284)
FOOTPRINTS = [{"gersId": GERS, "version": 2, "outline": [[-111.8749788, 40.9173199], [-111.8749801, 40.9174111], [-111.8751491, 40.9174098], [-111.8751482, 40.9173449], [-111.8750985, 40.9173453], [-111.8750981, 40.917319], [-111.8749788, 40.9173199]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("010300000001000000070000005fac14a7fff75bc0293c0dbd6a754440a78988acfff75bc063be17ba6d754440ede75e7102f85bc0d40330af6d754440cf89986d02f85bc08253c48e6b754440d591239d01f85bc0d5511f926b754440ac12769b01f85bc0ed7f80b56a7544405fac14a7fff75bc0293c0dbd6a754440", *ANCHOR)
T, _th = uv_transform(ANG)
_loc = [(x * math.cos(_th) + y * math.sin(_th), -x * math.sin(_th) + y * math.cos(_th))
        for x, y in PTS]
U0 = min(p[0] for p in _loc); U1 = max(p[0] for p in _loc)
V0 = min(p[1] for p in _loc); V1 = max(p[1] for p in _loc)
CU = (U0 + U1) / 2; CV = (V0 + V1) / 2; Wd = U1 - U0; Dp = V1 - V0

def R(a, b, c, d):
    return {"S": ((a, c), (b, c)), "N": ((b, d), (a, d)),
             "E": ((b, c), (b, d)), "W": ((a, d), (a, c))}
def W(s, seg, ts, w, h0, h1, kind="rect"):
    for t in ts: s.win(seg, t, w, h0, h1, kind)
def vol(s, a, b, c, d, eave, ridge=None, axis="u", hip=False, inset=2.6, over=0.35):
    s.walls(a, b, c, d, 0, eave)
    if ridge:
        if hip: s.roof_hip(a, b, c, d, eave, ridge, inset, over=over)
        else: s.roof_gable(a, b, c, d, eave, ridge, axis=axis, over=over)
def flat(s, a, b, c, d, h):
    s.walls(a, b, c, d, 0, h)
    s.box(a - 0.12, b + 0.12, c - 0.12, d + 0.12, h - 0.28, h, "roof")
    s.band(a, b, c, d, h - 0.55, h, off=0.1)
def porch(s, a, b, c, d, deck, roofh, edge, cols, hip=True):
    s.box(a, b, c, d, 0, deck, "trim")
    for i in range(cols):
        t = i / max(1, cols - 1)
        u = a + 0.3 + (b - a - 0.6) * t; v = c + 0.3 + (d - c - 0.6) * t
        if edge == "S": s.column(u, c + 0.28, deck, roofh - 0.32, 0.11)
        elif edge == "N": s.column(u, d - 0.28, deck, roofh - 0.32, 0.11)
        elif edge == "W": s.column(a + 0.28, v, deck, roofh - 0.32, 0.11)
        else: s.column(b - 0.28, v, deck, roofh - 0.32, 0.11)
    if hip: s.roof_hip(a, b, c, d, roofh - 0.32, roofh + 0.55,
                       min(1.3, abs(b - a) / 3, abs(d - c) / 1.6), over=0.3)
    else: s.roof_gable(a, b, c, d, roofh - 0.32, roofh + 0.75, axis=("u" if edge in "EW" else "v"), over=0.3)

def new_sculptor():
    if not getattr(Builder, "_ut15_panelized", False):
        install_panelization(Builder, [True, 2.4]); Builder._ut15_panelized = True
    return UVSculptor(PTS, T, _th, gable_panel_step=2.2)

# main block rect (footprint subset where trace is merged/oversize)
A = U0 + Wd * 0.02; B = U0 + Wd * 0.98; C = V0 + Dp * 0.02; D = V0 + Dp * 0.98
def massing(s):
    vol(s, A, B, C, D, 3.6, 5.8, axis='u')
    vol(s, A+Wd*0.08, B-Wd*0.08, D-Dp*0.22, D, 2.59, 4.13, axis='u')  # rear lean-to/addition

def openings(s):
    g = R(A, B, C, D)
    W(s, g['S'], [0.5], 1.15, 0.25, 2.55, 'door')
    W(s, g['S'], [0.14, 0.86], 1.05, 0.95, 2.5, 'rect')  # facade row 1, dense regular bays
    W(s, g['N'], [0.16, 0.33, 0.5, 0.67, 0.84], 0.95, 0.95, 2.45, 'rect')
    W(s, g['E'], [0.16, 0.387, 0.613, 0.84], 0.95, 0.95, 2.45, 'rect')
    W(s, g['W'], [0.16, 0.387, 0.613, 0.84], 0.95, 0.95, 2.45, 'rect')
    s.chimney(U0+Wd*0.06, V0+Dp*0.5, 4.2, 6.35, 0.78)  # seated chimney
    s.chimney(U0+Wd*0.94, V0+Dp*0.5, 4.2, 6.35, 0.78)  # seated chimney

def materials(s):
    s.band(A, B, C, D, 0.0, 0.55); s.band(A, B, C, D, 3.22, 3.6)  # foundation + cornice bands
    porch(s, A+(B-A)*0.28, A+(B-A)*0.72, C-1.9, C+0.05, 0.55, 3.15, 'S', 3)  # open front porch
    s.steps(((A+(B-A)*0.5-1.0, C-1.9), (A+(B-A)*0.5+1.0, C-1.9)), 0.5, w=1.9, top=0.55, n=3)

def build():
    s = new_sculptor(); massing(s); openings(s); materials(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 3.6/total 5.8 m from Section 7 stories + photo proportions; Overture height 4.512678146362305.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=3, wall_color_from_stage=3))
if __name__ == "__main__":
    main()
