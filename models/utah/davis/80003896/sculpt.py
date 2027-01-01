#!/usr/bin/env python3
"""Randall, Melvin Harley, House (390 E. Porter Lane, Centerville). Evidence: c.1875 2-story stone hall-and-parlor, 2 rooms wide, symmetrical door-window-door facade 1st floor, matching 6/6 windows no center opening 2nd floor, 1-story frame rear addition forming H plan, undecorated cornice/lintels, plain pilaster door surround, wall under cross gable set back creating narrow porch, later utility/bath addition west, aluminum siding on frame section. Photos p.1 viewed (from NE). Facade north.
MATCH: Point-in-footprint score 90, 0.0 m, 246 m2; accepted.
Frame u at ANG=0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never NRHP point. No procedural generator; explicit dimensions
from nomination Section 7/photos, sculpt_lib primitives only. Stages:
massing() / openings() / materials(); build() = final candidate."""
import math, sys
from pathlib import Path
REF = "80003896"; NAME = 'Randall, Melvin Harley, House'; GERS = "a3251257-2bd4-4b28-acec-3a55ebd74499"
ANG = 0; EAVE = 6.0; TOTAL = 8.5
WALL = [0.63, 0.56, 0.46, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "stone"
ANCHOR = (-111.87275856666668, 40.91277813333333)
FOOTPRINTS = [{"gersId": GERS, "version": 2, "outline": [[-111.8728896, 40.9128485], [-111.8728882, 40.9127634], [-111.8727497, 40.9127647], [-111.872749, 40.9127201], [-111.8726364, 40.9127212], [-111.8726385, 40.9128509], [-111.8728896, 40.9128485]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("010300000001000000070000002f41576cddf75bc0f1d93a38d87444401e047866ddf75bc02efe5b6ed574444001c68e21dbf75bc0bcb84379d574444078279f1edbf75bc070f32103d474444026d35746d9f75bc0d52e5c0cd4744440c0ae264fd9f75bc0e5cf5c4cd87444402f41576cddf75bc0f1d93a38d8744440", *ANCHOR)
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
    a,b,c,d=U0+0.3,U1-1.0,CV-1.2,V1-0.3
    vol(s,a,b,c,d,6.0,8.4,axis="u")
    vol(s,CU-0.6,U1-0.3,V0+0.3,CV+0.6,3.3,5.5,axis="u",over=0.25)  # stage-5 rear H addition pitched gable, not flat-ish
    porch(s,CU-3.2,CU+3.2,d-0.1,V1+0.9,0.55,3.4,"N",5)

def openings(s):
    a,b,c,d=U0+0.3,U1-1.0,CV-1.2,V1-0.3; g=R(a,b,c,d)
    W(s,g["N"],[0.16,0.84],1.25,0.55,2.95,"door"); W(s,g["N"],[0.5],1.25,0.9,2.9)  # door-window-door rhythm sharpened
    W(s,g["N"],[0.16,0.5,0.84],1.1,3.8,5.6)
    W(s,g["S"],[0.15,0.38,0.62,0.85],1.1,0.95,2.8)
    W(s,g["S"],[0.15,0.38,0.62,0.85],1.1,3.8,5.6)
    W(s,g["E"],[0.3,0.7],1.05,0.95,2.8); W(s,g["W"],[0.3,0.7],1.05,0.95,2.8)
    W(s,g["E"],[0.5],0.95,3.8,5.6); W(s,g["W"],[0.5],0.95,3.8,5.6)
    e=R(CU-0.6,U1-0.3,V0+0.3,CV+0.6)
    W(s,e["S"],[0.2,0.5,0.8],1.05,0.85,2.5); W(s,e["E"],[0.35,0.7],1.0,0.85,2.5)
    s.chimney(a+2.4,CV+2.6,7.2,8.9,0.8); s.chimney(b-2.4,CV+2.6,7.2,8.9,0.8)

def materials(s):
    a,b,c,d=U0+0.3,U1-1.0,CV-1.2,V1-0.3
    s.band(a,b,c,d,0.0,0.55); s.band(a,b,c,d,5.7,6.0)
    for h in [0.85,1.55,2.25,2.9]:  # aluminum siding courses on frame rear section
        s.band(CU-0.6,U1-0.3,V0+0.3,CV+0.6,h,h+0.15,mat="trim",off=0.07)
    for uc in [a+0.16*(b-a),a+0.84*(b-a)]:  # plain pilaster door surrounds
        s.box(uc-0.95,uc-0.72,d-0.02,d+0.16,0.5,3.1,"trim")
        s.box(uc+0.72,uc+0.95,d-0.02,d+0.16,0.5,3.1,"trim")
        s.box(uc-0.95,uc+0.95,d-0.02,d+0.16,2.95,3.15,"trim")
    s.roof_gable(CU-3.2,CU+3.2,d-0.1,V1+0.9,3.25,4.6,axis="v",over=0.28)  # narrow cross-gable porch cover
    s.steps(((CU-3.2,V1+0.9),(CU+3.2,V1+0.9)),0.5,2.2,0.55,3)

def build():
    s = new_sculptor(); massing(s); openings(s); materials(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 6.0/ridge 8.4 m, 2-story photo proportions.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=3))
if __name__ == "__main__":
    main()
