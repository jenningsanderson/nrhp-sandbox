#!/usr/bin/env python3
"""Van Fleet, Elias and Lucy, House (93 East 300 North, Farmington). Evidence: c.1870 1-story mortared-stone random-rubble cross-wing, vernacular Classical, symmetrical fenestration, raking moldings/returning eaves, moderately pitched side-gable asphalt roof, 2 non-original brick chimneys. East original facade center door with transom + window N/S, thick wood lintels, large vertical 1/1 windows; south current facade heavy porch in L of wings with battered Craftsman columns, door + windows under porch, sealed second door; west wrap-around hipped addition (drop siding), saltbox/cat-slide west stone wing, lean-tos north. SHPO form, aerial, floor plan + photos viewed (NPS undigitized).
MATCH: Point-in-footprint score 90, 0.0 m, 159 m2; accepted.
Frame u at ANG=0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never NRHP point. No procedural generator; explicit dimensions
from nomination Section 7/photos, sculpt_lib primitives only. Stages:
massing() / openings() / materials(); build() = final candidate."""
import math, sys
from pathlib import Path
REF = "100011532"; NAME = 'Van Fleet, Elias and Lucy, House'; GERS = "cf1076c4-9651-4e46-9ee8-7d61cf11bfe8"
ANG = 0; EAVE = 3.5; TOTAL = 5.9
WALL = [0.63, 0.56, 0.46, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "stone"
ANCHOR = (-111.88574618333332, 40.985614516666665)
FOOTPRINTS = [{"gersId": GERS, "version": 3, "outline": [[-111.8857763, 40.9856195], [-111.8857748, 40.9855588], [-111.8856339, 40.9855607], [-111.8856365, 40.985666], [-111.8858283, 40.9856633], [-111.8858273, 40.9856188], [-111.8857763, 40.9856195]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("010300000001000000070000009a04148fb0f85bc062669fc7287e4440bd67c988b0f85bc07b246fca267e4440a72ecf39aef85bc0875c5fda267e444036e9b644aef85bc0bb63b14d2a7e4440c3972e69b1f85bc0082f0b372a7e4440dbd9fc64b1f85bc05029c0c1287e44409a04148fb0f85bc062669fc7287e4440", *ANCHOR)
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
    a,b,c,d=CU-0.6,U1-0.3,V0+0.3,CV+4.2
    vol(s,a,b,c,d,3.5,5.8,axis="v")
    vol(s,U0+0.3,CU+0.6,CV-1.2,V1-0.3,3.1,4.9,hip=True,inset=2.4)
    porch(s,CU-3.4,a+0.2,V0+0.2,c+3.4,0.45,3.0,"S",5)

def openings(s):
    a,b,c,d=CU-0.6,U1-0.3,V0+0.3,CV+4.2; g=R(a,b,c,d)
    W(s,g["E"],[0.5],1.2,0.4,2.75,"door"); W(s,g["E"],[0.16,0.84],1.15,0.8,2.65)
    W(s,g["S"],[0.3,0.72],1.1,0.8,2.6); W(s,g["S"],[0.52],1.15,0.45,2.7,"door")
    W(s,g["N"],[0.3,0.7],1.05,0.8,2.6)
    e=R(U0+0.3,CU+0.6,CV-1.2,V1-0.3)
    W(s,e["W"],[0.3,0.7],1.05,0.8,2.5); W(s,e["N"],[0.3,0.7],1.05,0.8,2.5)
    W(s,e["S"],[0.35,0.7],1.05,0.8,2.5)
    s.chimney(CU+2.6,CV+3.4,4.8,6.5,0.8); s.chimney(U0+2.2,CV+2.2,4.2,5.9,0.8)

def materials(s):
    a,b,c,d=CU-0.6,U1-0.3,V0+0.3,CV+4.2
    s.band(a,b,c,d,0.0,0.5); s.band(a,b,c,d,3.2,3.5)
    s.steps(((CU-3.4,V0+0.2),(a+0.2,V0+0.2)),0.5,2.0,0.45,3)

def build():
    s = new_sculptor(); massing(s); openings(s); materials(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 3.5/ridge 5.8 m, 1-story SHPO photo proportions.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=3, wall_color_from_stage=3))
if __name__ == "__main__":
    main()
