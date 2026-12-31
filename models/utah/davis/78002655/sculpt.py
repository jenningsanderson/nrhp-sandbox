#!/usr/bin/env python3
"""Adams, Joseph, House (300 N. Adamswood Rd., Layton). Evidence: 1889-90 2-story brick T-form Queen Anne + 1-story shed addition; front facade 1st-floor double 2/2 windows in gable-end brick arch with tracery infill, 2nd-floor/dormer windows with raised brick corbelling; porch projects past front on 6 turned posts with bell/spindle fretwork, porch roof broken by projecting gable over steps with turned finial. Outbuildings not modelled. Photos viewed (front west-to-east; p.1 is wash house). Frame rotated -30 deg to diagonal trace, facade local west.
MATCH: Top candidate (66 m2 NE) rejected as outbuilding-scale; 2nd candidate 219 m2, score 17.5, 22.5 m diagonal trace west converging with 2-story T house size/orientation. Identity_held.
Frame u at ANG=-30 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never NRHP point. No procedural generator; explicit dimensions
from nomination Section 7/photos, sculpt_lib primitives only. Stages:
massing() / openings() / materials(); build() = final candidate."""
import math, sys
from pathlib import Path
REF = "78002655"; NAME = 'Adams, Joseph, House'; GERS = "f679bbbd-2887-4992-8b8e-6cc9a507b10c"
ANG = -30; EAVE = 6.5; TOTAL = 9.4
WALL = [0.56, 0.29, 0.21, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "brick"
ANCHOR = (-111.94608905, 41.065173325)
FOOTPRINTS = [{"gersId": GERS, "version": 2, "outline": [[-111.9460648, 41.065267], [-111.9462048, 41.0652131], [-111.9461128, 41.0650791], [-111.9459738, 41.0651341], [-111.9460648, 41.065267]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("0103000000010000000500000065f95f538cfc5bc0074147ab5a8844405ed4939e8efc5bc0a9e221e758884440ed94b31c8dfc5bc099130f8354884440dd77b1d58afc5bc05dad6e505688444065f95f538cfc5bc0074147ab5a884440", *ANCHOR)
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
    a,b,c,d=U0+1.4,U1-1.2,V0+1.0,V1-1.0
    vol(s,a,b,c,d,6.5,8.8,axis="v",over=0.25)  # stage-5 T-gables broken out, slab lowered
    vol(s,a,a+6.4,CV-3.4,CV+3.4,6.5,9.1,axis="u",over=0.25)
    vol(s,b-3.4,b,c+0.6,d-0.6,3.2,4.6,hip=True,inset=1.8)
    porch(s,U0-0.2,a+0.2,c+0.8,d-0.8,0.65,3.6,"W",6)

def openings(s):
    a,b,c,d=U0+1.4,U1-1.2,V0+1.0,V1-1.0; g=R(a,b,c,d)
    for h0,h1 in [(1.0,3.1),(4.1,6.1)]:
     W(s,g["W"],[0.16,0.38,0.62,0.84],1.2,h0,h1)
     W(s,g["N"],[0.18,0.42,0.66,0.88],1.15,h0,h1)
     W(s,g["S"],[0.18,0.42,0.66,0.88],1.15,h0,h1)
     W(s,g["E"],[0.25,0.55,0.85],1.15,h0,h1)
    W(s,g["W"],[0.5],1.35,0.65,3.2,"door")
    s.dormer(a+0.7,CV,"W",6.55,w=2.0,h=1.8,depth=1.9)  # dormer full scale
    s.chimney(b-2.2,d-1.4,7.4,9.5,0.7)

def materials(s):
    a,b,c,d=U0+1.4,U1-1.2,V0+1.0,V1-1.0
    s.band(a,b,c,d,0.0,0.65); s.band(a,b,c,d,3.55,3.8); s.band(a,b,c,d,6.2,6.5)
    s.brackets(((a,d-0.8),(a,c+0.8)),3.55,9)
    # projecting porch gable over steps + turned finial + fretwork rail
    s.roof_gable(U0-0.45,a+0.4,CV-1.7,CV+1.7,3.75,5.15,axis="u",over=0.28)
    s.cyl(U0+0.1,CV,0.22,5.0,5.35,mat="trim",seg=8); s.cone(U0+0.1,CV,0.24,5.3,6.25,mat="trim",seg=8)
    s.rail(((U0-0.05,CV+1.0),(U0-0.05,d-1.0)),0.65,1.55,7)
    for v in [c+1.1,CV-1.9,CV+1.9,d-1.1]: s.column(U0+0.05,v,0.65,3.35,0.12)  # turned porch posts
    s.steps(((U0-0.2,d-0.8),(U0-0.2,c+0.8)),0.5,2.3,0.65,4)
    s.rail(((U0-0.05,c+1.0),(U0-0.05,CV-1.0)),0.65,1.55,7)

def build():
    s = new_sculptor(); massing(s); openings(s); materials(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 6.5/ridge 9.4 m, 2-story photo proportions.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=3))
if __name__ == "__main__":
    main()
