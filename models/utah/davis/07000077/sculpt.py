#!/usr/bin/env python3
"""Mills--Hancock House (571 S. 400 West, Centerville). Evidence: 1897 1.5-story Victorian Eclectic/Eastlake cross-wing red brick facing west, stone foundation, projecting gable NW + hipped center, west angled projecting wing with fish-scale shingle gable, Victorian porch (hipped roof + small entrance gable, lathe-turned posts, brackets/spindles), two west doors with transoms, south projecting box bay with triple windows, 1992 rear 1-story addition with 4 dormers, newer north chimney. Photos p.1 viewed (west front). Long merged trace: documented house modelled at west end + lower rear addition east; eastern tail not filled.
MATCH: Top candidate score 35.9, 4.1 m but 409 m2 / 39.9x10.3 m merged trace far longer than house; house+rear addition modelled in western portion, identity_held for merged-trace ambiguity.
Frame u at ANG=0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never NRHP point. No procedural generator; explicit dimensions
from nomination Section 7/photos, sculpt_lib primitives only. Stages:
massing() / openings() / materials(); build() = final candidate."""
import math, sys
from pathlib import Path
REF = "07000077"; NAME = 'Mills--Hancock House'; GERS = "d5943b8c-0392-4c3e-a9a9-8d3526bddb44"
ANG = 0; EAVE = 4.6; TOTAL = 7.4
WALL = [0.56, 0.29, 0.21, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "brick"
ANCHOR = (-111.881796775, 40.9184219)
FOOTPRINTS = [{"gersId": GERS, "version": 1, "outline": [[-111.8815599, 40.9184687], [-111.8820339, 40.9184679], [-111.8820337, 40.9183751], [-111.8815596, 40.9183759], [-111.8815599, 40.9184687]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("01030000000100000005000000c3fd367a6bf85bc02773e26190754440a79d503e73f85bc081762c5b9075444012de793d73f85bc0f9fab5508d75444064def4786bf85bc0a0f76b578d754440c3fd367a6bf85bc02773e26190754440", *ANCHOR)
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
    a,b,c,d=U0+0.2,U0+13.2,V0+0.2,V1-0.2
    vol(s,a,b,c,d,5.2,7.8,axis="u",over=0.28)  # stage-5 historic cross-wing house enlarged/clarified
    vol(s,a,b-7.5,CV+0.4,d,5.4,8.0,axis="v",over=0.28)  # projecting cross gable
    vol(s,b,U0+21.0,c+0.9,d-0.9,2.9,4.6,axis="u",over=0.25)  # rear addition shrunk/lowered, eastern tail left empty
    porch(s,U0-0.7,a+2.6,c+0.5,d-0.5,0.65,3.8,"W",7)  # Victorian porch full scale

def openings(s):
    a,b,c,d=U0+0.2,U0+13.2,V0+0.2,V1-0.2; g=R(a,b,c,d)
    W(s,g["W"],[0.3,0.72],1.25,0.65,2.95,"door"); W(s,g["W"],[0.52],1.5,0.95,3.0)
    W(s,g["S"],[0.18,0.42,0.66,0.88],1.15,0.95,2.9)
    W(s,g["N"],[0.2,0.5,0.8],1.15,0.95,2.9)
    W(s,g["W"],[0.5],0.95,3.9,5.2,"disc")  # fish-scale gable opening
    W(s,g["S"],[0.25,0.55,0.85],1.1,3.9,5.0); W(s,g["W"],[0.28,0.72],1.05,3.9,5.0)
    for u in [b+2.6,b+5.6]:
     s.dormer(u,c+1.4,"S",3.05,w=1.25,h=1.2,depth=1.35)
     s.dormer(u,d-1.4,"N",3.05,w=1.25,h=1.2,depth=1.35)
    e=R(b,U0+21.0,c+0.9,d-0.9)
    W(s,e["S"],[0.15,0.38,0.62,0.85],1.15,0.9,2.6); W(s,e["N"],[0.2,0.5,0.8],1.15,0.9,2.6)
    s.chimney(a+4.5,d-0.6,5.4,7.8,0.8)

def materials(s):
    a,b,c,d=U0+0.2,U0+13.2,V0+0.2,V1-0.2
    s.band(a,b,c,d,0.0,0.6); s.band(a,b,c,d,3.25,3.5)
    s.brackets(((a,d-0.8),(a,c+0.8)),3.45,9)
    s.steps(((U0-0.1,d-0.8),(U0-0.1,c+0.8)),0.5,2.2,0.65,3)
    s.rail(((U0-0.55,c+0.8),(U0-0.55,CV-0.9)),0.65,1.55,10)  # spindle porch rail
    s.box(a-0.12,a-0.02,CV+0.6,d-0.6,5.4,6.7,"trim")  # fish-scale shingle gable panel (light)

def build():
    s = new_sculptor(); massing(s); openings(s); materials(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 4.6/ridge 7.4 m, 1.5-story photo proportions.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=3))
if __name__ == "__main__":
    main()
