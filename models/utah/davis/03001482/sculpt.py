#!/usr/bin/env python3
"""Porter, Nathan T. and Anna, House (224 South 210 West, Centerville). Evidence: 1915 1.5-story Arts & Crafts bungalow facing east: orange/dark-purple glazed brick, wood-shingle gable ends/dormers, ridge parallel to front, deep full-width front porch on brick piers, symmetrical facade with large divided windows flanking glass door, large dormer above porch (gabled center casements + shed extensions), exposed rafter tails/knee brackets, brick chimney each end, dining/inglenook bays N/S, rear center bay + shed dormer. Photos p.1 viewed (east front).
MATCH: Nearest candidate, score 26.4, 13.6 m, 236 m2, margin over 2nd (12.8); east-facing rectangular trace 14.8x16.8 m converges with documented plan/facade. Below 34 threshold, so identity_held.
Frame u at ANG=0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never NRHP point. No procedural generator; explicit dimensions
from nomination Section 7/photos, sculpt_lib primitives only. Stages:
massing() / openings() / materials(); build() = final candidate."""
import math, sys
from pathlib import Path
REF = "03001482"; NAME = 'Porter, Nathan T. and Anna, House'; GERS = "adb613e0-ce04-4d82-808a-bb55590bc937"
ANG = 0; EAVE = 3.4; TOTAL = 6.4
WALL = [0.62, 0.34, 0.24, 1]; ROOF = [0.33, 0.25, 0.19, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "brick"
ANCHOR = (-111.88277046666667, 40.915054266666665)
FOOTPRINTS = [{"gersId": GERS, "version": 2, "outline": [[-111.8826678, 40.9149937], [-111.8826684, 40.9151457], [-111.8828443, 40.9151453], [-111.8828438, 40.9150237], [-111.8827993, 40.9150238], [-111.8827992, 40.9149934], [-111.8826678, 40.9149937]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("01030000000100000007000000dd8e15a17df85bc0e4c578831e7544409ccd99a37df85bc09a498a7e2375444071fd608580f85bc0474b2f7b237544407d1e488380f85bc04f48217f1f754440a19ba2c87ff85bc0e407f87f1f754440d63b37c87ff85bc02687f4801e754440dd8e15a17df85bc0e4c578831e754440", *ANCHOR)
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
    a,b,c,d=U0+1.2,U1-2.3,V0+0.3,V1-0.3
    vol(s,a,b,c,d,3.4,5.7,axis="v",over=0.25)  # stage-5: lower gable ridge parallel to east front, less slab
    porch(s,b,U1,c+0.2,d-0.2,0.55,3.1,"E",6)

def openings(s):
    a,b,c,d=U0+1.2,U1-2.3,V0+0.3,V1-0.3; g=R(a,b,c,d)
    W(s,g["E"],[0.5],1.3,0.55,2.75,"door"); W(s,g["E"],[0.16,0.84],2.2,0.9,2.7)
    W(s,g["N"],[0.25,0.55,0.85],1.1,0.9,2.6); W(s,g["S"],[0.25,0.55,0.85],1.1,0.9,2.6)  # stage-5 regularized
    W(s,g["W"],[0.2,0.5,0.8],1.2,0.9,2.6)
    # stage-5: documented large dormer above porch = gabled center
    # casements with lower shed-like extensions flanking, full scale
    s.dormer(b+0.6,CV,"E",3.45,w=3.4,h=1.9,depth=2.4)
    s.dormer(b+0.6,CV-3.6,"E",3.45,w=2.6,h=1.25,depth=2.2)
    s.dormer(b+0.6,CV+3.6,"E",3.45,w=2.6,h=1.25,depth=2.2)
    s.dormer(a+0.9,CV,"W",3.55,w=3.4,h=1.4,depth=1.8)
    s.chimney(CU-1.5,d-0.4,4.2,6.4,0.7); s.chimney(CU-1.5,c+0.4,4.2,6.4,0.7)

def materials(s):
    a,b,c,d=U0+1.2,U1-2.3,V0+0.3,V1-0.3
    s.band(a,b,c,d,0.0,0.55); s.band(a,b,c,d,3.15,3.4)
    s.brackets(((b,c),(b,d)),3.35,10); s.steps(((U1,d-0.2),(U1,c+0.2)),0.5,2.2,0.55,3)
    s.rail(((U1-0.15,c+0.4),(U1-0.15,CV-1.2)),0.55,1.45,7)
    s.rail(((U1-0.15,CV+1.2),(U1-0.15,d-0.4)),0.55,1.45,7)

def build():
    s = new_sculptor(); massing(s); openings(s); materials(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 3.4/ridge 6.2 m from photo proportions vs 16.8 m facade; chimneys 7.0 m.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=3))
if __name__ == "__main__":
    main()
