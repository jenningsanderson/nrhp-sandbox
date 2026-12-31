#!/usr/bin/env python3
"""Drane, Col. James, House (83000950) - bespoke hand-sculpted NRHP model, stage 5 fix.

Evidence: 1846-48 clapboard heavy-timber I-house, central hall/dogtrot breezeway first story, full-width shed-roof front porch on square posts, 1-story shed-roof rear appendage with cabinet rooms and loggia porch (Section 7).
MATCH: score 39.7, dist 0.3 m, area 170.0 m2, margin 24.8; outline 10.7x15.8 m rotated -18 deg fits I-house plus porch/appendage.
Frame: u WSW along front, v SE (front +v, facade view from southwest); outline rotated -18 deg. Anchor = footprint ring vertex-mean (sculpt origin),
never the NRHP point. Overture release 2026-12-16.0.
Stage 5 fix addressing independent judge largest discrepancy; held awaiting re-judge, no new score claimed.
"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
for _p in [HERE, *HERE.parents]:
    if (_p / "pipeline" / "sculpt_lib.py").exists():
        sys.path.insert(0, str(_p / "pipeline")); sys.path.insert(0, str(_p / "pipeline" / "manual")); break
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

REF = "83000950"; NAME = "Drane, Col. James, House"; GERS = "995e65f9-79ed-4241-8b17-4828ab6c15e3"
ANG = -108; EAVE = 6.4; TOTAL = 8.6
U0, U1, V0, V1 = -7.9, 7.9, -5.4, 5.4
WALL = [0.92, 0.9, 0.84, 1]; ROOF = [0.5, 0.42, 0.32, 1]; ACCENT = [0.35, 0.38, 0.4, 1]; TEXTURE = "clapboard"
ANCHOR = (-89.40064435, 33.2954374)
FOOTPRINTS = [{"gersId": GERS, "version": 4, "outline": [[-89.4007252, 33.2953839], [-89.4006157, 33.2953546], [-89.4005635, 33.2954909], [-89.400673, 33.2955202], [-89.4007252, 33.2953839]]}]
WKB = "01030000000100000005000000b72b4f7ba55956c0e921bf23cfa54040e87008b0a35956c091dcf52dcea540402a1e17d5a25956c0ffe153a5d2a54040f9d85da0a45956c058271d9bd3a54040b72b4f7ba55956c0e921bf23cfa54040"
PTS = footprint_from_wkb(WKB, ANCHOR[0], ANCHOR[1])
T, _th = uv_transform(ANG)
F = ((U0, V1), (U1, V1)); BK = ((U1, V0), (U0, V0))
LF = ((U0, V0), (U0, V1)); RT = ((U1, V1), (U1, V0))

def build():
    s = UVSculptor(PTS, T, _th)

    # Massing: I-house block, side-gable roof, front porch, rear appendage
    s.walls(U0, U1, -3.2, 3.4, 0.6, EAVE)
    s.roof_gable(U0, U1, -3.2, 3.4, EAVE, TOTAL, axis='u', over=0.45)
    s.shed_v_step = 30
    s.roof_shed_v(U0, U1, 3.2, V1+0.3, 4.15, 3.35)  # full-width front porch shed
    for i in range(7):
        u = U0 + 0.6 + i * 2.45
        s.box(u-0.11, u+0.11, V1-0.35, V1-0.13, 0.6, 3.4, mat='trim')  # square posts
    # rear appendage: cabinet rooms flanking OPEN central loggia porch
    s.walls(U0+0.8, -2.2, V0, -3.2, 0.6, 3.5)
    s.walls(2.2, U1-0.8, V0, -3.2, 0.6, 3.5)
    s.box(U0+0.8, U1-0.8, V0, -3.2, 0.45, 0.65, mat='wall')  # loggia floor
    for u in (-2.2, 0, 2.2):
        s.box(u-0.11, u+0.11, V0+0.1, V0+0.32, 0.65, 3.4, mat='trim')  # loggia posts
    s.roof_shed_v(U0+0.8, U1-0.8, V0-0.3, -3.0, 3.35, 4.3)  # single clean shed plane
    s.box(U0, U1, V1+0.18, V1+0.42, 3.2, 3.42, mat='trim')  # porch fascia, clean edge
    s.chimney(U0+0.15, 0.1, 6.2, 9.3, w=1.0)
    s.chimney(U1-0.15, 0.1, 6.2, 9.3, w=1.0)


    # Openings: 5 upper windows, dogtrot doors, end windows
    FF = ((U0, 3.4), (U1, 3.4))
    for t in (0.12, 0.31, 0.5, 0.69, 0.88):
        s.win(FF, t, 1.05, 4.4, 6.0)
    for t in (0.22, 0.78):
        s.win(FF, t, 1.1, 0.8, 3.1, kind='door')
        s.win(FF, t, 1.0, 1.3, 2.9) if False else None
    s.win(FF, 0.5, 1.7, 0.6, 3.2, kind='door')      # breezeway opening
    for seg in (LF, RT):
        s.win(seg, 0.5, 1.0, 4.4, 6.0)
        s.win(seg, 0.5, 1.0, 1.2, 2.9)
    for seg in (((U1-0.8, V0), (2.2, V0)), ((-2.2, V0), (U0+0.8, V0))):
        s.win(seg, 0.5, 0.95, 1.2, 2.9)             # cabinet-room windows
    LG = ((2.2, -3.2), (-2.2, -3.2))
    s.win(LG, 0.5, 1.5, 0.65, 3.2, kind='door')     # breezeway door into loggia
    for t in (0.12, 0.88):
        s.win(FF, t, 1.0, 1.2, 2.9)                 # lower front windows
    s.steps(FF, 0.5, w=2.2, top=0.6, n=3)


    # Materials/detail: porch floor, eave trim, piers
    s.box(U0, U1, 3.4, V1, 0.45, 0.65, mat='wall')
    s.band(U0, U1, -3.2, 3.4, EAVE-0.3, EAVE-0.05, mat='trim')

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "2-story I-house, wood-shingle roof; photo proportion", photo_credit="NRHP nomination Photos PDF")

def main():
    print(write_model(SPEC, build().B.g, HERE, "candidate"))

if __name__ == "__main__":
    main()
