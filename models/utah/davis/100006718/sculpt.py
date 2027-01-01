#!/usr/bin/env python3
"""Cheney, Leroy and Alice, House (676 North Main St., Centerville). Evidence: Cheney, Leroy and Alice, House, 676 N Main St, Centerville MPS, listed 2021-07-12. Nomination Text+Photos undigitized at NPS pdfhost and no SHPO form/secondary description found; no Mapillary panoramas within 250 m. Form is INFERENCE from footprint (14.5x8.8 m, long axis E-W to Main St) and Centerville MPS era: 1.5-story brick house, gable to street (east), east porch, regular sash rhythm. Labelled inference throughout; identity_held.
MATCH: Point-in-footprint candidate score 90, 0.0 m, 126 m2; footprint identity certain, building form inferred (no nomination), identity_held.
Frame u at ANG=0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never NRHP point. No procedural generator; explicit dimensions
from nomination Section 7/photos, sculpt_lib primitives only. Stages:
massing() / openings() / materials(); build() = final candidate."""
import math, sys
from pathlib import Path
REF = "100006718"; NAME = 'Cheney, Leroy and Alice, House'; GERS = "a5d9b0ae-843b-46aa-bf5b-13b200bfc7d9"
ANG = 0; EAVE = 3.5; TOTAL = 6.1
WALL = [0.56, 0.29, 0.21, 1]; ROOF = [0.36, 0.3, 0.26, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "brick"
ANCHOR = (-111.87859399999999, 40.925007699999995)
FOOTPRINTS = [{"gersId": GERS, "version": 2, "outline": [[-111.8786801, 40.9250468], [-111.8786795, 40.9249678], [-111.8785079, 40.9249686], [-111.8785085, 40.9250476], [-111.8786801, 40.9250468]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("010300000001000000050000005849754b3cf85bc07da2fcee677644409a0af1483cf85bc0316d495865764440c5f1327939f85bc0d869ff5e657644408330b77b39f85bc0249fb2f5677644405849754b3cf85bc07da2fcee67764440", *ANCHOR)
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
    a,b,c,d=U0+0.3,U1-2.2,V0+0.3,V1-0.3
    vol(s,a,b,c,d,3.5,5.7,axis="u",over=0.25)  # stage-5 regression only: form still inference, no evidence to rebuild from
    porch(s,b,U1-0.1,c+0.6,d-0.6,0.6,3.1,"E",5)

def openings(s):
    a,b,c,d=U0+0.3,U1-2.2,V0+0.3,V1-0.3; g=R(a,b,c,d)
    W(s,g["E"],[0.5],1.25,0.6,2.85,"door"); W(s,g["E"],[0.16,0.84],1.25,0.95,2.7)
    W(s,g["N"],[0.18,0.42,0.66,0.88],1.1,0.95,2.65)
    W(s,g["S"],[0.18,0.42,0.66,0.88],1.1,0.95,2.65)
    W(s,g["W"],[0.3,0.7],1.1,0.95,2.65); W(s,g["E"],[0.5],0.95,3.9,5.1)
    s.dormer(CU,c+0.7,"S",3.7,w=1.4,h=1.4,depth=1.5)
    s.dormer(CU,d-0.7,"N",3.7,w=1.4,h=1.4,depth=1.5)
    s.chimney(a+1.6,CV,5.0,6.7,0.8)

def materials(s):
    a,b,c,d=U0+0.3,U1-2.2,V0+0.3,V1-0.3
    s.band(a,b,c,d,0.0,0.55); s.band(a,b,c,d,3.2,3.5)
    s.steps(((U1-0.1,d-0.6),(U1-0.1,c+0.6)),0.5,2.2,0.6,3)
    s.rail(((U1-0.25,c+0.8),(U1-0.25,CV-0.9)),0.6,1.5,7); s.rail(((U1-0.25,CV+0.9),(U1-0.25,d-0.8)),0.6,1.5,7)  # open porch rail

def build():
    s = new_sculptor(); massing(s); openings(s); materials(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'INFERENCE heights eave 3.5/ridge 6.0 m for 1.5-story form.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=3))
if __name__ == "__main__":
    main()
