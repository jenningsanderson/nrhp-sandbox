#!/usr/bin/env python3
"""St. Joseph's Mission (76001925) — manual bespoke sculpt, Yakima County, Washington.
Evidence (S7+photos): St Joseph Mission 1st log cruciform chapel dovetail gable shake board-batten gables iron cross E gable doors both ends.
Footprint: Overture 2026-12-16.0 GERS ab4d4747-1ba2-442a-94dd-7a930ee24baf, 6.9 x 6.4 m in local u/v frame
(u at -87.7 deg from east), area 40.5 m2, rectangularity 0.91; sculpt
origin = footprint ring vertex-mean anchor (-120.759676, 46.5315468), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "76001925"; NAME = "St. Joseph's Mission"; GERS = "ab4d4747-1ba2-442a-94dd-7a930ee24baf"
ANGLE = -87.7; EAVE = 3.2; TOTAL = 5.4
WALL = [0.5, 0.4, 0.3, 1]; ROOF = [0.46, 0.42, 0.38, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-120.759676, 46.5315468)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'ab4d4747-1ba2-442a-94dd-7a930ee24baf','version':3,
  'outline':[[-120.7597339,46.5315715],[-120.7597302,46.5315088],[-120.7596593,46.5315108],[-120.759661,46.5315392],[-120.7596484,46.5315395],[-120.7596499,46.5315659],[-120.7596625,46.5315655],[-120.759663,46.5315734],[-120.7597339,46.5315715]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -2.91, 4.03; V0, V1 = -4.32, 2.09   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,axis='u',over=0.35)
    s.roof_gable(U0+(U1-U0)*0.28,U0+(U1-U0)*0.72,V0,V1,EAVE,TOTAL-0.25,axis='v',over=0.35)  # cross gable
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U1,V0),(U1,V1)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U1,V0),(U1,V1)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V0),(U1,V0)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.25,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.75,0.95,0.85,2.45,'rect')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.box(U1-0.06,U1+0.06,(V0+V1)/2-0.06,(V0+V1)/2+0.06,5.2,6.3,mat='accent')  # iron cross stem
    s.box(U1-0.06,U1+0.06,(V0+V1)/2-0.45,(V0+V1)/2+0.45,5.85,6.0,mat='accent')  # cross arm
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 3.2m/total 5.4m from stories+photo proportion; Overture height 2.534109592437744 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
