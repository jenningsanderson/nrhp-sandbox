#!/usr/bin/env python3
"""Delphi School (90001075) — manual bespoke sculpt, Thurston County, Washington.
Evidence (S7+photos): Delphi School 1st rectangular gable composition open eaves exposed rafters drop siding hip vestibule SE full-width east porch turned posts sign.
Footprint: Overture 2026-12-16.0 GERS 120e8a5f-3d38-4b53-b76c-a7d95a09ee64, 17.6 x 11.5 m in local u/v frame
(u at -5.1 deg from east), area 201.0 m2, rectangularity 0.99; sculpt
origin = footprint ring vertex-mean anchor (-123.0198345, 46.9793011), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "90001075"; NAME = 'Delphi School'; GERS = "120e8a5f-3d38-4b53-b76c-a7d95a09ee64"
ANGLE = -5.1; EAVE = 3.8; TOTAL = 6.2
WALL = [0.88, 0.86, 0.8, 1]; ROOF = [0.38, 0.36, 0.34, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-123.0198345, 46.9793011)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'120e8a5f-3d38-4b53-b76c-a7d95a09ee64','version':2,
  'outline':[[-123.0197123,46.9793456],[-123.0199423,46.9793598],[-123.0199567,46.9792564],[-123.0197267,46.9792426],[-123.0197123,46.9793456]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -8.8, 8.8; V0, V1 = -5.75, 5.73   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,axis='u',over=0.35)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U1,V0),(U1,V1)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U1,V0),(U1,V1)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V0),(U1,V0)),0.1,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.3,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.7,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.9,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.1,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.3,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.7,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.9,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.25,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.75,0.95,0.85,2.45,'rect')
    _pr=(U1,U1+1.9,V0+0.4,V1-0.4); s.box(_pr[0],_pr[1],_pr[2],_pr[3],0,0.42,mat='trim')  # porch deck
    s.box(_pr[0]-0.15,_pr[1]+0.15,_pr[2]-0.15,_pr[3]+0.15,2.85,3.0700000000000003,mat='roof')  # porch roof
    for _cv in [V0+0.7,(V0+V1)/2,V1-0.7]: s.column(U1+1.65,_cv,0.42,2.85,r=0.13)
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.chimney(U0+(U1-U0)*0.72,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    s.box(U1+0.05,U1+0.28,(V0+V1)/2-2.8,(V0+V1)/2+2.8,EAVE-1.15,EAVE-0.45,mat='accent')  # sign band
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 3.8m/total 6.2m from stories+photo proportion; Overture height 4.674335956573486 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
