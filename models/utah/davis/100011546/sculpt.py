#!/usr/bin/env python3
"""Smith, Jesse Wells and Miriam, House (93 East 200 North, Farmington). Evidence: Smith, Jesse Wells and Miriam, House, 93 E 200 N, Farmington Settlement Era MPS (1847-1896), listed Mar 2025. Nomination undigitized at NPS and no SHPO form found; Mapillary panorama (creator rking, CC BY-SA 4.0, local cache only) shows ivy-covered 2-story house behind trees with south porch and gable roof on corner lot. Modelled as stone 2-story cross-gable with south porch following MPS settlement-era form + that view; fenestration inferred. Identity_held.
MATCH: Point-in-footprint score 90, 0.0 m, 141 m2 L-trace; footprint certain, form partly inferred, identity_held.
Frame u at ANG=0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never NRHP point. No procedural generator; explicit dimensions
from nomination Section 7/photos, sculpt_lib primitives only. Stages:
massing() / openings() / materials(); build() = final candidate."""
import math, sys
from pathlib import Path
REF = "100011546"; NAME = 'Smith, Jesse Wells and Miriam, House'; GERS = "91840e88-939d-49b4-a8d8-99b753a34b9f"
ANG = 0; EAVE = 5.4; TOTAL = 8.0
WALL = [0.63, 0.56, 0.46, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "stone"
ANCHOR = (-111.885672975, 40.98395265)
FOOTPRINTS = [{"gersId": GERS, "version": 3, "outline": [[-111.8856034, 40.9838878], [-111.8856037, 40.9839857], [-111.8856613, 40.9839856], [-111.8856615, 40.9840213], [-111.8857473, 40.9840212], [-111.8857469, 40.9839159], [-111.8856799, 40.983916], [-111.8856798, 40.9838877], [-111.8856034, 40.9838878]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("010300000001000000090000007d0ee2b9adf85bc079f71109f07d4440dd2d24bbadf85bc0a79d503ef37d44404db5bbacaef85bc012de793df37d4440e27492adaef85bc0a108f368f47d44404d817115b0f85bc00c491c68f47d44402302c413b0f85bc0d841caf4f07d44405f4ebffaaef85bc06d01a1f5f07d444095ee53faaef85bc0e4373b08f07d44407d0ee2b9adf85bc079f71109f07d4440", *ANCHOR)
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
    a,b,c,d=U0+0.3,U1-0.3,V0+0.3,CV+1.2
    vol(s,a,b,c,d,5.4,7.6,axis="u",over=0.25)  # stage-5 regression only: form inferred, evidence still missing
    vol(s,U0+0.3,CU+1.2,CV+0.4,V1-0.3,5.0,7.1,axis="v",over=0.25)
    porch(s,CU-3.4,CU+3.4,V0-0.1,c+0.1,0.55,3.3,"S",6)

def openings(s):
    a,b,c,d=U0+0.3,U1-0.3,V0+0.3,CV+1.2; g=R(a,b,c,d)
    for h0,h1 in [(0.95,2.8),(3.7,5.15)]:
     W(s,g["S"],[0.14,0.32,0.68,0.86],1.1,h0,h1)
     W(s,g["N"],[0.18,0.42,0.66,0.88],1.05,h0,h1)
     W(s,g["E"],[0.3,0.7],1.05,h0,h1); W(s,g["W"],[0.3,0.7],1.05,h0,h1)
    W(s,g["S"],[0.5],1.25,0.55,2.9,"door")
    e=R(U0+0.3,CU+1.2,CV+0.4,V1-0.3)
    W(s,e["N"],[0.22,0.5,0.78],1.05,0.95,2.8); W(s,e["N"],[0.3,0.7],0.95,3.7,5.0)  # rear elevation no longer blank (inferred rhythm)
    W(s,e["E"],[0.35,0.7],1.0,0.95,2.8); W(s,e["W"],[0.35,0.7],1.0,0.95,2.8)
    s.chimney(CU+2.4,CV,6.6,8.4,0.85)

def materials(s):
    a,b,c,d=U0+0.3,U1-0.3,V0+0.3,CV+1.2
    s.band(a,b,c,d,0.0,0.55); s.band(a,b,c,d,5.1,5.4)
    s.steps(((a,c),(b,c)),0.5,2.2,0.55,3)
    s.rail(((CU-3.2,V0+0.05),(CU-0.9,V0+0.05)),0.55,1.45,8); s.rail(((CU+0.9,V0+0.05),(CU+3.2,V0+0.05)),0.55,1.45,8)

def build():
    s = new_sculptor(); massing(s); openings(s); materials(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 5.4/ridge 7.9 m from Mapillary view proportions.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=3))
if __name__ == "__main__":
    main()
