#!/usr/bin/env python3
"""Blood, Henry, House (95 S. 300 West, Kaysville). Evidence: c.1896 William Allen 2-story Queen Anne brick/stone, square plan, multiple hipped roof, octagonal corner tower, side bays, hipped dormers, carved segmental window insets, turned porch elements; 1915 rear addition (kitchen/pantry/screen porch, bedrooms above), rear dormer facsimile, hipped kitchen porch Tuscan supports. Photos p.1 viewed (from SW, tower + porch). Tower modelled SW at full scale.
MATCH: Top candidate score 39.4, 0.6 m, 186 m2; accepted.
Frame u at ANG=0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never NRHP point. No procedural generator; explicit dimensions
from nomination Section 7/photos, sculpt_lib primitives only. Stages:
massing() / openings() / materials(); build() = final candidate."""
import math, sys
from pathlib import Path
REF = "80003897"; NAME = 'Blood, Henry, House'; GERS = "540cea1a-3a28-489c-a2ac-81fd6e5b35b8"
ANG = 0; EAVE = 6.6; TOTAL = 11.0
WALL = [0.56, 0.29, 0.21, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "brick"
ANCHOR = (-111.94374451666665, 41.033527533333334)
FOOTPRINTS = [{"gersId": GERS, "version": 2, "outline": [[-111.9437312, 41.0334798], [-111.9436562, 41.0334789], [-111.9436536, 41.0335973], [-111.9438467, 41.0335996], [-111.9438487, 41.0335055], [-111.9437307, 41.0335041], [-111.9437312, 41.0334798]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("01030000000100000007000000c00d8c1766fc5bc0cf09eb1049844440bb6af9dc64fc5bc0934d5e09498444402cb011d264fc5bc0f05d94ea4c844440003cfdfb67fc5bc05094dffd4c844440d1b7600468fc5bc0395e81e849844440cc2e731566fc5bc016e4c2dc49844440c00d8c1766fc5bc0cf09eb1049844440", *ANCHOR)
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
    a,b,c,d=U0+1.6,U1-0.3,V0+1.6,V1-0.3
    vol(s,a,b,c,d,6.6,9.4,hip=True,inset=3.4)
    s.cyl(U0+2.3,V0+2.3,2.45,0,7.9,seg=8); s.cone(U0+2.3,V0+2.3,2.9,7.9,11.0,seg=8)
    s.cyl(b-0.3,CV+1.0,2.1,0,6.2,seg=8); s.cone(b-0.3,CV+1.0,2.5,6.2,8.4,seg=8)
    porch(s,CU-0.6,b-0.4,V0-0.1,c+0.1,0.65,3.7,"S",6)

def openings(s):
    a,b,c,d=U0+1.6,U1-0.3,V0+1.6,V1-0.3; g=R(a,b,c,d)
    for h0,h1 in [(1.0,3.2),(4.2,6.2)]:
     W(s,g["S"],[0.14,0.34,0.54,0.74,0.92],1.15,h0,h1,"arch")
     W(s,g["N"],[0.15,0.38,0.62,0.85],1.1,h0,h1)
     W(s,g["E"],[0.18,0.44,0.7,0.9],1.1,h0,h1)
     W(s,g["W"],[0.22,0.52,0.82],1.1,h0,h1)
    W(s,g["S"],[0.44],1.35,0.65,3.3,"door")
    s.dormer(CU,c+0.8,"S",6.7,w=1.6,h=1.5,depth=1.6)
    s.dormer(CU,d-0.8,"N",6.7,w=1.6,h=1.5,depth=1.6)
    s.chimney(b-2.6,d-1.6,8.2,10.2,0.85)

def materials(s):
    a,b,c,d=U0+1.6,U1-0.3,V0+1.6,V1-0.3
    s.band(a,b,c,d,0.0,0.65); s.band(a,b,c,d,3.7,3.95); s.band(a,b,c,d,6.3,6.6)
    s.brackets(((CU-0.6,c),(b-0.4,c)),3.65,8)
    s.steps(((CU-0.6,V0-0.1),(b-0.4,V0-0.1)),0.4,2.3,0.65,4)
    s.rail(((CU-0.4,V0+0.05),(b-0.6,V0+0.05)),0.65,1.55,9)

def build():
    s = new_sculptor(); massing(s); openings(s); materials(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 6.6/hip 9.4 m, tower cone 11.0 m, photo proportions.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=3, wall_color_from_stage=3))
if __name__ == "__main__":
    main()
