#!/usr/bin/env python3
"""Saint's Rest, Tukey's Pioneer Cabin and Homestead House (83003332) — manual bespoke sculpt, Jefferson County, Washington.
Evidence (S7+photos): Saint's Rest complex main Italianate house 2st bays truncated hip widow's walk brackets; cabin/homestead other resources.
Footprint: Overture 2026-12-16.0 GERS 39492584-7d1f-4e8d-8bdb-c94969610ae3, 17.1 x 25.3 m in local u/v frame
(u at 62.6 deg from east), area 373.4 m2, rectangularity 0.86; sculpt
origin = footprint ring vertex-mean anchor (-122.8436068, 48.0527559), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "83003332"; NAME = "Saint's Rest, Tukey's Pioneer Cabin and Homestead House"; GERS = "39492584-7d1f-4e8d-8bdb-c94969610ae3"
ANGLE = 62.6; EAVE = 6.6; TOTAL = 9.4
WALL = [0.84, 0.78, 0.66, 1]; ROOF = [0.42, 0.36, 0.3, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-122.8436068, 48.0527559)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'39492584-7d1f-4e8d-8bdb-c94969610ae3','version':4,
  'outline':[[-122.843668,48.0527077],[-122.8436898,48.0526794],[-122.8435139,48.0526188],[-122.8434134,48.0527492],[-122.8435333,48.0527905],[-122.843542,48.0527791],[-122.8436087,48.0528021],[-122.8435946,48.0528205],[-122.8437101,48.0528603],[-122.8437942,48.0527512],[-122.843668,48.0527077]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -10.35, 6.76; V0, V1 = -13.11, 12.14   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,inset=2.6,over=0.35)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.125,0.95,4.15,5.75,'rect')
    s.win(((U0,V0),(U1,V0)),0.375,0.95,4.15,5.75,'rect')
    s.win(((U0,V0),(U1,V0)),0.625,0.95,4.15,5.75,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,4.15,5.75,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.125,0.95,4.15,5.75,'rect')
    s.win(((U0,V1),(U0,V0)),0.375,0.95,4.15,5.75,'rect')
    s.win(((U0,V1),(U0,V0)),0.625,0.95,4.15,5.75,'rect')
    s.win(((U0,V1),(U0,V0)),0.875,0.95,4.15,5.75,'rect')
    s.win(((U1,V0),(U1,V1)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.125,0.95,4.15,5.75,'rect')
    s.win(((U1,V0),(U1,V1)),0.375,0.95,4.15,5.75,'rect')
    s.win(((U1,V0),(U1,V1)),0.625,0.95,4.15,5.75,'rect')
    s.win(((U1,V0),(U1,V1)),0.875,0.95,4.15,5.75,'rect')
    s.win(((U1,V1),(U0,V1)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.167,0.95,4.15,5.75,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,4.15,5.75,'rect')
    s.win(((U1,V1),(U0,V1)),0.833,0.95,4.15,5.75,'rect')
    s.box((U0+U1)/2+1.6,(U0+U1)/2+4.0,V0-0.85,V0,0.45,EAVE-0.5,mat='wall')  # projecting bay
    s.box((U0+U1)/2+1.5,(U0+U1)/2+4.1,V0-0.95,V0,EAVE-0.5,EAVE-0.28,mat='roof')
    _pr=(U0+0.4,U1-0.4,V0-1.9,V0); s.box(_pr[0],_pr[1],_pr[2],_pr[3],0,0.42,mat='trim')  # porch deck
    s.box(_pr[0]-0.15,_pr[1]+0.15,_pr[2]-0.15,_pr[3]+0.15,2.85,3.0700000000000003,mat='roof')  # porch roof
    for _cu in [U0+0.7,(U0+U1)/2,U1-0.7]: s.column(_cu,V0-1.65,0.42,2.85,r=0.13)
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,3.3,3.48,mat='trim',off=0.04)  # story belt
    s.chimney(U0+(U1-U0)*0.72,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 6.6m/total 9.4m from stories+photo proportion; Overture height 6.835803508758545 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
