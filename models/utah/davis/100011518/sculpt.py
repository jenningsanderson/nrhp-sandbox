#!/usr/bin/env python3
"""Burns-Wood House (231 East 100 North, Farmington). Evidence: c.1861 1-story stone hall-parlor, vernacular Classical, symmetrical south facade (center door flanked equidistant 1/1 windows, thick wood lintels, semi-subterranean windows, low stoop, recent gable-front porch cover on 4x4 columns), mortared random-rubble stone + wide aluminum siding over adobe rear cross-wing (pre-1871) + 1950s east side addition with large horizontal window, west recessed lean-to porch on square columns partly infilled, moderately pitched asphalt roof, no chimneys. SHPO nomination form + photos viewed (NPS undigitized).
MATCH: Point-in-footprint score 90, 0.0 m, 198 m2; accepted.
Frame u at ANG=0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never NRHP point. No procedural generator; explicit dimensions
from nomination Section 7/photos, sculpt_lib primitives only. Stages:
massing() / openings() / materials(); build() = final candidate."""
import math, sys
from pathlib import Path
REF = "100011518"; NAME = 'Burns-Wood House'; GERS = "73d57ed6-3c76-4558-b9b4-02880e77dfa1"
ANG = 0; EAVE = 3.3; TOTAL = 5.4
WALL = [0.63, 0.56, 0.46, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "stone"
ANCHOR = (-111.88266055, 40.982327850000004)
FOOTPRINTS = [{"gersId": GERS, "version": 3, "outline": [[-111.8825805, 40.9823943], [-111.8827441, 40.9823918], [-111.8827406, 40.9822614], [-111.882577, 40.9822639], [-111.8825805, 40.9823943]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("0103000000010000000500000097e5eb327cf85bc06f23af18bf7d44402a0f1ce17ef85bc0e66db603bf7d44407ef66dd27ef85bc0c48fd6bdba7d4440eacc3d247cf85bc04d45cfd2ba7d444097e5eb327cf85bc06f23af18bf7d4440", *ANCHOR)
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
    a,b,c,d=U0+0.3,U1-0.3,V0+0.3,CV+1.6
    vol(s,a,b,c,d,3.3,4.9,axis="u",over=0.25)  # stage-5 roof bulk reduced
    vol(s,CU-3.6,CU+3.6,CV+0.6,V1-0.3,3.1,4.7,axis="v",over=0.25)
    porch(s,CU-1.8,CU+1.8,V0-0.1,c+0.1,0.35,2.9,"S",4,hip=False)
    porch(s,U0-0.1,a+1.8,CV-0.5,V1-1.2,0.35,2.7,"W",4,hip=False)

def openings(s):
    a,b,c,d=U0+0.3,U1-0.3,V0+0.3,CV+1.6; g=R(a,b,c,d)
    W(s,g["S"],[0.5],1.25,0.35,2.7,"door"); W(s,g["S"],[0.18,0.82],1.2,0.8,2.65)  # symmetrical south facade sharpened
    W(s,g["S"],[0.36,0.64],0.9,0.08,0.62)
    W(s,g["E"],[0.5],2.2,0.9,2.4); W(s,g["W"],[0.35,0.7],1.1,0.85,2.55)
    e=R(CU-3.6,CU+3.6,CV+0.6,V1-0.3)
    W(s,e["N"],[0.3,0.7],1.1,0.85,2.5); W(s,e["E"],[0.4,0.75],1.05,0.85,2.5)
    W(s,e["W"],[0.45],1.15,0.35,2.55,"door")

def materials(s):
    a,b,c,d=U0+0.3,U1-0.3,V0+0.3,CV+1.6
    s.band(a,b,c,d,0.0,0.45); s.band(a,b,c,d,3.05,3.3)
    # stage-5 material differentiation: cream siding courses on adobe rear
    # cross-wing, light panel on east addition, stone hall-parlor stays wall
    for h in [0.8,1.5,2.2,2.85]:
        s.band(CU-3.6,CU+3.6,CV+0.6,V1-0.3,h,h+0.16,mat="trim",off=0.07)
    s.box(b-0.12,b-0.02,c+0.5,d-0.5,0.45,3.05,"trim")
    s.box(CU-0.95,CU-0.72,c-0.14,c+0.02,0.3,2.85,"trim"); s.box(CU+0.72,CU+0.95,c-0.14,c+0.02,0.3,2.85,"trim")
    s.box(CU-0.95,CU+0.95,c-0.14,c+0.02,2.68,2.9,"trim")  # center door surround
    s.steps(((a,c),(b,c)),0.5,2.0,0.35,2)

def build():
    s = new_sculptor(); massing(s); openings(s); materials(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 3.3/ridge 5.3 m, 1-story SHPO photo proportions.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=3))
if __name__ == "__main__":
    main()
