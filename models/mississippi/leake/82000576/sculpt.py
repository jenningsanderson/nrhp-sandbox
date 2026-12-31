#!/usr/bin/env python3
"""Jordan House (82000576) - bespoke hand-sculpted NRHP model, stage 5 fix.

Evidence: 1873/1908 2-story Colonial Revival frame house on brick piers, hipped roof, 2 interior brick chimneys, six-bay facade with 1-story gallery wrapping west side, turned columns/balusters (Section 7).
MATCH: assumptive: nearest footprint 20.3 m (<=25 m), score 19.7, area 422.2 m2, north of E. Franklin matching road/corner. Second candidate 01bb0fdb (554.0 m2) south across E. Franklin explicitly rejected. Footprint 30.3x22.7 m bbox may merge gallery/carriage house - footprint problem flagged.
Frame: u west along south facade, v south (front +v to E. Franklin); footprint merges gallery/rear/carriage elements, flagged. Anchor = footprint ring vertex-mean (sculpt origin),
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

REF = "82000576"; NAME = "Jordan House"; GERS = "ca0e0c51-f135-4a14-9eef-16f5c3206f1a"
ANG = 180; EAVE = 7.4; TOTAL = 10.6
U0, U1, V0, V1 = -9.5, 9.5, -4.5, 4.5  # compressed to photo proportions within merged footprint
WALL = [0.92, 0.9, 0.84, 1]; ROOF = [0.35, 0.33, 0.3, 1]; ACCENT = [0.3, 0.36, 0.4, 1]; TEXTURE = "clapboard"
ANCHOR = (-89.53059551, 32.73819294)
FOOTPRINTS = [{"gersId": GERS, "version": 4, "outline": [[-89.5306421, 32.738163], [-89.5306141, 32.7381641], [-89.5306104, 32.738092], [-89.5304283, 32.7380988], [-89.5304343, 32.7382123], [-89.5305387, 32.7382085], [-89.5305434, 32.7382976], [-89.5307522, 32.7382898], [-89.5307474, 32.7381997], [-89.5306442, 32.7382036], [-89.5306421, 32.738163]]}]
WKB = "0103000000010000000b0000005e58480af66156c0020f0c207c5e4040f992d794f56156c0674a46297c5e4040b8ba5285f56156c039b874cc795e4040dd578a89f26156c0c29b7f057a5e40404ecbb4a2f26156c0a2009bbd7d5e4040ca709758f46156c08a90ba9d7d5e4040f4064e6cf46156c08f5b2789805e4040ec5113d8f76156c035fcb847805e4040f85bf1c3f76156c061b5e8537d5e4040f9331713f66156c00de59f747d5e40405e58480af66156c0020f0c207c5e4040"
PTS = footprint_from_wkb(WKB, ANCHOR[0], ANCHOR[1])
T, _th = uv_transform(ANG)
F = ((U0, V1), (U1, V1)); BK = ((U1, V0), (U0, V0))
LF = ((U0, V0), (U0, V1)); RT = ((U1, V1), (U1, V0))

def build():
    s = UVSculptor(PTS, T, _th)

    # Massing: main block, hipped roof, front gallery, gabled projections
    s.walls(U0, U1, V0, V1, 0.7, EAVE)
    s.roof_hip(U0, U1, V0, V1, EAVE, TOTAL, inset=4.6, over=0.5)
    s.box(U0-0.2, U1+0.2, V1, V1+2.7, 3.55, 3.8, mat='roof')   # gallery roof, front
    s.box(U1, U1+2.7, V0, V1+2.7, 3.55, 3.8, mat='roof')       # gallery wraps WEST (+u)
    for i in range(8):
        u = U0 + 0.7 + i * 2.55
        s.column(u, V1+2.45, 0.7, 3.55, r=0.11)     # turned columns
        s.box(u-0.2, u+0.2, V1+2.3, V1+2.6, 3.25, 3.55, mat='trim')  # paired brackets
    for v in (-3.8, -1.3, 1.2, 3.7):
        s.column(U1+2.45, v, 0.7, 3.55, r=0.11)
    for uc in (-5.5, 5.0):
        s.walls(uc-2.1, uc+2.1, V1-0.6, V1+1.1, 0.7, 8.3)
        s.roof_gable(uc-2.1, uc+2.1, V1-0.6, V1+1.1, 8.3, 9.8, axis='v', over=0.3)
    # west gabled bay above side gallery
    s.walls(U1-0.4, U1+1.5, -1.6, 2.4, 0.7, 8.3)
    s.roof_gable(U1-0.4, U1+1.5, -1.6, 2.4, 8.3, 9.7, axis='u', over=0.3)
    s.chimney(-4, 0, 8.6, 11.2, w=0.85)
    s.chimney(4, 0, 8.6, 11.2, w=0.85)


    # Openings: six-bay facade, center entry, attic windows
    for t in (0.10, 0.26, 0.42, 0.58, 0.74, 0.90):
        s.win(F, t, 1.1, 1.4, 3.3)
        s.win(F, t, 1.1, 4.5, 6.8)
    s.win(F, 0.5, 1.6, 0.7, 3.4, kind='door')
    s.win(F, 0.5, 1.8, 3.5, 3.95)
    for uc in (-5.5, 5.0):
        PF = ((uc-2.1, V1+1.1), (uc+2.1, V1+1.1))
        s.win(PF, 0.5, 0.85, 7.3, 8.15)             # square leaded attic window
    WF = ((U1+1.5, 2.4), (U1+1.5, -1.6))
    s.win(WF, 0.5, 0.85, 7.3, 8.15)
    s.win(WF, 0.5, 1.05, 4.5, 6.8)
    s.win(WF, 0.5, 1.1, 0.7, 3.3, kind='door')      # side-gallery doorway
    for seg in (LF, RT):
        for t in (0.3, 0.55, 0.8):
            s.win(seg, t, 1.05, 1.4, 3.3); s.win(seg, t, 1.05, 4.5, 6.8)
    for t in (0.18, 0.38, 0.62, 0.82):              # rear elevation, not blank
        s.win(BK, t, 1.05, 1.4, 3.3); s.win(BK, t, 1.05, 4.5, 6.8)
    # NOTE: no shutters - Section 7: windows 'never closed by shutter blinds'
    s.steps(F, 0.5, w=2.6, top=0.7, n=4)


    # Materials/detail: gallery rail, cornice band, piers
    s.rail(((U0, V1+2.45), (U1+2.45, V1+2.45)), 0.75, 1.65, n=25)  # turned balusters
    s.rail(((U1+2.45, V1+2.45), (U1+2.45, V0)), 0.75, 1.65, n=13)
    s.band(U0, U1, V0, V1, EAVE-0.35, EAVE-0.05, mat='trim')
    for u in (-8.5, -4.25, 0, 4.25, 8.5):
        s.box(u-0.3, u+0.3, V1-0.5, V1+0.1, 0, 0.75, mat='wall')

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "2-story Colonial Revival frame, hipped roof; footprint ML h 5.65 partial, photo proportion", photo_credit="NRHP nomination Photos PDF")

def main():
    print(write_model(SPEC, build().B.g, HERE, "candidate"))

if __name__ == "__main__":
    main()
