#!/usr/bin/env python3
"""Van Fleet, Elias and Mary Ann, House (463 North 100 East, Farmington). Evidence: Pre-1868 1-story irregular/L-plan, Classical+Victorian, original hall-parlor + 2 rear additions (cross-wing ell west, second north of it, smooth brick arched windows pre-1896 + mid-20th c.), mortared stone/plaster/brick walls, moderately pitched side-gable asphalt roof, shallow eaves/raking moldings, 1 brick chimney center northern addition. East facade center deeply recessed door + transom, thick wood lintel, 6/6 window each side; north 1 center window + blank brick addition; south 2 windows. SHPO form + photos viewed (NPS undigitized).
MATCH: Point-in-footprint score 90, 0.0 m, 155 m2; accepted.
Frame u at ANG=0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never NRHP point. No procedural generator; explicit dimensions
from nomination Section 7/photos, sculpt_lib primitives only. Stages:
massing() / openings() / materials(); build() = final candidate."""
import math, sys
from pathlib import Path
REF = "100011545"; NAME = 'Van Fleet, Elias and Mary Ann, House'; GERS = "8a55bafa-b248-4cbe-8277-47d78d3fb9aa"
ANG = 0; EAVE = 3.5; TOTAL = 5.8
WALL = [0.63, 0.56, 0.46, 1]; ROOF = [0.42, 0.3, 0.22, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "stone"
ANCHOR = (-111.88566355, 40.988947275)
FOOTPRINTS = [{"gersId": GERS, "version": 4, "outline": [[-111.8856124, 40.9888692], [-111.8856065, 40.989023], [-111.8857147, 40.9890253], [-111.8857206, 40.9888716], [-111.8856124, 40.9888692]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("01030000000100000005000000a7bba1dfadf85bc0c7021544937e444000a8e2c6adf85bc0f4fe3f4e987e44408885b58caff85bc053358b61987e44402f9974a5aff85bc0bbf83658937e4440a7bba1dfadf85bc0c7021544937e4440", *ANCHOR)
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
    a,b,c,d=CU-0.6,U1-0.3,V0+0.3,CV+2.2
    vol(s,a,b,c,d,3.5,5.2,axis="v",over=0.25)  # stage-5 roof pitch lowered
    vol(s,U0+0.3,CU+0.6,CV-2.4,CV+2.6,3.2,4.9,axis="u",over=0.25)
    vol(s,U0+0.6,CU+0.4,CV+2.6,V1-0.3,3.2,4.9,axis="v",over=0.25)

def openings(s):
    a,b,c,d=CU-0.6,U1-0.3,V0+0.3,CV+2.2; g=R(a,b,c,d)
    W(s,g["E"],[0.5],1.25,0.4,2.8,"door"); W(s,g["E"],[0.15,0.85],1.1,0.8,2.65)  # recessed east door + flanking 6/6
    W(s,g["S"],[0.3,0.7],1.05,0.85,2.55); W(s,g["N"],[0.5],1.05,0.85,2.55)
    e=R(U0+0.3,CU+0.6,CV-2.4,CV+2.6)
    W(s,e["W"],[0.3,0.7],1.05,0.85,2.5,"arch"); W(s,e["S"],[0.4,0.75],1.0,0.85,2.5)
    f=R(U0+0.6,CU+0.4,CV+2.6,V1-0.3)
    W(s,f["N"],[0.35,0.7],1.0,0.85,2.5,"arch"); W(s,f["W"],[0.5],1.0,0.85,2.5)
    s.chimney(CU-1.6,CV+4.6,4.4,6.1,0.8)

def materials(s):
    a,b,c,d=CU-0.6,U1-0.3,V0+0.3,CV+2.2
    s.band(a,b,c,d,0.0,0.5); s.band(a,b,c,d,3.2,3.5)
    # stage-5: brick additions differentiated from stone original by brown
    # coursing bands; deep trim surround marks the recessed east door
    for h in [0.9,1.7,2.5]:
        s.band(U0+0.3,CU+0.6,CV-2.4,CV+2.6,h,h+0.15,mat="roof",off=0.07)
        s.band(U0+0.6,CU+0.4,CV+2.6,V1-0.3,h,h+0.15,mat="roof",off=0.07)
    s.box(b-0.02,b+0.22,CV-0.4,CV-0.18,0.35,2.95,"trim"); s.box(b-0.02,b+0.22,CV+1.55,CV+1.77,0.35,2.95,"trim")
    s.steps(((b,c),(b,d)),0.5,1.9,0.4,2)

def build():
    s = new_sculptor(); massing(s); openings(s); materials(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 3.5/ridge 5.7 m, 1-story SHPO photo proportions.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=3))
if __name__ == "__main__":
    main()
