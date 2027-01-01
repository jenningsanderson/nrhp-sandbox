#!/usr/bin/env python3
"""Smoot Dairy Farmhouse (1697 N. Main St., Centerville). Evidence: 1936 1.5-story English Tudor Revival brick cottage 39x29 ft, T-shape projecting cross wing north, main gable parallel Main St + cross gable north half, steep gables, pressed-metal shingles rust-purple, multi-color fired brick, dark soldier stringcourses, tapered front chimney with star ties, round-head accents. East facade: north projecting wing (pair 6/1 + 9-light round-head upper), south porch, center round-head door+fanlight under small steep gable, 2 round-head windows flanking chimney; north/south 6/1 groups, south carport flat roof on battered stucco columns, west French door+deck. Photos in Text PDF viewed (east elevation).
MATCH: Point-in-footprint score 90, 0.0 m, 130 m2, 11.6x12.7 m vs documented 11.9x8.8 m + cross wing/carport; accepted.
Frame u at ANG=0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never NRHP point. No procedural generator; explicit dimensions
from nomination Section 7/photos, sculpt_lib primitives only. Stages:
massing() / openings() / materials(); build() = final candidate."""
import math, sys
from pathlib import Path
REF = "16000123"; NAME = 'Smoot Dairy Farmhouse'; GERS = "2df946ce-9f4e-4641-8303-681be7ebe3d4"
ANG = 0; EAVE = 3.7; TOTAL = 7.0
WALL = [0.68, 0.42, 0.3, 1]; ROOF = [0.46, 0.29, 0.37, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "brick"
ANCHOR = (-111.88053528999998, 40.94194734)
FOOTPRINTS = [{"gersId": GERS, "version": 1, "outline": [[-111.880459, 40.9420028], [-111.8805694, 40.9420019], [-111.8805692, 40.9419846], [-111.8805958, 40.9419844], [-111.8805952, 40.9419379], [-111.880582, 40.941938], [-111.8805813, 40.9418878], [-111.8804713, 40.9418887], [-111.8804717, 40.9419236], [-111.880458, 40.9419237], [-111.880459, 40.9420028]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("0103000000010000000b000000029eb47059f85bc0c65e398c93784440efb6c13f5bf85bc08ba2ac84937844405af7ea3e5bf85bc0f62a8df392784440ad7f7cae5bf85bc0cdabdff192784440ef40f8ab5bf85bc074aecd6b9178444090dc9a745bf85bc0096ea46c91784440073eab715bf85bc02ec088c78f78444043a44ba459f85bc0697c15cf8f7844406d23f9a559f85bc051aad8f3907844401ae0826c59f85bc0e569aff490784440029eb47059f85bc0c65e398c93784440", *ANCHOR)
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
    a,b,c,d=U0+1.2,U1-1.6,V0+0.3,V1-2.6
    vol(s,a,b,c,d,3.7,6.9,axis="v")
    vol(s,CU-0.6,U1-0.3,CV+0.8,V1-0.3,3.7,6.7,axis="u")
    porch(s,b-0.2,U1-0.4,V0+0.4,CV-0.6,0.55,3.2,"E",4)
    s.box(CU-1.2,U1-0.4,V0-0.25,V0+2.7,2.72,2.9,"roof")  # flat carport roof, thin slab
    s.box(CU-1.2,U1-0.4,V0-0.25,V0-0.05,2.5,2.72,"trim")  # carport fascia

def openings(s):
    a,b,c,d=U0+1.2,U1-1.6,V0+0.3,V1-2.6; g=R(a,b,c,d)
    W(s,g["E"],[0.5],1.3,0.55,2.95,"arch"); W(s,g["E"],[0.5],1.0,2.95,3.55,"disc")  # round-head door + fanlight; W(s,g["E"],[0.18,0.34,0.78],1.05,0.95,2.75,"arch")
    W(s,g["N"],[0.2,0.42,0.64,0.86],1.05,0.95,2.7)
    W(s,g["S"],[0.2,0.42,0.64,0.86],1.05,0.95,2.7)
    W(s,g["W"],[0.3,0.55,0.8],1.1,0.95,2.7)
    e=R(CU-0.6,U1-0.3,CV+0.8,V1-0.3)
    W(s,e["E"],[0.32,0.68],1.05,0.95,2.7); W(s,e["E"],[0.5],0.95,3.9,5.2,"arch")
    W(s,e["N"],[0.3,0.7],1.0,0.95,2.7)
    # tapered front chimney (stacked, narrowing) with trim cap
    s.box(b-0.2,b+0.85,CV-2.65,CV-1.65,0,2.4,"wall")
    s.box(b-0.1,b+0.75,CV-2.58,CV-1.72,2.4,4.6,"wall")
    s.box(b-0.02,b+0.65,CV-2.52,CV-1.78,4.6,6.5,"wall")
    s.box(b-0.08,b+0.72,CV-2.58,CV-1.72,6.5,6.85,"trim")
    for u,v in [(U1-0.9,V0+0.3),(CU-0.6,V0+0.3)]:  # battered carport columns
        s.box(u-0.34,u+0.34,v-0.34,v+0.34,0,0.9,"trim")
        s.box(u-0.24,u+0.24,v-0.24,v+0.24,0.9,2.72,"trim")

def materials(s):
    a,b,c,d=U0+1.2,U1-1.6,V0+0.3,V1-2.6
    s.band(a,b,c,d,0.0,0.55); s.band(a,b,c,d,3.35,3.7)
    s.band(a,b,c,d,2.95,3.12,mat="accent",off=0.08)  # dark soldier stringcourse
    s.steps(((b,d),(b,c)),0.5,2.0,0.55,3)

def build():
    s = new_sculptor(); massing(s); openings(s); materials(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 3.7/ridge 6.9 m steep Tudor gables, photo proportions.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=3))
if __name__ == "__main__":
    main()
