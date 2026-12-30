#!/usr/bin/env python3
"""Immanuel School of Industries--Department of Public Welfare (03001127) — manual bespoke sculpt, Whatcom County, Washington.
Evidence (S7+photos): Immanuel School hip wide boxed eaves 2st side projection gable chimneys multiple entries.
Footprint: Overture 2026-12-16.0 GERS 0374e685-80d0-42db-9fdb-dac946626e24, 23.2 x 15.9 m in local u/v frame
(u at -44.0 deg from east), area 333.3 m2, rectangularity 0.9; sculpt
origin = footprint ring vertex-mean anchor (-122.4894259, 48.7572802), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "03001127"; NAME = 'Immanuel School of Industries--Department of Public Welfare'; GERS = "0374e685-80d0-42db-9fdb-dac946626e24"
ANGLE = -44.0; EAVE = 6.8; TOTAL = 9.6
WALL = [0.84, 0.78, 0.66, 1]; ROOF = [0.42, 0.36, 0.3, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-122.4894259, 48.7572802)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'0374e685-80d0-42db-9fdb-dac946626e24','version':3,
  'outline':[[-122.4894358,48.7573221],[-122.4895154,48.7573731],[-122.4896453,48.7572851],[-122.4894188,48.75714],[-122.489289,48.7572281],[-122.4893556,48.7572707],[-122.4893337,48.7572856],[-122.489414,48.7573369],[-122.4894358,48.7573221]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -11.96, 11.23; V0, V1 = -10.79, 5.13   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,inset=2.6,over=0.35)
    s.roof_gable(U0+(U1-U0)*0.28,U0+(U1-U0)*0.72,V0,V1,EAVE,TOTAL-0.25,axis='u',over=0.35)  # cross gable
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.1,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.3,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.7,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.9,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.1,0.95,4.25,5.85,'rect')
    s.win(((U0,V0),(U1,V0)),0.3,0.95,4.25,5.85,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,4.25,5.85,'rect')
    s.win(((U0,V0),(U1,V0)),0.7,0.95,4.25,5.85,'rect')
    s.win(((U0,V0),(U1,V0)),0.9,0.95,4.25,5.85,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.167,0.95,4.25,5.85,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,4.25,5.85,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,4.25,5.85,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,4.25,5.85,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,4.25,5.85,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,4.25,5.85,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,4.25,5.85,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,4.25,5.85,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,4.25,5.85,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,4.25,5.85,'rect')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,3.4,3.58,mat='trim',off=0.04)  # story belt
    s.chimney(U0+(U1-U0)*0.3,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    s.chimney(U0+(U1-U0)*0.57,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 6.8m/total 9.6m from stories+photo proportion; Overture height 8.38769817352295 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
