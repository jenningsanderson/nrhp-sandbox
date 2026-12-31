#!/usr/bin/env python3
"""Richards House (386 N. 100 East, Farmington). Evidence: c.1860 1-story 3-room stone T-plan, multicolored random-rubble igneous stone, plain cornice/frieze, flat wood lintels/sills, square bays, 6/6 sash; front porch hipped canopy full length of west side of T trunk on round wood columns+brackets (post-1890); 1-story frame hipped wing east+south of trunk (post-1890). Facade west. Photos p.1 viewed (west front, stone + porch).
MATCH: Nearest candidate score 22.0, 18.0 m, 199 m2 west of NRHP point with T-like notched outline converging with plan; east candidate (236 m2) rejected as plainer rectangle across 100 E. Below 34, identity_held.
Frame u at ANG=0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never NRHP point. No procedural generator; explicit dimensions
from nomination Section 7/photos, sculpt_lib primitives only. Stages:
massing() / openings() / materials(); build() = final candidate."""
import math, sys
from pathlib import Path
REF = "77001303"; NAME = 'Richards House'; GERS = "bec5cb5f-7517-4d46-a591-3bb89e38733c"
ANG = 0; EAVE = 3.5; TOTAL = 5.9
WALL = [0.63, 0.56, 0.46, 1]; ROOF = [0.38, 0.29, 0.21, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "stone"
ANCHOR = (-111.88498725, 40.986690233333334)
FOOTPRINTS = [{"gersId": GERS, "version": 3, "outline": [[-111.8848993, 40.9866324], [-111.884898, 40.9867721], [-111.8850697, 40.986773], [-111.8850706, 40.9866657], [-111.8849928, 40.9866653], [-111.8849931, 40.9866329], [-111.8848993, 40.9866324]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("010300000001000000070000003670ac30a2f85bc0459671f8497e4440ef92382ba2f85bc0790d558c4e7e44408e0b62fba4f85bc0b4c9e1934e7e4440ac6928ffa4f85bc0e0cac80f4b7e4440834cd7b8a3f85bc08ccc6d0c4b7e4440e26b19baa3f85bc02d54a3fc497e44403670ac30a2f85bc0459671f8497e4440", *ANCHOR)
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
    a,b,c,d=U0+0.3,CU+1.4,V0+1.2,V1-0.3
    vol(s,a,b,c,d,3.5,5.3,axis="v",over=0.25)  # stage-5 roof bulk reduced
    vol(s,CU-0.4,U1-0.3,CV-3.4,CV+3.4,3.2,4.7,hip=True,inset=2.4,over=0.25)
    porch(s,U0-0.9,a+0.1,c+0.3,d-0.3,0.45,3.1,"W",7)

def openings(s):
    a,b,c,d=U0+0.3,CU+1.4,V0+1.2,V1-0.3; g=R(a,b,c,d)
    W(s,g["W"],[0.5],1.2,0.45,2.75,"door"); W(s,g["W"],[0.16,0.84],1.1,0.85,2.6)
    W(s,g["N"],[0.3,0.7],1.05,0.85,2.6); W(s,g["S"],[0.3,0.7],1.05,0.85,2.6)
    e=R(CU-0.4,U1-0.3,CV-3.4,CV+3.4)
    W(s,e["E"],[0.25,0.55,0.85],1.05,0.85,2.5)
    W(s,e["N"],[0.3,0.7],1.05,0.85,2.5); W(s,e["S"],[0.3,0.7],1.05,0.85,2.5)
    s.chimney(CU-1.6,CV+2.6,4.8,6.4,0.8)

def materials(s):
    a,b,c,d=U0+0.3,CU+1.4,V0+1.2,V1-0.3
    s.band(a,b,c,d,0.0,0.5); s.band(a,b,c,d,3.2,3.5)
    for h in [0.85,1.55,2.25,2.9]:  # frame wing siding courses vs stone trunk
        s.band(CU-0.4,U1-0.3,CV-3.4,CV+3.4,h,h+0.15,mat="trim",off=0.07)
    for v in [c+0.7,CV-1.8,CV,CV+1.8,d-0.7]: s.column(U0-0.55,v,0.45,2.85,0.14)  # round porch columns
    s.brackets(((a,d-0.3),(a,c+0.3)),3.05,9)
    s.steps(((U0-0.9,d-0.3),(U0-0.9,c+0.3)),0.5,2.0,0.45,3)

def build():
    s = new_sculptor(); massing(s); openings(s); materials(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 3.5/ridge 5.8 m, 1-story photo proportions.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=3))
if __name__ == "__main__":
    main()
