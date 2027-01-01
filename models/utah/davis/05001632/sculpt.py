#!/usr/bin/env python3
"""Smith, Thomas J. and Amanda N., House (472 N. Main St., Kaysville). Evidence: c.1901 2-story Victorian Eclectic brick, central-block-projecting-bays, multi-gabled hip+gable roof, red brick running bond, rubble foundation, facade faces SW: 2-story octagonal bay with pyramidal roof + porch with pediment/curved portion/Tuscan columns, hip dormer above; south 2-story bay with hipped roof + half-width hip porch; stringcourses, segmental rowlock hoods, 3 corbelled chimneys, colored leaded transoms. Photos p.1 viewed. Frame rotated -45 deg so local v0 side is the SW facade.
MATCH: Nearest candidate score 30.2, 9.8 m, 203 m2 diagonal trace converging with SW-facing plan; below 34, identity_held.
Frame u at ANG=-45 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never NRHP point. No procedural generator; explicit dimensions
from nomination Section 7/photos, sculpt_lib primitives only. Stages:
massing() / openings() / materials(); build() = final candidate."""
import math, sys
from pathlib import Path
REF = "05001632"; NAME = 'Smith, Thomas J. and Amanda N., House'; GERS = "5ad98bef-8c4a-41d9-87d8-cb7a840b02df"
ANG = -45; EAVE = 6.6; TOTAL = 9.6
WALL = [0.56, 0.29, 0.21, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "brick"
ANCHOR = (-111.94723215, 41.043180883333335)
FOOTPRINTS = [{"gersId": GERS, "version": 2, "outline": [[-111.9471866, 41.0432312], [-111.9472107, 41.0432117], [-111.947253, 41.0432414], [-111.9473681, 41.0431482], [-111.9472568, 41.0430701], [-111.9471177, 41.0431827], [-111.9471866, 41.0432312]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("01030000000100000007000000678d8bb49efc5bc05b15979988854440f6baa0199ffc5bc0fc2603f6878544406d020ccb9ffc5bc0a86a27ef8885444084b1cfada1fc5bc0cdf055e185854440793afcda9ffc5bc0bd772f52838544409ebd8e939dfc5bc06220be0287854440678d8bb49efc5bc05b15979988854440", *ANCHOR)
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
    a,b,c,d=U0+1.2,U1-1.2,V0+1.0,V1-1.0
    vol(s,a,b,c,d,6.6,9.0,axis="v",over=0.28)  # stage-5 multi-gabled, not hip slab
    vol(s,a+1.0,b-1.0,c,c+6.0,6.6,9.3,axis="u",over=0.28)  # intersecting front gable
    s.cyl(a+2.6,c+0.4,2.4,0,6.6,seg=8); s.cone(a+2.6,c+0.4,2.8,6.6,8.7,seg=8)
    s.cyl(b-0.4,CV+1.5,2.5,0,6.6,seg=8); s.cone(b-0.4,CV+1.5,2.95,6.6,8.9,seg=8)
    porch(s,CU-1.0,b-1.2,c-0.1,c+2.5,0.7,3.7,"S",6)

def openings(s):
    a,b,c,d=U0+1.2,U1-1.2,V0+1.0,V1-1.0; g=R(a,b,c,d)
    for h0,h1 in [(1.0,3.2),(4.2,6.2)]:
     W(s,g["S"],[0.12,0.3,0.48,0.66,0.84],1.2,h0,h1)
     W(s,g["N"],[0.15,0.38,0.62,0.85],1.15,h0,h1)
     W(s,g["E"],[0.2,0.5,0.8],1.15,h0,h1); W(s,g["W"],[0.2,0.5,0.8],1.15,h0,h1)
    W(s,g["S"],[0.58],1.4,0.7,3.4,"door")
    W(s,((a+0.6,c-1.6),(a+4.6,c-1.6)),[0.25,0.5,0.75],1.0,1.0,3.1)
    W(s,((a+0.6,c-1.6),(a+4.6,c-1.6)),[0.25,0.5,0.75],1.0,4.2,6.1)
    s.dormer(CU+1.5,c+0.45,"S",6.55,w=2.3,h=1.8,depth=2.0)  # hip dormer above SW porch, full scale
    s.pyramid(CU+1.5,c+1.4,1.45,1.25,8.35,9.35)
    s.chimney(a+2.5,d-1.2,7.0,9.7,0.68); s.chimney(CU,d-1.0,7.2,9.8,0.68)
    s.chimney(b-2.0,c+2.0,7.0,9.7,0.68)

def materials(s):
    a,b,c,d=U0+1.2,U1-1.2,V0+1.0,V1-1.0
    s.band(a,b,c,d,0.0,0.7); s.band(a,b,c,d,3.7,3.95); s.band(a,b,c,d,6.3,6.6)
    s.brackets(((a,c),(b,c)),6.55,12)
    s.roof_gable(CU-1.0,b-1.2,c-0.35,c+2.6,3.55,4.75,axis="v",over=0.25)  # pedimented porch roof
    W(s,((CU-1.0,c-0.35),(b-1.2,c-0.35)),[0.5],1.1,3.7,4.45,"disc"); s.steps(((CU-1.0,c-0.1),(b-1.2,c-0.1)),0.45,2.4,0.7,4)

def build():
    s = new_sculptor(); massing(s); openings(s); materials(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 6.6/ridge 9.3 m, chimneys 10.1 m, 2-story photo proportions.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=3))
if __name__ == "__main__":
    main()
