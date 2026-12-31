#!/usr/bin/env python3
"""Eldredge, James and Jane, House (564 W 400 N, West Bountiful). Evidence: 1902 2.5-story brick Victorian Eclectic/Italianate, central block with projecting bays, sandstone/granite foundation, south porch with gable roof/decorated pediment/triple Tuscan columns, large transomed windows, semicircular gable opening, tripartite/bowed windows, truncated hip + intersecting gable + faceted hip roofs, hip dormers E/W, modillion course, dogtooth stringcourse. Rear frame additions, 2004 1-story east addition with Doric porch, carriage house behind (north). Photos p.1 viewed (south front). Merged trace: documented house modelled in south portion, east addition and north carriage as distinct lower volumes; trace not filled as one mass.
MATCH: Top candidate score 38.5, 1.5 m, 1001 m2 merged complex trace (house+additions+carriage), margin over 2nd (6.0); accepted as merged trace, modelled within it.
Frame u at ANG=0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never NRHP point. No procedural generator; explicit dimensions
from nomination Section 7/photos, sculpt_lib primitives only. Stages:
massing() / openings() / materials(); build() = final candidate."""
import math, sys
from pathlib import Path
REF = "05000595"; NAME = 'Eldredge, James and Jane, House'; GERS = "97e6c6ec-e671-47b0-b9ca-b8ebe67586c8"
ANG = 0; EAVE = 7.5; TOTAL = 10.8
WALL = [0.56, 0.29, 0.21, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "brick"
ANCHOR = (-111.89378151999999, 40.89452066)
FOOTPRINTS = [{"gersId": GERS, "version": 1, "outline": [[-111.8940575, 40.8943535], [-111.8937678, 40.8943532], [-111.8937675, 40.8944789], [-111.8936694, 40.8944788], [-111.8936465, 40.8944787], [-111.8936463, 40.8945608], [-111.8936689, 40.8945609], [-111.8937674, 40.894561], [-111.8937671, 40.8946902], [-111.8940568, 40.8946906], [-111.8940575, 40.8943535]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("0103000000010000000b00000096cff23c38f95bc015c8ec2c7a724440f2cddb7d33f95bc05689682a7a72444092ae997c33f95bc0253bdb487e724440e69b23e131f95bc0907b04487e724440d5eb168131f95bc0fbbb2d477e724440402c408031f95bc04d24e2f780724440f2bc0adf31f95bc0e2e3b8f880724440c84e2e7c33f95bc077a38ff980724440692fec7a33f95bc09e865e35857244400d31033a38f95bc0f184b9388572444096cff23c38f95bc015c8ec2c7a724440", *ANCHOR)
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
    a,b,c,d=U0+1.0,U0+15.0,V0+0.2,V0+16.2
    vol(s,a,b,c,d,7.5,10.2,axis="u",over=0.3)  # stage-5 intersecting gables, not hip slab
    vol(s,CU-2.7,CU+2.7,c-0.5,c+4.2,7.5,10.5,axis="v",over=0.3)  # prominent front gable
    vol(s,b-1.5,min(U1-4.5,b+7.0),V0+2.0,V0+11.0,3.0,4.6,hip=True,inset=2.2)  # east addition shortened/lowered
    vol(s,U0+2.5,U0+13.5,V1-9.5,V1-0.2,3.6,5.9,axis="u")  # carriage house distinct, lower
    s.cyl(b-2.2,c+0.6,2.3,0,7.5); s.cone(b-2.2,c+0.6,2.7,7.5,9.6,seg=10)
    s.cyl(a+2.2,c+0.6,2.3,0,7.5); s.cone(a+2.2,c+0.6,2.7,7.5,9.6,seg=10)
    porch(s,CU-4.5,CU+1.5,c-0.1,c+2.6,0.7,3.9,"S",5)

def openings(s):
    a,b,c,d=U0+1.0,U0+15.0,V0+0.2,V0+16.2; g=R(a,b,c,d)
    for h0,h1 in [(1.0,3.1),(4.3,6.4)]:
     W(s,g["S"],[0.14,0.32,0.5,0.68,0.86],1.25,h0,h1)
     W(s,g["N"],[0.15,0.35,0.55,0.75,0.92],1.15,h0,h1)
     W(s,g["E"],[0.18,0.42,0.66,0.88],1.15,h0,h1)
     W(s,g["W"],[0.18,0.42,0.66,0.88],1.15,h0,h1)
    W(s,g["S"],[0.5],1.5,0.7,3.3,"door")
    s.dormer(a+0.8,CV-2,"W",7.6,w=1.6,h=1.6,depth=1.6)
    s.dormer(b-0.8,CV-2,"E",7.6,w=1.6,h=1.6,depth=1.6)
    s.chimney(CU-3,CV+2,7.0,10.9,0.75); s.chimney(CU+3,CV+4,7.0,10.9,0.75)  # grounded, slimmer
    W(s,((CU-2.7,c-0.5),(CU+2.7,c-0.5)),[0.5],1.7,8.1,9.5,"disc")  # semicircular gable opening
    W(s,((CU-2.7,c-0.5),(CU+2.7,c-0.5)),[0.22,0.5,0.78],1.05,4.3,6.6)  # tripartite front windows
    e=R(b-1.5,min(U1-4.5,b+7.0),V0+2.0,V0+11.0)
    W(s,e["S"],[0.25,0.55,0.85],1.4,0.9,2.7); W(s,e["E"],[0.3,0.7],1.3,0.9,2.7)
    k=R(U0+2.5,U0+13.5,V1-9.5,V1-0.2)
    W(s,k["S"],[0.5],2.6,0.2,3.0,"door"); W(s,k["S"],[0.15,0.85],1.1,1.2,2.8)
    W(s,k["N"],[0.25,0.5,0.75],1.1,1.2,2.8)

def materials(s):
    a,b,c,d=U0+1.0,U0+15.0,V0+0.2,V0+16.2
    s.band(a,b,c,d,0.0,0.7); s.band(a,b,c,d,3.85,4.1); s.band(a,b,c,d,7.15,7.5)
    s.brackets(((a,c),(b,c)),7.45,14); s.steps(((CU-4.5,c-0.1),(CU+1.5,c-0.1)),0.5,2.4,0.7,4)

def build():
    s = new_sculptor(); massing(s); openings(s); materials(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 7.5/ridge 10.5 m, chimneys 11.2 m, from 2.5-story photo proportions.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=3))
if __name__ == "__main__":
    main()
