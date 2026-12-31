#!/usr/bin/env python3
"""Kaysville City Hall (44 N. Main St., Kaysville). Evidence: 1941-43 1-story PWA Moderne/Stripped Classical city hall, central block with lower wings, polychrome fieldstone random-rubble veneer, raised concrete foundation, low-pitched truncated hipped roofs, symmetrical west facade: projecting center with 5 tall narrow windows, 2 flanking entrances with terra-cotta surrounds/glazed doors, concrete stairs with stone parapets, wings with 3 windows each; north 2, south 4, east rear 11 windows + 3 doors. Model/rendering/construction photos in Text PDF viewed.
MATCH: Top candidate score 103.6, 0.0 m, 560 m2, 13.7x43.3 m N-S trace; accepted.
Frame u at ANG=0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never NRHP point. No procedural generator; explicit dimensions
from nomination Section 7/photos, sculpt_lib primitives only. Stages:
massing() / openings() / materials(); build() = final candidate."""
import math, sys
from pathlib import Path
REF = "100004476"; NAME = 'Kaysville City Hall'; GERS = "84702f89-0185-48d0-ab18-07145f9c2a3b"
ANG = 0; EAVE = 4.3; TOTAL = 6.4
WALL = [0.62, 0.53, 0.42, 1]; ROOF = [0.52, 0.44, 0.36, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "stone"
ANCHOR = (-111.93815495000001, 41.035658225)
FOOTPRINTS = [{"gersId": GERS, "version": 2, "outline": [[-111.9380775, 41.0358528], [-111.938224, 41.0358529], [-111.938241, 41.0354656], [-111.9380773, 41.0354616], [-111.9380775, 41.0358528]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("0103000000010000000500000043e7357609fc5bc02abc15d396844440a114addc0bfc5bc0bf7becd3968444400cb1fa230cfc5bc0071104238a844440ae275f7509fc5bc0c52176018a84444043e7357609fc5bc02abc15d396844440", *ANCHOR)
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
    a,b,c,d=U0+1.4,U1-0.3,CV-7.2,CV+7.2
    vol(s,a,b,c,d,4.3,5.9,hip=True,inset=3.4,over=0.25)
    vol(s,U0+2.2,U1-0.8,V0+0.4,CV-7.2,3.7,5.2,hip=True,inset=3.0,over=0.25)
    vol(s,U0+2.2,U1-0.8,CV+7.2,V1-0.4,3.7,5.2,hip=True,inset=3.0,over=0.25)
    s.box(U0+0.5,a+0.2,CV-4.6,CV+4.6,0,4.3,"wall")

def openings(s):
    g=R(U0+0.5,U1-0.3,V0+0.4,V1-0.4)
    W(s,((U0+0.5,CV+4.6),(U0+0.5,CV-4.6)),[0.1,0.3,0.5,0.7,0.9],1.1,0.9,4.0)  # stage-5 five tall narrow center windows, full scale
    W(s,g["W"],[0.06,0.12,0.18,0.82,0.88,0.94],1.25,1.2,3.3)
    W(s,g["W"],[0.27,0.73],1.45,0.5,3.3,"door")
    W(s,g["E"],[0.07,0.15,0.23,0.31,0.39,0.5,0.61,0.69,0.77,0.85,0.93],1.05,1.2,3.3)
    W(s,g["N"],[0.35,0.7],1.2,1.2,3.3); W(s,g["S"],[0.2,0.42,0.64,0.86],1.05,1.2,3.3)

def materials(s):
    s.band(U0+0.5,U1-0.3,V0+0.4,V1-0.4,0.0,0.55)
    s.band(U0+1.4,U1-0.3,CV-7.2,CV+7.2,3.95,4.3)
    # terra-cotta entrance surrounds (trim pilasters + lintels) at both doors
    for vc in [V0+0.4+0.27*(V1-V0-0.8),V0+0.4+0.73*(V1-V0-0.8)]:
        s.box(U0+0.28,U0+0.48,vc-1.0,vc-0.78,0.4,3.55,"trim")
        s.box(U0+0.28,U0+0.48,vc+0.78,vc+1.0,0.4,3.55,"trim")
        s.box(U0+0.28,U0+0.48,vc-1.0,vc+1.0,3.35,3.6,"trim")
    for h in [1.15,2.05,2.95]:  # stone coursing variation on west front
        s.band(U0+0.5,U0+1.6,V0+0.4,V1-0.4,h,h+0.14,mat="trim",off=0.05)
    s.steps(((U0+0.5,V1-0.4),(U0+0.5,V0+0.4)),0.27,2.4,0.55,3)
    s.steps(((U0+0.5,V1-0.4),(U0+0.5,V0+0.4)),0.73,2.4,0.55,3)

def build():
    s = new_sculptor(); massing(s); openings(s); materials(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Center eave 4.3/ridge 6.3 m, wings lower, from photos/model.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=3))
if __name__ == "__main__":
    main()
