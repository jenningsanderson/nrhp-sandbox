#!/usr/bin/env python3
"""Port Townsend Carnegie Library (82004908) — manual bespoke sculpt, Jefferson County, Washington.
Evidence (S7+photos): Carnegie Library stucco hip chimneys both ends S entry window trios long stair.
Footprint: Overture 2026-12-16.0 GERS e79c3c6d-eb12-4ade-b59e-b853c299629c, 25.5 x 26.6 m in local u/v frame
(u at 31.9 deg from east), area 565.3 m2, rectangularity 0.83; sculpt
origin = footprint ring vertex-mean anchor (-122.7635653, 48.1165713), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "82004908"; NAME = 'Port Townsend Carnegie Library'; GERS = "e79c3c6d-eb12-4ade-b59e-b853c299629c"
ANGLE = 31.9; EAVE = 7.2; TOTAL = 10.0
WALL = [0.84, 0.8, 0.72, 1]; ROOF = [0.4, 0.36, 0.32, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "stucco"
ANCHOR = (-122.7635653, 48.1165713)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'e79c3c6d-eb12-4ade-b59e-b853c299629c','version':2,
  'outline':[[-122.7636709,48.1165472],[-122.7636866,48.1165406],[-122.7636734,48.1165266],[-122.7636563,48.1165084],[-122.7636179,48.1165244],[-122.7635474,48.1164493],[-122.7632954,48.1165547],[-122.7633693,48.1166334],[-122.7634115,48.1166157],[-122.7635286,48.1167405],[-122.763761,48.1166432],[-122.7636709,48.1165472]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -9.45, 16.06; V0, V1 = -12.15, 14.44   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,inset=2.6,over=0.35)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.1,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.3,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.7,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.9,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.1,0.95,4.45,6.05,'rect')
    s.win(((U0,V0),(U1,V0)),0.3,0.95,4.45,6.05,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,4.45,6.05,'rect')
    s.win(((U0,V0),(U1,V0)),0.7,0.95,4.45,6.05,'rect')
    s.win(((U0,V0),(U1,V0)),0.9,0.95,4.45,6.05,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.1,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.3,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.7,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.9,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.1,0.95,4.45,6.05,'rect')
    s.win(((U0,V1),(U0,V0)),0.3,0.95,4.45,6.05,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,4.45,6.05,'rect')
    s.win(((U0,V1),(U0,V0)),0.7,0.95,4.45,6.05,'rect')
    s.win(((U0,V1),(U0,V0)),0.9,0.95,4.45,6.05,'rect')
    s.win(((U1,V0),(U1,V1)),0.1,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.3,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.7,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.9,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.1,0.95,4.45,6.05,'rect')
    s.win(((U1,V0),(U1,V1)),0.3,0.95,4.45,6.05,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,4.45,6.05,'rect')
    s.win(((U1,V0),(U1,V1)),0.7,0.95,4.45,6.05,'rect')
    s.win(((U1,V0),(U1,V1)),0.9,0.95,4.45,6.05,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,4.45,6.05,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,4.45,6.05,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,4.45,6.05,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,4.45,6.05,'rect')
    _pr=(U0+0.4,U1-0.4,V0-1.9,V0); s.box(_pr[0],_pr[1],_pr[2],_pr[3],0,0.42,mat='trim')  # porch deck
    s.box(_pr[0]-0.15,_pr[1]+0.15,_pr[2]-0.15,_pr[3]+0.15,2.85,3.0700000000000003,mat='roof')  # porch roof
    for _cu in [U0+0.7,(U0+U1)/2,U1-0.7]: s.column(_cu,V0-1.65,0.42,2.85,r=0.13)
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,3.6,3.78,mat='trim',off=0.04)  # story belt
    s.chimney(U0+(U1-U0)*0.3,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    s.chimney(U0+(U1-U0)*0.57,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 7.2m/total 10.0m from stories+photo proportion; Overture height None noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
