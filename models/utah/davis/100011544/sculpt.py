#!/usr/bin/env python3
"""Miller, William H. and Helen, House (147 North 100 East, Farmington). Evidence: c.1868 1-story stone hall-parlor, vernacular Classical, random rubble, stone foundation, moderately pitched side-gable composite roof, shallow eaves/raking moldings, 2 brick chimneys at peak near N/S elevations. East facade center door with Classical surround/flat pediment/3-step stoop + small vertical 6/6 window N/S; rear west gable-roofed drop-siding addition full length + smaller lean-to; south 1 original window + carport awning on pipe posts. SHPO form + photos viewed (NPS undigitized).
MATCH: Point-in-footprint score 90, 0.0 m, 120 m2; accepted.
Frame u at ANG=0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never NRHP point. No procedural generator; explicit dimensions
from nomination Section 7/photos, sculpt_lib primitives only. Stages:
massing() / openings() / materials(); build() = final candidate."""
import math, sys
from pathlib import Path
REF = "100011544"; NAME = 'Miller, William H. and Helen, House'; GERS = "9b8e021d-2ee9-41b3-84b3-fa903d8aca5f"
ANG = 0; EAVE = 3.4; TOTAL = 5.6
WALL = [0.63, 0.56, 0.46, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "stone"
ANCHOR = (-111.8856737, 40.98286661666667)
FOOTPRINTS = [{"gersId": GERS, "version": 4, "outline": [[-111.8856828, 40.9828543], [-111.885683, 40.9828096], [-111.8856105, 40.9828095], [-111.88561, 40.9829358], [-111.8857278, 40.9829361], [-111.8857281, 40.9828544], [-111.8856828, 40.9828543]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("010300000001000000070000004d28e906aff85bc0d29d712bce7d4440e2e7bf07aff85bc0f11879b4cc7d4440a19fa9d7adf85bc05c59a2b3cc7d4440adc090d5adf85bc0a7881dd7d07d44401d8aa7c3aff85bc066c7a1d9d07d44407ca9e9c4aff85bc0675d482cce7d44404d28e906aff85bc0d29d712bce7d4440", *ANCHOR)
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
    a,b,c,d=CU-1.2,U1-0.3,V0+0.3,V1-0.3
    vol(s,a,b,c,d,3.4,5.5,axis="v")
    vol(s,U0+0.3,a+0.3,V0+1.8,V1-1.0,3.0,4.8,axis="v")
    s.box(a-0.2,b-0.4,V0-0.1,c+0.1,2.55,2.75,"roof")

def openings(s):
    a,b,c,d=CU-1.2,U1-0.3,V0+0.3,V1-0.3; g=R(a,b,c,d)
    W(s,g["E"],[0.5],1.2,0.45,2.75,"door"); W(s,g["E"],[0.16,0.84],0.95,0.95,2.5)
    W(s,g["S"],[0.5],1.0,0.9,2.5); W(s,g["N"],[0.5],1.0,0.9,2.5)
    e=R(U0+0.3,a+0.3,V0+1.8,V1-1.0)
    W(s,e["W"],[0.14,0.38,0.62,0.86],1.0,0.85,2.4)
    W(s,e["S"],[0.5],1.0,0.85,2.4)
    for u in [a+0.4,CU+1.4,b-0.6]: s.column(u,V0+0.15,0,2.55,0.06,"trim")
    s.chimney(CU+1.6,c+0.8,4.6,6.2,0.8); s.chimney(CU+1.6,d-0.8,4.6,6.2,0.8)

def materials(s):
    a,b,c,d=CU-1.2,U1-0.3,V0+0.3,V1-0.3
    s.band(a,b,c,d,0.0,0.5); s.band(a,b,c,d,3.1,3.4)
    s.box(b-0.15,b+0.35,CV-0.95,CV+0.95,2.75,3.05,"trim")
    s.steps(((b,c),(b,d)),0.5,1.9,0.45,3)

def build():
    s = new_sculptor(); massing(s); openings(s); materials(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 3.4/ridge 5.5 m, 1-story SHPO photo proportions.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=3, wall_color_from_stage=3))
if __name__ == "__main__":
    main()
