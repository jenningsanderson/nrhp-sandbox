#!/usr/bin/env python3
"""Barnes, John R., House (10 S. 100 West, Kaysville). Evidence: c.1869 adobe + c.1876 2-story red-brick double-pen 4-bay facade + early-1890s west rear Queen Anne/Classical addition, sprawling; 1890s section rectangular with half-octagon turret north facade very low-pitched roof, flat/segmental/half-round turret window heads, hipped wall dormer bracketed cornice over front porch, small pediment door bay, classical porch columns, balconied entrance portico east, frame bay north, cement quoins/round-arch hoods, Greek Revival cornice return on 1876 section. Photos p.1 viewed (turret + porch).
MATCH: Top candidate (68 m2 square east) rejected as fragment/too small for sprawling house; 2nd candidate 202 m2 L-trace west, score 25.1, 14.9 m, converging with east block + west rear addition. Identity_held.
Frame u at ANG=0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never NRHP point. No procedural generator; explicit dimensions
from nomination Section 7/photos, sculpt_lib primitives only. Stages:
massing() / openings() / materials(); build() = final candidate."""
import math, sys
from pathlib import Path
REF = "82004121"; NAME = 'Barnes, John R., House'; GERS = "46842567-f626-4e89-b7b2-a6a539455252"
ANG = 0; EAVE = 6.6; TOTAL = 9.8
WALL = [0.56, 0.29, 0.21, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "brick"
ANCHOR = (-111.94083805, 41.034645975000004)
FOOTPRINTS = [{"gersId": GERS, "version": 2, "outline": [[-111.9409462, 41.0345786], [-111.9407102, 41.034581], [-111.9407122, 41.0346963], [-111.9408007, 41.0346954], [-111.9408002, 41.0346691], [-111.9408941, 41.0346682], [-111.9408936, 41.0346399], [-111.9409472, 41.0346393], [-111.9409462, 41.0345786]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("01030000000100000009000000e912697638fc5bc01c1252126d844440df008e9834fc5bc0100874266d844440af7cf1a034fc5bc067e5a8ed7084444073a3231436fc5bc02b291ce6708444407fc40a1236fc5bc044577d0970844440f51fe39b37fc5bc0089bf001708444400141ca9937fc5bc080d18a146f844440d1d09a7a38fc5bc00354820f6f844440e912697638fc5bc01c1252126d844440", *ANCHOR)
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
    if not getattr(Builder, "_ut11_panelized", False):
        install_panelization(Builder, [True, 2.4]); Builder._ut11_panelized = True
    return UVSculptor(PTS, T, _th, gable_panel_step=2.2)

def massing(s):
    a,b,c,d=CU+0.8,U1-0.3,V0+0.4,V1-2.2
    vol(s,a,b,c,d,6.2,8.5,axis="v",over=0.25)
    vol(s,U0+0.3,CU+1.4,V0+1.2,V1-0.6,6.6,8.9,hip=True,inset=3.0,over=0.25)  # stage-5 roof slab lowered
    s.cyl(CU-2.0,V1-1.1,2.35,0,7.6,seg=8); s.cone(CU-2.0,V1-1.1,2.75,7.6,9.8,seg=8)
    porch(s,U0+1.2,CU+0.8,V1-1.0,V1+0.9,0.65,3.7,"N",6)
    porch(s,b-0.1,U1+1.3,c+2.0,d-2.0,0.65,3.6,"E",4)

def openings(s):
    for rect in [R(CU+0.8,U1-0.3,V0+0.4,V1-2.2),R(U0+0.3,CU+1.4,V0+1.2,V1-0.6)]:
     for h0,h1 in [(1.0,3.2),(4.2,6.1)]:
      W(s,rect["N"],[0.15,0.38,0.62,0.86],1.12,h0,h1,"arch")
      W(s,rect["S"],[0.15,0.38,0.62,0.86],1.1,h0,h1)
      W(s,rect["E"],[0.22,0.5,0.78],1.1,h0,h1)
      W(s,rect["W"],[0.22,0.5,0.78],1.1,h0,h1)
    W(s,((U0+1.2,V1-1.0),(CU+0.8,V1-1.0)),[0.45],1.4,0.65,3.3,"door")
    s.dormer(CU-3.6,V1-1.05,"N",6.6,w=2.4,h=1.8,depth=1.9)  # hipped wall dormer over porch, full scale
    s.pyramid(CU-3.6,V1-0.2,1.5,1.25,8.4,9.35)
    s.chimney(U0+2.4,CV,8.2,10.1,0.8); s.chimney(U1-2.2,CV-1.0,7.8,9.7,0.75)

def materials(s):
    s.band(U0+0.3,CU+1.4,V0+1.2,V1-0.6,0.0,0.65)
    s.band(CU+0.8,U1-0.3,V0+0.4,V1-2.2,5.9,6.2)
    s.brackets(((U0+1.2,V1-1.0),(CU+0.8,V1-1.0)),3.65,9)
    # half-octagon turret detail: arched heads + trim rings
    W(s,((CU-4.1,V1+0.75),(CU+0.1,V1+0.75)),[0.2,0.5,0.8],1.0,1.1,3.3,"arch")
    W(s,((CU-4.1,V1+0.75),(CU+0.1,V1+0.75)),[0.2,0.5,0.8],1.0,4.3,6.3,"arch")
    s.cyl(CU-2.0,V1-1.1,2.42,3.55,3.8,mat="trim",seg=8); s.cyl(CU-2.0,V1-1.1,2.42,7.35,7.6,mat="trim",seg=8)
    # pedimented door bay + classical porch columns
    s.roof_gable(U0+2.2,U0+4.6,V1-1.15,V1+0.5,3.55,4.7,axis="v",over=0.25)
    for u in [U0+1.7,U0+3.4,CU-1.2,CU+0.3]: s.column(u,V1+0.55,0.65,3.4,0.16)
    s.steps(((U0+1.2,V1+0.9),(CU+0.8,V1+0.9)),0.45,2.3,0.65,4)

def build():
    s = new_sculptor(); massing(s); openings(s); materials(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 6.6/hip 9.4 m, turret cone 9.8 m, photo proportions.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=3))
if __name__ == "__main__":
    main()
