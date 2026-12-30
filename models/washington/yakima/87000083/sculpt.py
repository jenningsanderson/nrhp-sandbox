#!/usr/bin/env python3
"""Perrin, Winfield, House (87000083) — manual bespoke sculpt, Yakima County, Washington.
Evidence (S7+photos): Perrin 2st stucco Neo-Classical portico stepped gable parapets end chimneys.
Footprint: Overture 2026-12-16.0 GERS 3eeedf57-e5f1-461a-8402-8a48aeeb891c, 7.0 x 4.9 m in local u/v frame
(u at -89.9 deg from east), area 34.5 m2, rectangularity 1.0; sculpt
origin = footprint ring vertex-mean anchor (-120.5504727, 46.5977312), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "87000083"; NAME = 'Perrin, Winfield, House'; GERS = "3eeedf57-e5f1-461a-8402-8a48aeeb891c"
ANGLE = -89.9; EAVE = 6.8; TOTAL = 9.6
WALL = [0.84, 0.8, 0.72, 1]; ROOF = [0.62, 0.36, 0.28, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "stucco"
ANCHOR = (-120.5504727, 46.5977312)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'3eeedf57-e5f1-461a-8402-8a48aeeb891c','version':1,
  'outline':[[-120.5505049,46.5976996],[-120.5504404,46.5976996],[-120.5504405,46.5977629],[-120.550505,46.5977629],[-120.5505049,46.5976996]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -3.5, 3.5; V0, V1 = -2.47, 2.47   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,axis='u',over=0.35)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.167,0.95,4.25,5.85,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,4.25,5.85,'rect')
    s.win(((U0,V0),(U1,V0)),0.833,0.95,4.25,5.85,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.7,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.25,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.75,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.25,0.95,4.25,5.85,'rect')
    s.win(((U0,V1),(U0,V0)),0.75,0.95,4.25,5.85,'rect')
    s.win(((U1,V0),(U1,V1)),0.25,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.75,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.25,0.95,4.25,5.85,'rect')
    s.win(((U1,V0),(U1,V1)),0.75,0.95,4.25,5.85,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,4.25,5.85,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,4.25,5.85,'rect')
    s.box((U0+U1)/2-2.6,(U0+U1)/2+2.6,V0-2.2,V0,0,0.45,mat='trim')  # portico deck
    for _cu in ((U0+U1)/2-2.3,(U0+U1)/2-0.8,(U0+U1)/2+0.8,(U0+U1)/2+2.3): s.column(_cu,V0-1.95,0.45,6.4,r=0.17)
    s.roof_gable((U0+U1)/2-2.8,(U0+U1)/2+2.8,V0-2.2,V0,6.4,7.9,axis='v',over=0.25)  # pediment
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,3.4,3.58,mat='trim',off=0.04)  # story belt
    s.chimney(U0+(U1-U0)*0.3,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    s.chimney(U0+(U1-U0)*0.57,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 6.8m/total 9.6m from stories+photo proportion; Overture height None noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
