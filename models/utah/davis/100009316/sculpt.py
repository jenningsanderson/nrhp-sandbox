#!/usr/bin/env python3
"""Leonard–Taylor House (94 East 500 North, Farmington). Evidence: Leonard-Taylor House, 94 E 500 N, Farmington Settlement Era MPS, period 1863-1878, Classical+Victorian, originally double-cell, rare stone building, expansion for polygamous family, Boston ivy on stone, porch previously removed (white lines around front door), shed/garage non-contributing (Utah NR Review Committee minutes 2023-05-18). Nomination undigitized at NPS; Mapillary panorama (creator rking, CC BY-SA 4.0, local cache only) shows 1.5-story stone house, side-gable brown roof, long south elevation to street with door/windows. Fenestration rhythm inferred from that view + double-cell form; identity_held.
MATCH: Point-in-footprint score 90, 0.0 m, 206 m2, 21.7x10.8 m; footprint certain, detail partly inferred, identity_held.
Frame u at ANG=0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never NRHP point. No procedural generator; explicit dimensions
from nomination Section 7/photos, sculpt_lib primitives only. Stages:
massing() / openings() / materials(); build() = final candidate."""
import math, sys
from pathlib import Path
REF = "100009316"; NAME = 'Leonard–Taylor House'; GERS = "6832c9ef-e197-4fc1-bc1a-14f4dc72427d"
ANG = 0; EAVE = 3.7; TOTAL = 6.6
WALL = [0.63, 0.56, 0.46, 1]; ROOF = [0.36, 0.27, 0.2, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "stone"
ANCHOR = (-111.8857051, 40.98842403333333)
FOOTPRINTS = [{"gersId": GERS, "version": 3, "outline": [[-111.8855529, 40.9884705], [-111.885754, 40.9884688], [-111.8857534, 40.9884284], [-111.8858098, 40.9884279], [-111.885809, 40.9883732], [-111.8855515, 40.9883754], [-111.8855529, 40.9884705]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("01030000000100000007000000301812e6acf85bc0c7478b33867e444047938b31b0f85bc0e58e4825867e44408854072fb0f85bc0033862d2847e44407c5e961bb1f85bc01b7a30ce847e444028603b18b1f85bc0161f5503837e44401fdb32e0acf85bc0e195c915837e4440301812e6acf85bc0c7478b33867e4440", *ANCHOR)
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
    a,b,c,d=U0+4.6,U1-0.3,V0+0.4,V1-0.4
    vol(s,a,b,c,d,3.7,6.5,axis="u")
    vol(s,U0+0.3,a+0.4,c+0.8,d-0.8,2.8,4.7,axis="u",over=0.25)  # stage-5 expansion mass differentiated, subordinate

def openings(s):
    a,b,c,d=U0+4.6,U1-0.3,V0+0.4,V1-0.4; g=R(a,b,c,d)
    W(s,g["S"],[0.5],1.25,0.35,2.75,"door")
    W(s,g["S"],[0.12,0.3,0.7,0.88],1.1,0.95,2.65)
    W(s,g["N"],[0.15,0.38,0.62,0.85],1.1,0.95,2.65)
    W(s,g["E"],[0.5],1.0,0.95,2.6); W(s,g["E"],[0.5],0.85,3.9,5.0)
    e=R(U0+0.3,a+0.4,c+0.8,d-0.8)
    W(s,e["S"],[0.3,0.7],1.05,0.9,2.5); W(s,e["W"],[0.5],1.0,0.9,2.5)
    s.chimney(a+2.0,CV,5.2,7.3,0.95); s.chimney(b-2.0,CV,5.2,7.3,0.95)  # full-scale chimneys

def materials(s):
    a,b,c,d=U0+4.6,U1-0.3,V0+0.4,V1-0.4
    s.band(a,b,c,d,0.0,0.5); s.band(a,b,c,d,3.4,3.7)
    s.steps(((a,c),(b,c)),0.5,2.0,0.4,2)
    s.band(U0+0.3,a+0.4,c+0.8,d-0.8,2.55,2.8,mat="trim",off=0.09)  # expansion junction band
    s.box(a-0.55,a-0.35,c+0.6,d-0.6,0,3.7,"trim")  # double-cell/expansion seam

def build():
    s = new_sculptor(); massing(s); openings(s); materials(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 3.7/ridge 6.5 m from Mapillary view proportions.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=3))
if __name__ == "__main__":
    main()
