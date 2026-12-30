#!/usr/bin/env python3
"""Nisqually School (90001248) — manual bespoke sculpt, Thurston County, Washington.
Evidence (S7+photos): Nisqually School 1st hip composition 2 brick chimneys drop siding east vestibule pedimental gable square open belfry pyramidal flagpole sign.
Footprint: Overture 2026-12-16.0 GERS bdad14d5-a129-48f7-851f-d9308a83bedc, 17.5 x 22.0 m in local u/v frame
(u at -3.9 deg from east), area 307.2 m2, rectangularity 0.8; sculpt
origin = footprint ring vertex-mean anchor (-122.7110715, 47.0615969), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "90001248"; NAME = 'Nisqually School'; GERS = "bdad14d5-a129-48f7-851f-d9308a83bedc"
ANGLE = -3.9; EAVE = 4.0; TOTAL = 6.8
WALL = [0.88, 0.86, 0.8, 1]; ROOF = [0.38, 0.36, 0.34, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-122.7110715, 47.0615969)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'bdad14d5-a129-48f7-851f-d9308a83bedc','version':2,
  'outline':[[-122.7109615,47.0616918],[-122.7111224,47.0616994],[-122.7111289,47.0616347],[-122.7111436,47.0616354],[-122.7111462,47.0616095],[-122.7111869,47.0616114],[-122.7111932,47.0615495],[-122.7111378,47.0615469],[-122.7111424,47.0615013],[-122.7109815,47.0614937],[-122.710974,47.0615677],[-122.7109602,47.061567],[-122.7109545,47.061624],[-122.7109683,47.0616246],[-122.7109615,47.0616918]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -8.84, 8.65; V0, V1 = -10.91, 11.04   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,inset=2.6,over=0.35)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U1,V0),(U1,V1)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,1.7,0.12,2.45,'door')
    s.steps(((U1,V0),(U1,V1)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V0),(U1,V0)),0.083,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.25,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.417,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.583,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.75,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.917,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.083,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.417,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.583,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.917,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.25,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.75,0.95,0.85,2.45,'rect')
    s.box(U1,U1+2.2,(V0+V1)/2-2.6,(V0+V1)/2+2.6,0,0.45,mat='trim')  # portico deck
    for _cv in ((V0+V1)/2-2.3,(V0+V1)/2-0.8,(V0+V1)/2+0.8,(V0+V1)/2+2.3): s.column(U1+1.95,_cv,0.45,4.0,r=0.17)
    s.roof_gable(U1,U1+2.2,(V0+V1)/2-2.8,(V0+V1)/2+2.8,4.0,5.5,axis='u',over=0.25)  # pediment
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.chimney(U0+(U1-U0)*0.3,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    s.chimney(U0+(U1-U0)*0.57,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    s.box((U0+U1)/2-0.75,(U0+U1)/2+0.75,(V0+V1)/2-0.75,(V0+V1)/2+0.75,TOTAL-0.15,TOTAL+0.95,mat='trim')  # cupola
    s.pyramid((U0+U1)/2,(V0+V1)/2,0.95,0.95,TOTAL+0.95,TOTAL+1.85,mat='roof')
    s.box(U1+0.05,U1+0.28,(V0+V1)/2-2.8,(V0+V1)/2+2.8,EAVE-1.15,EAVE-0.45,mat='accent')  # sign band
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 4.0m/total 6.8m from stories+photo proportion; Overture height 4.5808844566345215 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
