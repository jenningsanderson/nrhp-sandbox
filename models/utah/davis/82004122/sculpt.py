#!/usr/bin/env python3
"""Layton, George W., House (W. Gentile St., Layton). Evidence: 2-story red brick stone foundation, 2 gable sections intersect at right angles capped by pyramid roof at intersection, large chimney from pyramid + smaller corbelled chimney east gable end; elaborate porch facade: 2-story over entrance small gable projecting from pyramid, beveled gable-end half, porch spans other half, single gable dormer above porch; 1-story shed-roof brick rear extension with small porches, rear gable dormer; balanced windows, keyhole 2nd-floor + large 1st beveled-gable window jig-sawn/circular relieving arch yellow brick, red/yellow bands, stickwork gables, sunburst pediment, lathe-turned posts/brackets/spindle balustrades intact. Photos p.1 viewed (porch facade + intersecting gables). Long trace: house west/center + rear shed extension east lower.
MATCH: Top candidate score 37.7, 2.3 m, 260 m2 long E-W trace; accepted, documented house modelled in western portion with rear extension east.
Frame u at ANG=0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never NRHP point. No procedural generator; explicit dimensions
from nomination Section 7/photos, sculpt_lib primitives only. Stages:
massing() / openings() / materials(); build() = final candidate."""
import math, sys
from pathlib import Path
REF = "82004122"; NAME = 'Layton, George W., House'; GERS = "12fc7e90-a020-48b7-b73c-65762d67d44d"
ANG = 0; EAVE = 6.5; TOTAL = 10.4
WALL = [0.56, 0.29, 0.21, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "brick"
ANCHOR = (-112.01461984999999, 41.05990163333333)
FOOTPRINTS = [{"gersId": GERS, "version": 1, "outline": [[-112.0144468, 41.0599611], [-112.0147693, 41.0599599], [-112.0147687, 41.0598663], [-112.014644, 41.0598667], [-112.0146441, 41.0598775], [-112.0144462, 41.0598783], [-112.0144468, 41.0599611]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("010300000001000000070000000a6245b2ec005cc01fc429ceac874440071feffaf1005cc025c918c4ac87444049e06af8f1005cc0f750ecb2a98744404a4563edef005cc04a4f47b6a987444014a5ceedef005cc01422e010aa8744404b23c1afec005cc0bb1e9617aa8744400a6245b2ec005cc01fc429ceac874440", *ANCHOR)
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
    a,b,c,d=U0+0.3,U0+16.4,V0+0.3,V1-0.3
    vol(s,a,b,c,d,6.5,9.3,axis="u")
    vol(s,a+1.0,a+7.4,c,d,6.5,9.5,axis="v")
    s.pyramid(a+7.4,CV,3.4,3.2,8.2,10.4)
    vol(s,b-0.3,U1-1.4,c+1.2,d-1.2,3.0,5.1,axis="u",over=0.25)  # stage-5 rear shed extension shrunk + pitched
    porch(s,a+7.4,b-0.2,V0-0.55,c+0.1,0.7,3.8,"S",8)  # two-story porch/balcony enlarged
    porch(s,a+7.4,a+12.8,V0-0.55,c+0.1,3.8,6.2,"S",6,hip=False)

def openings(s):
    a,b,c,d=U0+0.3,U0+16.4,V0+0.3,V1-0.3; g=R(a,b,c,d)
    for h0,h1 in [(1.0,3.3),(4.3,6.2)]:
     W(s,g["S"],[0.1,0.24,0.38,0.56,0.72,0.88],1.12,h0,h1,"arch")
     W(s,g["N"],[0.12,0.3,0.48,0.66,0.84],1.1,h0,h1)
     W(s,g["W"],[0.25,0.55,0.85],1.1,h0,h1); W(s,g["E"],[0.3,0.7],1.05,h0,h1)
    W(s,g["S"],[0.47],1.4,0.7,3.4,"door")
    s.dormer(b-2.6,c+0.8,"S",6.6,w=1.6,h=1.6,depth=1.7)
    s.chimney(a+7.4,CV,9.4,11.0,0.78); s.chimney(b-0.8,CV+1.8,8.2,10.0,0.75)
    e=R(b-0.3,U1-1.4,c+1.2,d-1.2)
    W(s,e["S"],[0.2,0.5,0.8],1.05,0.85,2.5); W(s,e["N"],[0.2,0.5,0.8],1.05,0.85,2.5)

def materials(s):
    a,b,c,d=U0+0.3,U0+16.4,V0+0.3,V1-0.3
    s.band(a,b,c,d,0.0,0.7); s.band(a,b,c,d,3.8,4.05); s.band(a,b,c,d,6.15,6.5)
    s.brackets(((a+7.6,c),(b-0.4,c)),3.75,10)
    s.steps(((a+7.6,V0-0.1),(b-0.4,V0-0.1)),0.32,2.3,0.7,4)
    s.rail(((a+7.6,V0-0.4),(b-0.4,V0-0.4)),0.7,1.6,14)  # spindle rails, both porch levels
    s.rail(((a+7.6,V0-0.4),(a+12.6,V0-0.4)),3.8,4.75,14)
    for u in [a+8.2,a+10.1,a+12.0]: s.column(u,V0-0.35,3.8,5.9,0.12)  # balcony turned posts
    # stickwork gable + sunburst pediment + keyhole window (south)
    s.box(a+1.2,a+6.8,c-0.14,c-0.03,6.5,7.9,"trim")
    for u in [a+1.6,a+3.0,a+4.0,a+5.0,a+6.4]: s.box(u-0.08,u+0.08,c-0.2,c-0.12,6.5,7.9,"accent")
    s.box(a+1.2,a+6.8,c-0.2,c-0.12,7.05,7.22,"accent")
    W(s,((a+1.2,c-0.22),(a+6.8,c-0.22)),[0.5],1.5,7.25,8.35,"disc")  # sunburst
    W(s,((a+7.4,c-0.05),(b-0.2,c-0.05)),[0.62],0.85,4.6,5.9,"disc")  # keyhole window head
    W(s,((a+7.4,c-0.05),(b-0.2,c-0.05)),[0.62],0.7,3.9,4.75)

def build():
    s = new_sculptor(); massing(s); openings(s); materials(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 6.5/gable 9.5 m, intersection pyramid 10.4 m, chimney 11.3 m, photo proportions.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=3))
if __name__ == "__main__":
    main()
