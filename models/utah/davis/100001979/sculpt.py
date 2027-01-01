#!/usr/bin/env python3
"""Layton Oregon Short Line Railroad Station (200 S Main St., Layton). Evidence: 1912 2-story frame combination depot/freight, Prairie School wide eaves, footprint ~31x88 ft, thirds: freight/waiting ends, center ticket office in projecting square bay, 2nd-floor stationmaster quarters as large pyramid-roof dormer over center third, hipped roofs over 1-story ends, 5 ft overhanging eaves with paired brackets, belcast eaves, finials, drop-novelty siding over vertical T&G base, tan with dark brown base/trim, 6/9-over-1 windows, chimneys removed 1972. Historic + 2012 photos in Text PDF viewed. Frame rotated 130 deg along long axis.
MATCH: Top candidate score 38.8, 1.2 m, 399 m2 diagonal trace; documented 9.4x26.8 m plan modelled within trace along its long axis; accepted.
Frame u at ANG=130 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never NRHP point. No procedural generator; explicit dimensions
from nomination Section 7/photos, sculpt_lib primitives only. Stages:
massing() / openings() / materials(); build() = final candidate."""
import math, sys
from pathlib import Path
REF = "100001979"; NAME = 'Layton Oregon Short Line Railroad Station'; GERS = "48aa4a60-0391-4afe-9295-ddf9c791464f"
ANG = 130; EAVE = 3.7; TOTAL = 8.8
WALL = [0.78, 0.68, 0.52, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "clapboard"
ANCHOR = (-111.9646185, 41.056836950000005)
FOOTPRINTS = [{"gersId": GERS, "version": 1, "outline": [[-111.964439, 41.056765], [-111.9646834, 41.0569827], [-111.964798, 41.0569089], [-111.9645536, 41.0566912], [-111.964439, 41.056765]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("010300000001000000050000002aff5a5eb9fd5bc05a475513448744409f7f715fbdfd5bc0097888354b874440c24f1c40bffd5bc0f92c74ca488744404dcf053fbbfd5bc04afc40a8418744402aff5a5eb9fd5bc05a47551344874440", *ANCHOR)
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
    a,b,c,d=U0+2.0,U1-2.0,V0+1.7,V1-1.7
    vol(s,a,CU-4.4,c,d,3.7,5.7,hip=True,inset=2.6,over=0.9)
    vol(s,CU+4.4,b,c,d,3.7,5.7,hip=True,inset=2.6,over=0.9)
    vol(s,CU-4.4,CU+4.4,c,d,3.7,None,over=0.9)
    s.walls(CU-4.0,CU+4.0,c+0.5,d-0.5,3.7,6.8)
    s.pyramid(CU,CV,4.7,4.4,6.8,9.7)  # stage-5 steepened center pyramid
    s.box(CU-1.9,CU+1.9,c-1.3,c+0.1,0,3.7,"wall")
    s.roof_hip(CU-1.9,CU+1.9,c-1.3,c+0.1,3.7,4.7,1.0,over=0.7)

def openings(s):
    a,b,c,d=U0+2.0,U1-2.0,V0+1.7,V1-1.7; g=R(a,b,c,d)
    W(s,g["S"],[0.06,0.14,0.22,0.3,0.7,0.78,0.86,0.94],1.05,1.0,2.9)
    W(s,g["N"],[0.06,0.14,0.22,0.3,0.42,0.58,0.7,0.78,0.86,0.94],1.05,1.0,2.9)
    W(s,g["S"],[0.5],1.5,0.15,3.0,"door")
    # stage-5: open the projecting ticket-office bay (was blank solid)
    W(s,((CU-1.9,c-1.3),(CU+1.9,c-1.3)),[0.5],1.25,0.15,2.95,"door")
    W(s,((CU-1.9,c-1.3),(CU+1.9,c-1.3)),[0.16,0.84],1.05,1.0,2.9)
    W(s,((CU-4.0,c+0.5),(CU+4.0,c+0.5)),[0.18,0.5,0.82],1.15,4.3,6.0)
    W(s,((CU+4.0,d-0.5),(CU-4.0,d-0.5)),[0.18,0.5,0.82],1.15,4.3,6.0)
    W(s,g["W"],[0.5],1.8,0.15,3.1,"door"); W(s,g["E"],[0.5],1.8,0.15,3.1,"door")

def materials(s):
    a,b,c,d=U0+2.0,U1-2.0,V0+1.7,V1-1.7
    s.band(a,b,c,d,0.0,1.15,mat="accent",off=0.09)  # dark-brown base band; s.band(a,b,c,d,3.35,3.7)
    s.brackets(((a,c-0.55),(b,c-0.55)),3.65,24); s.brackets(((b,d+0.55),(a,d+0.55)),3.65,24)  # paired eave brackets, denser
    s.cone(a+2.6,CV,0.16,5.6,6.5,seg=6); s.cone(b-2.6,CV,0.16,5.6,6.5,seg=6)
    s.cyl(CU,CV,0.3,9.55,9.85,mat="trim",seg=8); s.cone(CU,CV,0.3,9.8,10.55,mat="trim",seg=8)  # finial with base, grounded on pyramid apex

def build():
    s = new_sculptor(); massing(s); openings(s); materials(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 3.7 m, center pyramid 8.8 m from documented thirds/photo.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=3))
if __name__ == "__main__":
    main()
