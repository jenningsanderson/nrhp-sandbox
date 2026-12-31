#!/usr/bin/env python3
"""Hill, Joseph and Ann, Cabin (2133 W. 1000 South, Layton). Evidence: 1851-58 1-story single-pen log cabin 19x15.5 ft, longer sides E/W, round logs double saddle notch, concrete pad, wood-shingle gable roof wider overhang, interior brick chimney east of ridge near north end, openings west door+window (originally faced west), north window, east door, south none, 6/6 windows wood surrounds; SE corner of parcel, backyard of 2000 house, gazebo west, outhouse south. Photos in Text PDF viewed (west + SW elevations).
MATCH: Top candidates rejected: 388 m2 = 2000 house, 296 m2 neighbor. 3rd candidate 37 m2 at 61.8 m NE chosen by size convergence (documented ~27 m2 cabin) + SE-backyard position; identity_held for distance.
Frame u at ANG=0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never NRHP point. No procedural generator; explicit dimensions
from nomination Section 7/photos, sculpt_lib primitives only. Stages:
massing() / openings() / materials(); build() = final candidate."""
import math, sys
from pathlib import Path
REF = "15000130"; NAME = 'Hill, Joseph and Ann, Cabin'; GERS = "0a4b7543-757b-4c80-9487-9327c0f85cf3"
ANG = 0; EAVE = 2.6; TOTAL = 4.1
WALL = [0.47, 0.34, 0.22, 1]; ROOF = [0.38, 0.29, 0.21, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "clapboard"
ANCHOR = (-112.00516845, 41.0451324)
FOOTPRINTS = [{"gersId": GERS, "version": 1, "outline": [[-112.0051938, 41.0451751], [-112.0052057, 41.0451411], [-112.0051658, 41.0451331], [-112.0051787, 41.045095], [-112.0051458, 41.0450891], [-112.0051209, 41.045161], [-112.0051938, 41.0451751]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("010300000001000000070000001649601855005cc0f98b344cc88544402ed0494a55005cc04d1afe2ec7854440b183efa254005cc0ca3be2ebc6854440b1c80ad954005cc0481b47acc58544408dad0c4f54005cc0faf3c87ac5854440ab819ce653005cc0ff06edd5c78544401649601855005cc0f98b344cc8854440", *ANCHOR)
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
    a,b,c,d=CU-2.9,CU+2.9,CV-2.35,CV+2.35
    vol(s,a,b,c,d,2.6,4.0,axis="u",over=0.45)

def openings(s):
    a,b,c,d=CU-2.9,CU+2.9,CV-2.35,CV+2.35; g=R(a,b,c,d)
    W(s,g["W"],[0.32],1.05,0.15,2.15,"door"); W(s,g["W"],[0.74],0.95,0.95,2.05)
    W(s,g["N"],[0.5],0.95,0.95,2.05); W(s,g["E"],[0.5],1.05,0.15,2.15,"door")
    s.chimney(b-0.9,CV+0.55,3.2,4.7,0.5)

def materials(s):
    a,b,c,d=CU-2.9,CU+2.9,CV-2.35,CV+2.35
    for h in [0.45,0.9,1.35,1.8,2.25]: s.band(a,b,c,d,h,h+0.09,off=0.05)
    s.band(a,b,c,d,0.0,0.18)
    s.box(a-0.12,a-0.02,CV-1.35,CV-1.12,0.1,2.25,"trim"); s.box(a-0.12,a-0.02,CV+0.35,CV+1.55,2.08,2.28,"trim")  # wood door/window surrounds, west front

def build():
    s = new_sculptor(); massing(s); openings(s); materials(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 2.6/ridge 4.0 m, documented 5.8x4.7 m cabin, photo proportions.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=3))
if __name__ == "__main__":
    main()
