#!/usr/bin/env python3
"""First National Bank of Layton (50 W. Gentile St., Layton). Evidence: 1905/1906-07/1915/1945 1-part commercial block, brick masonry, flat built-up roof, high brick parapet with dogtooth course, long south elevation on Gentile, angled east elevation following Main St with corbelled geometric brick, flush south entrance with classical cast-concrete surround/'First National Bank' panel/date block, south bays divided by brick pilasters with large plate-glass segmental-arch windows, tan paint, west/north mostly blank with glass-block NW. Photos p.1 viewed (south/east). Flat roof modelled flat with parapet.
MATCH: Nearest candidate score 24.8, 15.2 m, 368 m2 wedge trace at Gentile/Main corner converging with angled east wall; named 'First Community Bank' candidate rejected as modern name-similarity trap. Below 34, identity_held.
Frame u at ANG=0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never NRHP point. No procedural generator; explicit dimensions
from nomination Section 7/photos, sculpt_lib primitives only. Stages:
massing() / openings() / materials(); build() = final candidate."""
import math, sys
from pathlib import Path
REF = "06000232"; NAME = 'First National Bank of Layton'; GERS = "37486a35-0d33-4b0e-ab89-788dd3d48f1d"
ANG = 0; EAVE = 5.4; TOTAL = 5.9
WALL = [0.78, 0.68, 0.52, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "brick"
ANCHOR = (-111.96679802000001, 41.06036788)
FOOTPRINTS = [{"gersId": GERS, "version": 2, "outline": [[-111.9667735, 41.0604588], [-111.9669472, 41.0604588], [-111.9669472, 41.060297], [-111.9666611, 41.0602931], [-111.9666611, 41.0603317], [-111.9667735, 41.0604588]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("01030000000100000006000000ed48f59ddffd5bc0b1602c1dbd8744405d3d8276e2fd5bc0b1602c1dbd8744405d3d8276e2fd5bc00186e5cfb78744402fb484c6ddfd5bc055562eafb78744402fb484c6ddfd5bc0bf34fbf2b8874440ed48f59ddffd5bc0b1602c1dbd874440", *ANCHOR)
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
    # stage-5: flat roof stays flat -- thin slab inset behind a raised
    # parapet, no overhanging lid
    s.walls(a, b, c, d, 0, h)
    s.box(a + 0.35, b - 0.35, c + 0.35, d - 0.35, h - 0.52, h - 0.4, "roof")  # recessed below parapet
    s.band(a, b, c, d, h - 0.5, h + 0.42, mat="wall", off=0.14)
    s.band(a, b, c, d, h + 0.42, h + 0.56, mat="trim", off=0.18)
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
    a,b,c,d=U0+0.2,U1-3.4,V0+0.3,V1-0.3
    flat(s,a,b,c,d,5.4)
    s.prism([(b,c),(U1-0.2,c+2.2),(U1-2.6,d),(b,d)],0,5.4,"wall",cap="trim")  # angled east wing, light flat cap behind parapet line

def openings(s):
    a,b,c,d=U0+0.2,U1-3.4,V0+0.3,V1-0.3; g=R(a,b,c,d)
    W(s,g["S"],[0.12,0.3,0.48,0.66],2.3,0.7,3.9,"arch")
    W(s,g["S"],[0.86],1.7,0.15,3.6,"door")
    W(s,g["N"],[0.15,0.4,0.65,0.9],1.1,2.6,4.2)
    W(s,g["W"],[0.3,0.7],1.1,2.6,4.2)
    W(s,((U1-0.2,c+2.2),(U1-2.6,d)),[0.25,0.55,0.85],1.6,0.9,3.8,"arch")
    for t in [0.03,0.21,0.39,0.57,0.75,0.96]:
     s.box(a+(b-a)*t-0.22,a+(b-a)*t+0.22,c-0.18,c+0.05,0,5.0,"wall")

def materials(s):
    a,b,c,d=U0+0.2,U1-3.4,V0+0.3,V1-0.3
    # stage-5: dogtooth course + cornice under raised parapet, classical
    # entrance surround with panel above the south door
    s.band(a,b,c,d,4.35,4.62,mat="trim",off=0.16); s.band(a,b,c,d,0.0,0.5)
    s.brackets(((a,c-0.12),(b,c-0.12)),5.28,26)
    s.box(b-1.75,b+0.55,c-0.34,c+0.02,3.75,4.45,"trim")  # name/date panel
    s.box(b-1.85,b-1.55,c-0.3,c+0.05,0,3.75,"trim"); s.box(b+0.25,b+0.55,c-0.3,c+0.05,0,3.75,"trim")  # surround pilasters
    s.box(b-1.85,b+0.55,c-0.34,c+0.02,3.55,3.78,"trim")

def build():
    s = new_sculptor(); massing(s); openings(s); materials(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Parapet 5.4 m from photo vs 24 m south elevation; flat roof.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=3))
if __name__ == "__main__":
    main()
