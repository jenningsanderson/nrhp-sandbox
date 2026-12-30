#!/usr/bin/env python3
"""Thurston County Courthouse (81000592) — manual bespoke sculpt, Thurston County, Washington.
Evidence (S7+photos): Thurston Courthouse H-plan raised basement 4st central rectangular tower 2st wings 184x84ft concrete sandstone facing set-back Art Deco pilasters eagle sculptures.
Footprint: Overture 2026-12-16.0 GERS 4cc1c09c-af86-4657-8107-0243b12ca530, 55.3 x 28.5 m in local u/v frame
(u at 89.4 deg from east), area 1173.1 m2, rectangularity 0.75; sculpt
origin = footprint ring vertex-mean anchor (-122.9001739, 47.0376342), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "81000592"; NAME = 'Thurston County Courthouse'; GERS = "4cc1c09c-af86-4657-8107-0243b12ca530"
ANGLE = 89.4; EAVE = 14.0; TOTAL = 15.0
WALL = [0.72, 0.68, 0.6, 1]; ROOF = [0.36, 0.34, 0.32, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "ashlar"
ANCHOR = (-122.9001739, 47.0376342)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'4cc1c09c-af86-4657-8107-0243b12ca530','version':4,
  'outline':[[-122.9001953,47.0373858],[-122.9000488,47.0373848],[-122.9000465,47.0375254],[-122.9000931,47.0375256],[-122.9000921,47.0376081],[-122.9000809,47.037608],[-122.9000807,47.0376218],[-122.9000061,47.0376224],[-122.9000058,47.0376503],[-122.9000997,47.0376506],[-122.9000984,47.0377454],[-122.9000471,47.0377453],[-122.9000453,47.0378849],[-122.9001925,47.037886],[-122.9001925,47.0378716],[-122.9003772,47.0378728],[-122.9003786,47.0377492],[-122.900323,47.0377488],[-122.9003242,47.037639],[-122.9003255,47.0375281],[-122.9003745,47.0375283],[-122.9003763,47.0374022],[-122.9001952,47.0374013],[-122.9001953,47.0373858]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -27.47, 27.82; V0, V1 = -12.74, 15.72   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE-0.12,EAVE+0.30,mat='roof')  # flat roof/parapet
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V1),(U0,V0)),0.1,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.3,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.7,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.9,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.1,0.95,4.35,5.95,'rect')
    s.win(((U0,V1),(U0,V0)),0.3,0.95,4.35,5.95,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,4.35,5.95,'rect')
    s.win(((U0,V1),(U0,V0)),0.7,0.95,4.35,5.95,'rect')
    s.win(((U0,V1),(U0,V0)),0.9,0.95,4.35,5.95,'rect')
    s.win(((U0,V1),(U0,V0)),0.1,0.95,7.85,9.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.3,0.95,7.85,9.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,7.85,9.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.7,0.95,7.85,9.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.9,0.95,7.85,9.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.1,0.95,11.35,12.95,'rect')
    s.win(((U0,V1),(U0,V0)),0.3,0.95,11.35,12.95,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,11.35,12.95,'rect')
    s.win(((U0,V1),(U0,V0)),0.7,0.95,11.35,12.95,'rect')
    s.win(((U0,V1),(U0,V0)),0.9,0.95,11.35,12.95,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V1),(U0,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U1,V1),(U0,V1)),0.056,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.278,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.389,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.611,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.722,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.944,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.056,0.95,4.35,5.95,'rect')
    s.win(((U1,V1),(U0,V1)),0.167,0.95,4.35,5.95,'rect')
    s.win(((U1,V1),(U0,V1)),0.278,0.95,4.35,5.95,'rect')
    s.win(((U1,V1),(U0,V1)),0.389,0.95,4.35,5.95,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,4.35,5.95,'rect')
    s.win(((U1,V1),(U0,V1)),0.611,0.95,4.35,5.95,'rect')
    s.win(((U1,V1),(U0,V1)),0.722,0.95,4.35,5.95,'rect')
    s.win(((U1,V1),(U0,V1)),0.833,0.95,4.35,5.95,'rect')
    s.win(((U1,V1),(U0,V1)),0.944,0.95,4.35,5.95,'rect')
    s.win(((U1,V1),(U0,V1)),0.056,0.95,7.85,9.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.167,0.95,7.85,9.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.278,0.95,7.85,9.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.389,0.95,7.85,9.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,7.85,9.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.611,0.95,7.85,9.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.722,0.95,7.85,9.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.833,0.95,7.85,9.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.944,0.95,7.85,9.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.056,0.95,11.35,12.95,'rect')
    s.win(((U1,V1),(U0,V1)),0.167,0.95,11.35,12.95,'rect')
    s.win(((U1,V1),(U0,V1)),0.278,0.95,11.35,12.95,'rect')
    s.win(((U1,V1),(U0,V1)),0.389,0.95,11.35,12.95,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,11.35,12.95,'rect')
    s.win(((U1,V1),(U0,V1)),0.611,0.95,11.35,12.95,'rect')
    s.win(((U1,V1),(U0,V1)),0.722,0.95,11.35,12.95,'rect')
    s.win(((U1,V1),(U0,V1)),0.833,0.95,11.35,12.95,'rect')
    s.win(((U1,V1),(U0,V1)),0.944,0.95,11.35,12.95,'rect')
    s.win(((U0,V0),(U1,V0)),0.056,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.278,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.389,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.611,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.722,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.944,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.056,0.95,4.35,5.95,'rect')
    s.win(((U0,V0),(U1,V0)),0.167,0.95,4.35,5.95,'rect')
    s.win(((U0,V0),(U1,V0)),0.278,0.95,4.35,5.95,'rect')
    s.win(((U0,V0),(U1,V0)),0.389,0.95,4.35,5.95,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,4.35,5.95,'rect')
    s.win(((U0,V0),(U1,V0)),0.611,0.95,4.35,5.95,'rect')
    s.win(((U0,V0),(U1,V0)),0.722,0.95,4.35,5.95,'rect')
    s.win(((U0,V0),(U1,V0)),0.833,0.95,4.35,5.95,'rect')
    s.win(((U0,V0),(U1,V0)),0.944,0.95,4.35,5.95,'rect')
    s.win(((U0,V0),(U1,V0)),0.056,0.95,7.85,9.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.167,0.95,7.85,9.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.278,0.95,7.85,9.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.389,0.95,7.85,9.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,7.85,9.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.611,0.95,7.85,9.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.722,0.95,7.85,9.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.833,0.95,7.85,9.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.944,0.95,7.85,9.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.056,0.95,11.35,12.95,'rect')
    s.win(((U0,V0),(U1,V0)),0.167,0.95,11.35,12.95,'rect')
    s.win(((U0,V0),(U1,V0)),0.278,0.95,11.35,12.95,'rect')
    s.win(((U0,V0),(U1,V0)),0.389,0.95,11.35,12.95,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,11.35,12.95,'rect')
    s.win(((U0,V0),(U1,V0)),0.611,0.95,11.35,12.95,'rect')
    s.win(((U0,V0),(U1,V0)),0.722,0.95,11.35,12.95,'rect')
    s.win(((U0,V0),(U1,V0)),0.833,0.95,11.35,12.95,'rect')
    s.win(((U0,V0),(U1,V0)),0.944,0.95,11.35,12.95,'rect')
    s.win(((U1,V0),(U1,V1)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.125,0.95,4.35,5.95,'rect')
    s.win(((U1,V0),(U1,V1)),0.375,0.95,4.35,5.95,'rect')
    s.win(((U1,V0),(U1,V1)),0.625,0.95,4.35,5.95,'rect')
    s.win(((U1,V0),(U1,V1)),0.875,0.95,4.35,5.95,'rect')
    s.win(((U1,V0),(U1,V1)),0.125,0.95,7.85,9.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.375,0.95,7.85,9.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.625,0.95,7.85,9.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.875,0.95,7.85,9.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.125,0.95,11.35,12.95,'rect')
    s.win(((U1,V0),(U1,V1)),0.375,0.95,11.35,12.95,'rect')
    s.win(((U1,V0),(U1,V1)),0.625,0.95,11.35,12.95,'rect')
    s.win(((U1,V0),(U1,V1)),0.875,0.95,11.35,12.95,'rect')
    _tc=((U0+U1)/2,(V0+V1)/2)  # tower centre (uv)
    s.box(_tc[0]-1.25,_tc[0]+1.25,_tc[1]-1.25,_tc[1]+1.25,0,17.1,mat='wall')  # square tower
    s.box(_tc[0]-1.4,_tc[0]+1.4,_tc[1]-1.4,_tc[1]+1.4,17.1,17.8,mat='trim')  # crenellated parapet
    s.win(((U0,V1),(U0,V0)), 0.08, 0.7, 11.8, 13.3, 'rect')  # tower window
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,3.5,3.68,mat='trim',off=0.04)  # story belt
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 14.0m/total 15.0m from stories+photo proportion; Overture height 10.254055976867676 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
