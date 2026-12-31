#!/usr/bin/env python3
"""Weir, Col. John, House (97001378) - bespoke hand-sculpted NRHP model, stage 5 fix.

Evidence: 1878 1-story weatherboard side-gabled Greek Revival house, east facade 5 bays with reconstructed central gabled portico (boxed columns), paired 4-panel doors, 6/6 windows (Section 7).
MATCH: assumptive: nearest footprint 16.6 m (<=25 m), score 23.4, 143.3 m2, west of Ann St. matching east facade/road; ML rectangle covers U-plan bbox. Second candidate 4f6f65ae (186.7 m2, 24.2 m, north) not chosen - farther and off the Ann St. frontage; identity flagged assumptive.
Frame: u SSW along east facade, v ESE (front +v to Ann St.); U-plan rear wings west (-v). Anchor = footprint ring vertex-mean (sculpt origin),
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

REF = "97001378"; NAME = "Weir, Col. John, House"; GERS = "ae5c2b4f-b288-496f-a866-412e148f4690"
ANG = -114; EAVE = 4.6; TOTAL = 6.8
U0, U1, V0, V1 = -5.7, 5.7, -6.3, 6.3
WALL = [0.92, 0.9, 0.84, 1]; ROOF = [0.4, 0.38, 0.35, 1]; ACCENT = [0.3, 0.36, 0.4, 1]; TEXTURE = "clapboard"
ANCHOR = (-89.2889787, 33.257929625)
FOOTPRINTS = [{"gersId": GERS, "version": 4, "outline": [[-89.2890159, 33.2579993], [-89.2890652, 33.2579053], [-89.2889415, 33.2578599], [-89.2888922, 33.257954], [-89.2890159, 33.2579993]]}]
WKB = "0103000000010000000500000089a18b3c7f5256c009f2fd1e06a14040591a530b805256c0877b760a03a14040433d7d047e5256c094b99e8d01a1404073c4b5357d5256c0aaeffca204a1404089a18b3c7f5256c009f2fd1e06a14040"
PTS = footprint_from_wkb(WKB, ANCHOR[0], ANCHOR[1])
T, _th = uv_transform(ANG)
F = ((U0, V1), (U1, V1)); BK = ((U1, V0), (U0, V0))
LF = ((U0, V0), (U0, V1)); RT = ((U1, V1), (U1, V0))

def build():
    s = UVSculptor(PTS, T, _th)

    # Massing: main block, side-gable roof, rear U wings, portico
    s.walls(U0, U1, -0.5, V1, 0.55, EAVE)
    s.roof_gable(U0, U1, -0.5, V1, EAVE, TOTAL, axis='u', over=0.45)
    for uc in (-4.4, 4.4):
        s.walls(uc-1.3, uc+1.3, V0, -0.5, 0.55, 4.2)   # rear wings, recess cut between
        s.roof_gable(uc-1.3, uc+1.3, V0, -0.5, 4.2, 5.9, axis='v', over=0.35)
    # recessed rear porch within the U: deck, attenuated columns, shed roof
    s.box(-3.1, 3.1, V0, -0.5, 0.35, 0.58, mat='wall')
    s.shed_v_step = 30
    s.roof_shed_v(-3.1, 3.1, V0-0.2, -0.3, 4.05, 4.55)
    for u in (-2.85, -0.95, 0.95, 2.85):
        s.column(u, V0+0.35, 0.58, 4.1, r=0.09)
    # central gabled portico, east front
    s.roof_gable(-1.7, 1.7, V1-0.2, V1+1.9, 3.85, 5.15, axis='v', over=0.2)
    for u in (-1.45, 1.45):
        s.box(u-0.16, u+0.16, V1+1.55, V1+1.87, 0.55, 3.85, mat='trim')


    # Openings: 5-bay east facade, paired doors, side bays
    for t in (0.12, 0.31, 0.69, 0.88):
        s.win(F, t, 1.05, 1.3, 3.7)
    s.win(F, 0.5, 1.7, 0.55, 3.5, kind='door')
    for t in (0.18, 0.42, 0.66, 0.88):
        s.win(LF, t, 1.0, 1.3, 3.7)
    for t in (0.18, 0.66, 0.88):
        s.win(RT, t, 1.0, 1.3, 3.7)
    s.win(RT, 0.42, 1.1, 0.55, 3.5, kind='door')    # south door substitution
    for uc in (-4.4, 4.4):
        s.win(BK, (uc-U0)/(U1-U0), 1.0, 1.3, 3.5)
    RP = ((3.1, -0.5), (-3.1, -0.5))                # rear porch doors/windows
    s.win(RP, 0.5, 1.4, 0.58, 3.5, kind='door')
    s.win(RP, 0.18, 1.0, 1.3, 3.7); s.win(RP, 0.82, 1.0, 1.3, 3.7)
    s.steps(F, 0.5, w=2.4, top=0.55, n=3)


    # Materials/detail: eave trim, piers, porch floor
    s.band(U0, U1, -0.5, V1, EAVE-0.32, EAVE-0.05, mat='trim')  # entablature
    s.band(U0, U1, -0.5, V1, 3.95, 4.12, mat='trim')
    for u in (U0+0.18, U1-0.18):                    # corner pilasters
        s.box(u-0.18, u+0.18, V1-0.05, V1+0.16, 0.55, EAVE-0.3, mat='trim')
    s.box(-1.9, 1.9, V1, V1+1.95, 0.35, 0.58, mat='wall')
    for u in (-5, -2.5, 0, 2.5, 5):
        s.box(u-0.28, u+0.28, V1-0.55, V1+0.05, 0, 0.6, mat='wall')

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "1-story Greek Revival, side-gabled; photo proportion", photo_credit="NRHP nomination Photos PDF")

def main():
    print(write_model(SPEC, build().B.g, HERE, "candidate"))

if __name__ == "__main__":
    main()
