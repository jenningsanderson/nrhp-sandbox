#!/usr/bin/env python3
"""Irish, William N., House (92000280) — manual bespoke sculpt, Yakima County, Washington.
Evidence (S7+photos): 2.5st hip + cross-gables/dormers beveled siding dentil cornice paired brackets.
Footprint: Overture 2026-12-16.0 GERS 3ba9d4b6-2db1-47f4-a263-d39ddbe47be1, 19.7 x 13.0 m in local u/v frame
(u at 0.0 deg from east), area 256.9 m2, rectangularity 1.0; sculpt
origin = footprint ring vertex-mean anchor (-120.5464501, 46.5955239), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "92000280"; NAME = 'Irish, William N., House'; GERS = "3ba9d4b6-2db1-47f4-a263-d39ddbe47be1"
ANGLE = 0.0; EAVE = 7.2; TOTAL = 10.4
WALL = [0.88, 0.86, 0.8, 1]; ROOF = [0.38, 0.36, 0.34, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-120.5464501, 46.5955239)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'3ba9d4b6-2db1-47f4-a263-d39ddbe47be1','version':2,
  'outline':[[-120.5463213,46.5955829],[-120.5465788,46.5955829],[-120.5465788,46.5954649],[-120.5463213,46.5954649],[-120.5463213,46.5955829]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -9.85, 9.85; V0, V1 = -6.52, 6.52   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,inset=2.6,over=0.35)
    s.roof_gable(U0+(U1-U0)*0.28,U0+(U1-U0)*0.72,V0,V1,EAVE,TOTAL-0.25,axis='u',over=0.35)  # cross gable
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U1,V0),(U1,V1)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,3.73,5.33,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,3.73,5.33,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,3.73,5.33,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U1,V0),(U1,V1)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V0),(U1,V0)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.125,0.95,3.73,5.33,'rect')
    s.win(((U0,V0),(U1,V0)),0.375,0.95,3.73,5.33,'rect')
    s.win(((U0,V0),(U1,V0)),0.625,0.95,3.73,5.33,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,3.73,5.33,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,3.73,5.33,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,3.73,5.33,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,3.73,5.33,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,3.73,5.33,'rect')
    s.win(((U0,V1),(U0,V0)),0.25,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.75,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.25,0.95,3.73,5.33,'rect')
    s.win(((U0,V1),(U0,V0)),0.75,0.95,3.73,5.33,'rect')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,2.88,3.06,mat='trim',off=0.04)  # story belt
    s.dormer(U1-0.55,V0+(V1-V0)*0.25,'E',EAVE+0.25,w=1.15,h=1.45,depth=1.45)
    s.dormer(U1-0.55,V0+(V1-V0)*0.75,'E',EAVE+0.25,w=1.15,h=1.45,depth=1.45)
    s.chimney(U0+(U1-U0)*0.72,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 7.2m/total 10.4m from stories+photo proportion; Overture height 6.050398349761963 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
