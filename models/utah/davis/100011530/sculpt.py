#!/usr/bin/env python3
"""Chaffin, Henry and Leatha, House (189 North 100 East, Farmington). Evidence: c.1881 1-story cross-wing, Victorian + vernacular Classical, brick (stone-veneer porch area post-2000), stone foundation, moderately pitched gable roof with broken cat-slide, raking moldings/deep eaves, no external chimneys. Long N-S wing + shorter cross-wing ell at north end; east primary facade recessed center porch on 2 tall battered wood columns, door with transom, 3 windows incl. large segmental-arch in ell; north symmetrical door + windows; south 3 windows. SHPO form + photos viewed (NPS undigitized).
MATCH: Point-in-footprint score 90, 0.0 m, 178 m2; accepted.
Frame u at ANG=0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never NRHP point. No procedural generator; explicit dimensions
from nomination Section 7/photos, sculpt_lib primitives only. Stages:
massing() / openings() / materials(); build() = final candidate."""
import math, sys
from pathlib import Path
REF = "100011530"; NAME = 'Chaffin, Henry and Leatha, House'; GERS = "4f1a4f3b-f2d8-49db-8fac-565c9ddce272"
ANG = 0; EAVE = 3.5; TOTAL = 5.8
WALL = [0.56, 0.29, 0.21, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "brick"
ANCHOR = (-111.88576545000001, 40.9834662)
FOOTPRINTS = [{"gersId": GERS, "version": 3, "outline": [[-111.885839, 40.983531], [-111.8858421, 40.9834035], [-111.8856919, 40.9834014], [-111.8856888, 40.9835289], [-111.885839, 40.983531]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("010300000001000000050000005ea10f96b1f85bc014cd0358e47d4440e13a10a3b1f85bc0cfa2772ae07d44404135142daff85bc099ebd918e07d4440be9b1320aff85bc0df156646e47d44405ea10f96b1f85bc014cd0358e47d4440", *ANCHOR)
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
    a,b,c,d=CU-3.3,CU+3.3,V0+0.3,V1-3.2
    vol(s,a,b,c,d,3.5,5.7,axis="v")
    vol(s,U0+0.3,U1-0.3,V1-6.2,V1-0.3,3.5,5.7,axis="u")
    porch(s,b-0.1,U1-0.6,CV-3.2,CV+1.2,0.45,3.1,"E",4,hip=False)

def openings(s):
    a,b,c,d=CU-3.3,CU+3.3,V0+0.3,V1-3.2; g=R(a,b,c,d)
    W(s,g["E"],[0.62],1.2,0.45,2.8,"door"); W(s,g["E"],[0.18,0.4,0.85],1.1,0.85,2.6)
    W(s,g["W"],[0.15,0.38,0.62,0.85],1.1,0.85,2.6)
    W(s,g["S"],[0.22,0.5,0.78],1.05,0.85,2.6)
    e=R(U0+0.3,U1-0.3,V1-6.2,V1-0.3)
    W(s,e["N"],[0.5],1.2,0.45,2.8,"arch"); W(s,e["N"],[0.16,0.84],1.1,0.85,2.6)
    W(s,e["E"],[0.5],1.5,0.8,2.7,"arch")

def materials(s):
    a,b,c,d=CU-3.3,CU+3.3,V0+0.3,V1-3.2
    s.band(a,b,c,d,0.0,0.5); s.band(a,b,c,d,3.2,3.5)
    s.band(U0+0.3,U1-0.3,V1-6.2,V1-0.3,3.2,3.5)
    s.steps(((U1-0.6,CV-3.2),(U1-0.6,CV+1.2)),0.5,2.0,0.45,3)

def build():
    s = new_sculptor(); massing(s); openings(s); materials(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 3.5/ridge 5.7 m, 1-story SHPO photo proportions.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=3, wall_color_from_stage=3))
if __name__ == "__main__":
    main()
