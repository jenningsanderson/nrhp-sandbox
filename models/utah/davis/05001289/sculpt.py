#!/usr/bin/env python3
"""Ford, Joseph N. and Algie, House (1394 N. Main St., Centerville). Evidence: 1909 1.5-story Arts & Crafts/Craftsman bungalow facing west, modified rectangular plan, stone foundation, brick 1st floor, half-timber+roughcast stucco gable/dormers, combination hip/gable roof with gable end spanning front width above full-width front porch, dormers N/S, exposed notched rafters, square Craftsman porch columns on stone foundation paired at corners/entry, half-timbered front gable with 3 windows, door with sidelights shifted south, projecting + central chimneys north. Photos p.1 viewed (west front).
MATCH: Top candidate (47 m2 fragment north) rejected as too small/fragment; 2nd candidate 91 m2, score 35.2, 4.8 m, 11.3x8.1 m depth>width converges with west-facing bungalow set back from Main. Trace appears split, so identity_held; modelled within chosen trace.
Frame u at ANG=0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never NRHP point. No procedural generator; explicit dimensions
from nomination Section 7/photos, sculpt_lib primitives only. Stages:
massing() / openings() / materials(); build() = final candidate."""
import math, sys
from pathlib import Path
REF = "05001289"; NAME = 'Ford, Joseph N. and Algie, House'; GERS = "8cefdd12-91a0-44e8-8323-6077a27ab5be"
ANG = 0; EAVE = 3.3; TOTAL = 6.0
WALL = [0.62, 0.34, 0.24, 1]; ROOF = [0.42, 0.3, 0.22, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "brick"
ANCHOR = (-111.878389375, 40.9364828)
FOOTPRINTS = [{"gersId": GERS, "version": 2, "outline": [[-111.8784567, 40.9364467], [-111.8783226, 40.936446], [-111.8783221, 40.9365189], [-111.8784561, 40.9365196], [-111.8784567, 40.9364467]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("01030000000100000005000000ef5c73a238f85bc03b79477cdd7744409d95fe6f36f85bc0293c6876dd774440a9b6e56d36f85bc0ffcaefd9df774440301eef9f38f85bc01008cfdfdf774440ef5c73a238f85bc03b79477cdd774440", *ANCHOR)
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
    a,b,c,d=U0+2.1,U1-0.2,V0+0.2,V1-0.2
    vol(s,a,b,c,d,3.3,5.6,axis="u",over=0.25)
    porch(s,U0+0.1,a,c+0.1,d-0.1,0.6,3.0,"W",6)

def openings(s):
    a,b,c,d=U0+2.1,U1-0.2,V0+0.2,V1-0.2; g=R(a,b,c,d)
    W(s,g["W"],[0.68],1.3,0.6,2.8,"door"); W(s,g["W"],[0.2,0.42,0.9],1.35,0.95,2.65)
    W(s,g["N"],[0.2,0.5,0.8],1.15,0.95,2.6); W(s,g["S"],[0.2,0.5,0.8],1.15,0.95,2.6)
    W(s,g["E"],[0.3,0.7],1.15,0.95,2.6)
    s.dormer(CU+1.2,d-0.7,"N",3.5,w=1.7,h=1.5,depth=1.7)
    s.dormer(CU+1.2,c+0.7,"S",3.5,w=1.7,h=1.5,depth=1.7)
    # stage-5: half-timber + roughcast front gable (cream panel, dark
    # timber strips) carrying the documented 3-window group
    s.box(a-0.1,a-0.01,c+0.9,d-0.9,3.3,4.75,"trim")
    for v in [c+1.1,CV-1.4,CV,CV+1.4,d-1.1]:
        s.box(a-0.16,a-0.1,v-0.09,v+0.09,3.3,4.75,"accent")
    s.box(a-0.16,a-0.1,c+0.9,d-0.9,3.95,4.12,"accent")
    W(s,((a-0.18,c+1.2),(a-0.18,d-1.2)),[0.25,0.5,0.75],1.0,3.55,4.65)
    s.chimney(a+2.2,d-0.5,4.0,6.1,0.6); s.chimney(CU+1.5,CV,4.8,6.3,0.58)  # scaled down

def materials(s):
    a,b,c,d=U0+2.1,U1-0.2,V0+0.2,V1-0.2
    s.band(a,b,c,d,0.0,0.6); s.band(a,b,c,d,3.05,3.3)
    s.brackets(((a,d),(a,c)),3.25,8)
    for v in [c+0.45,c+0.85,d-0.85,d-0.45]: s.column(U0+0.45,v,0.6,2.75,0.13)  # paired square porch columns at corners
    s.band(CU+0.3,CU+2.1,c+0.2,c+1.6,3.45,3.62,mat="trim",off=0.1); s.band(CU+0.3,CU+2.1,d-1.6,d-0.2,3.45,3.62,mat="trim",off=0.1)  # dormer roughcast trim; s.steps(((U0+0.1,d-0.1),(U0+0.1,c+0.1)),0.32,2.2,0.6,3)

def build():
    s = new_sculptor(); massing(s); openings(s); materials(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 3.3/ridge 5.9 m from 1.5-story photo proportions.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=3))
if __name__ == "__main__":
    main()
