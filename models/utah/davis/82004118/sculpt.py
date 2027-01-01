#!/usr/bin/env python3
"""Green, James, House (206 N. 100 East, Bountiful). Evidence: c.1887-90 1.5-story simple brick box common bond, truncated hip roof (widow's-walk railing removed, modelled present), gable dormers east+west (facade dormer boxed cornice, pediment jig-sawn ornament, pilasters, 2 windows), west facade 3-part window stained-glass transom brick relieving arch + single long narrow door with transom/relieving arch, no porch (raised platform only), rear 1-story extension + frame dining bay. Photos p.1 viewed (west facade).
MATCH: Point-in-footprint score 90, 0.0 m, 151 m2; accepted.
Frame u at ANG=0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never NRHP point. No procedural generator; explicit dimensions
from nomination Section 7/photos, sculpt_lib primitives only. Stages:
massing() / openings() / materials(); build() = final candidate."""
import math, sys
from pathlib import Path
REF = "82004118"; NAME = 'Green, James, House'; GERS = "123788f7-305f-4ab5-bb19-bcfe38a28930"
ANG = 0; EAVE = 4.7; TOTAL = 7.2
WALL = [0.56, 0.29, 0.21, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "brick"
ANCHOR = (-111.87807705, 40.891649725)
FOOTPRINTS = [{"gersId": GERS, "version": 2, "outline": [[-111.8779871, 40.8916947], [-111.8781667, 40.891695], [-111.878167, 40.8916048], [-111.8779874, 40.8916044], [-111.8779871, 40.8916947]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("01030000000100000005000000d533cef030f85bc01e424b0d23724440eb3b1ae233f85bc0dc80cf0f237244404b5b5ce333f85bc0737a281b20724440345310f230f85bc01f7ccd1720724440d533cef030f85bc01e424b0d23724440", *ANCHOR)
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
    a,b,c,d=U0+0.3,U1-2.4,V0+0.3,V1-0.3
    vol(s,a,b,c,d,4.7,7.1,hip=True,inset=2.7)
    vol(s,b-0.3,U1-0.3,c+1.2,d-1.2,3.2,4.9,hip=True,inset=1.7)

def openings(s):
    a,b,c,d=U0+0.3,U1-2.4,V0+0.3,V1-0.3; g=R(a,b,c,d)
    W(s,g["W"],[0.3],2.0,0.8,3.3,"arch"); W(s,g["W"],[0.74],1.05,0.55,3.3,"arch")
    W(s,g["N"],[0.18,0.42,0.66,0.88],1.1,0.9,3.0)
    W(s,g["S"],[0.18,0.42,0.66,0.88],1.1,0.9,3.0)
    W(s,g["E"],[0.25,0.75],1.05,0.9,3.0)
    s.dormer(a-0.15,CV,"W",4.8,w=2.2,h=1.7,depth=2.2)
    s.dormer(b-0.9,CV,"E",4.8,w=1.7,h=1.6,depth=1.8)
    s.chimney(CU+1.8,CV,6.2,7.9,0.8)

def materials(s):
    a,b,c,d=U0+0.3,U1-2.4,V0+0.3,V1-0.3
    s.band(a,b,c,d,0.0,0.55); s.band(a,b,c,d,4.35,4.7)
    s.box(U0-0.7,a+0.1,c+0.8,d-0.8,0,0.55,"trim")
    s.steps(((U0-0.7,d-0.8),(U0-0.7,c+0.8)),0.72,1.9,0.55,3)

def build():
    s = new_sculptor(); massing(s); openings(s); materials(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 4.7/truncated hip 7.1 m, photo proportions.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=3, wall_color_from_stage=3))
if __name__ == "__main__":
    main()
