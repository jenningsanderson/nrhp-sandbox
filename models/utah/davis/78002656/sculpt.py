#!/usr/bin/env python3
"""Farmer's Union Building (State and W. Gentile Sts., Layton). Evidence: 1890+additions+1930 2-story white painted brick, roughly square plan, stone foundation, flat-ish roof (present appearance: cornice/pinnacles/pent corner/pediment removed 1930, modelled present); two front elevations east+north: east pairs of 1/1 windows in segmentally arched bays with pilasters/Corinthian mullions/foliated scroll panels, north similar smaller square bays, ground floor new fenestration. Photos p.1 viewed (NE corner). Frame rotated 29 deg to trace; local south side = east front, local east end = north front. Flat roof with parapet.
MATCH: Top named candidate 'Aloha Golf' (126 m2) rejected by name/size; two large overlapping traces NW are halves of same building, larger chosen (398 m2, score 8.5, 31.5 m) by square-plan/size convergence with documented block at Gentile/State. Identity_held.
Frame u at ANG=29 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never NRHP point. No procedural generator; explicit dimensions
from nomination Section 7/photos, sculpt_lib primitives only. Stages:
massing() / openings() / materials(); build() = final candidate."""
import math, sys
from pathlib import Path
REF = "78002656"; NAME = "Farmer's Union Building"; GERS = "d1187db1-e2cc-4e1d-aacc-4f924c106fd2"
ANG = 29; EAVE = 7.6; TOTAL = 8.0
WALL = [0.92, 0.9, 0.84, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "brick"
ANCHOR = (-111.96601495, 41.06068915)
FOOTPRINTS = [{"gersId": GERS, "version": 1, "outline": [[-111.9658146, 41.0607072], [-111.9658885, 41.0608077], [-111.9662153, 41.0606711], [-111.9661414, 41.0605706], [-111.9658146, 41.0607072]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("01030000000100000005000000f53f0ae8cffd5bc0dd50e740c587444048c5ff1dd1fd5bc0286cf58bc88744404599b278d6fd5bc0fb271312c4874440f213bd42d5fd5bc0af0c05c7c0874440f53f0ae8cffd5bc0dd50e740c5874440", *ANCHOR)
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
    a,b,c,d=U0+5.2,U1-5.2,V0+0.8,V1-0.8
    flat(s,a,b,c,d,7.6)

def openings(s):
    a,b,c,d=U0+5.2,U1-5.2,V0+0.8,V1-0.8; g=R(a,b,c,d)
    # stage-5: upper paired arched bays; ground floor distinct storefront
    W(s,g["S"],[0.1,0.2,0.32,0.42,0.54,0.64,0.76,0.86],1.05,4.3,6.9,"arch")
    W(s,g["E"],[0.14,0.3,0.5,0.7,0.86],1.05,4.3,6.9,"arch")
    W(s,g["S"],[0.16,0.38,0.6,0.82],2.5,0.55,3.35)  # wide ground-floor storefront glazing
    W(s,g["E"],[0.25,0.55,0.85],2.2,0.55,3.35)
    W(s,g["N"],[0.15,0.35,0.55,0.75,0.9],1.05,4.3,6.9)
    W(s,g["N"],[0.25,0.55,0.85],1.4,0.8,3.3)
    W(s,g["W"],[0.2,0.5,0.8],1.05,4.3,6.9); W(s,g["W"],[0.35,0.7],1.2,0.8,3.3)
    W(s,g["S"],[0.95],1.5,0.15,3.3,"door")
    for t in [0.04,0.26,0.48,0.7,0.92]:
     s.box(a+(b-a)*t-0.2,a+(b-a)*t+0.2,c-0.16,c+0.05,0,7.2,"wall")

def materials(s):
    a,b,c,d=U0+5.2,U1-5.2,V0+0.8,V1-0.8
    s.band(a,b,c,d,0.0,0.6); s.band(a,b,c,d,3.7,4.05,mat="trim",off=0.12); s.band(a,b,c,d,7.0,7.35,mat="trim",off=0.14)  # cornice under parapet

def build():
    s = new_sculptor(); massing(s); openings(s); materials(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Parapet 7.6 m, 2-story photo proportions; flat roof.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=3))
if __name__ == "__main__":
    main()
