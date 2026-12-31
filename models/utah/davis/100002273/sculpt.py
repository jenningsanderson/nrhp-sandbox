#!/usr/bin/env python3
"""Ron's Phillips 66 Service Station (278 N Main St., Centerville). Evidence: 1960 1-story concrete-block Phillips 66, white painted, flat membrane roofs: oblong service-bay box 32x28 ft with 2 original 10-panel garage doors, smaller hexagonal-storefront office with plate glass on wood bulkhead/3-4-glass door/transom, signature triangular upward-tilted 'batwing' canopy 45 ft each side canted to pump island on 3 splayed pipe posts, blank north elevation, rear clerestory. Photos in Text PDF viewed (west elevation, canopy). Trace includes canopy triangle west; modelled as such. Flat roofs flat.
MATCH: Top candidate score 39.3, 0.7 m, 174 m2; trace shape (box + west canopy triangle) converges with documented plan; accepted.
Frame u at ANG=0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never NRHP point. No procedural generator; explicit dimensions
from nomination Section 7/photos, sculpt_lib primitives only. Stages:
massing() / openings() / materials(); build() = final candidate."""
import math, sys
from pathlib import Path
REF = "100002273"; NAME = "Ron's Phillips 66 Service Station"; GERS = "53666102-678d-4ebc-8c2f-f5e3efa6d407"
ANG = 0; EAVE = 4.6; TOTAL = 4.9
WALL = [0.92, 0.9, 0.84, 1]; ROOF = [0.88, 0.86, 0.8, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "clapboard"
ANCHOR = (-111.87867505000001, 40.92014268333333)
FOOTPRINTS = [{"gersId": GERS, "version": 1, "outline": [[-111.8785851, 40.9201271], [-111.8785853, 40.9202209], [-111.8786874, 40.9202208], [-111.8786871, 40.9201368], [-111.8788169, 40.9200975], [-111.8786885, 40.920053], [-111.8785851, 40.9201271]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("010300000001000000070000002fd0ffbc3af85bc0e8548db9c6754440c48fd6bd3af85bc03f4c67ccc9754440119a136a3cf85bc0ab8c90cbc9754440b17ad1683cf85bc04deceb0ac7754440042b3d893ef85bc0d0d03fc1c5754440c3b7b06e3cf85bc019cbf44bc47544402fd0ffbc3af85bc0e8548db9c6754440", *ANCHOR)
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
    a,b,c,d=U1-8.6,U1-0.2,CV-4.9,CV+4.9
    flat(s,a,b,c,d,4.6)
    s.prism([(a-4.6,c+1.2),(a-5.6,CV),(a-4.6,d-1.2),(a,d-1.2),(a,c+1.2)],0,3.9,"wall",cap="trim")
    s.B.roof_quad("trim",  # light batwing canopy
     (s.T(U0+0.2,CV),4.65),(s.T(a-4.4,c+0.6),3.55),(s.T(a-4.4,d-0.6),3.55),(s.T(U0+0.2,CV),4.65))

def openings(s):
    a,b,c,d=U1-8.6,U1-0.2,CV-4.9,CV+4.9; g=R(a,b,c,d)
    W(s,g["W"],[0.27,0.73],3.1,0.15,3.5,"door")
    # stage-5: explicit 10-panel garage doors (5x2 panel grid strips)
    for vc in [c+0.27*(d-c),c+0.73*(d-c)]:
        for i in range(6): s.box(a-0.14,a-0.05,vc-1.55+i*0.62-0.035,vc-1.55+i*0.62+0.035,0.2,3.45,"trim")
        s.box(a-0.14,a-0.05,vc-1.55,vc+1.55,1.72,1.86,"trim")
    W(s,g["E"],[0.3,0.7],1.2,2.7,3.7); W(s,g["S"],[0.3,0.7],1.3,1.1,3.0)
    W(s,((a-5.6,CV),(a-4.6,c+1.2)),[0.5],2.5,0.55,3.35)  # office plate glass, full scale
    W(s,((a-4.6,d-1.2),(a-5.6,CV)),[0.5],2.5,0.55,3.35)
    W(s,((a-4.6,c+1.2),(a-4.6,d-1.2)),[0.5],1.25,0.15,3.1,"door")
    for u,v in [(U0+1.2,CV),(a-6.5,c+1.6),(a-6.5,d-1.6)]:
     s.column(u,v,0,3.6,0.09,"trim")
    s.box(U0+2.6,U0+3.3,CV-0.9,CV-0.2,0,1.35,"trim")
    s.box(U0+2.6,U0+3.3,CV+0.2,CV+0.9,0,1.35,"trim")

def materials(s):
    a,b,c,d=U1-8.6,U1-0.2,CV-4.9,CV+4.9
    s.band(a,b,c,d,4.15,4.6); s.band(a-4.6,a,c+1.2,d-1.2,3.45,3.9)
    s.box(U0+0.2,a-4.4,CV-0.14,CV+0.14,3.8,4.08,"accent")  # canopy center stripe (dark accent; red not in palette)

def build():
    s = new_sculptor(); massing(s); openings(s); materials(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Service box 4.6 m, office 3.9 m, canopy 3.85 m from photo proportions.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=3))
if __name__ == "__main__":
    main()
