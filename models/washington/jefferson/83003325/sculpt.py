#!/usr/bin/env python3
"""Galster House (83003325) — manual bespoke sculpt, Jefferson County, Washington.
Evidence (S7+photos): Galster saltbox stepped false parapet gable end rustic siding paired windows double doors transom storefront.
Footprint: Overture 2026-12-16.0 GERS 85ee5e89-469e-485a-8016-9563fc840e21, 16.8 x 15.8 m in local u/v frame
(u at -57.8 deg from east), area 167.9 m2, rectangularity 0.63; sculpt
origin = footprint ring vertex-mean anchor (-122.7528297, 48.0335575), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "83003325"; NAME = 'Galster House'; GERS = "85ee5e89-469e-485a-8016-9563fc840e21"
ANGLE = -57.8; EAVE = 6.2; TOTAL = 9.0
WALL = [0.84, 0.78, 0.66, 1]; ROOF = [0.42, 0.36, 0.3, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-122.7528297, 48.0335575)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'85ee5e89-469e-485a-8016-9563fc840e21','version':5,
  'outline':[[-122.7526634,48.033568],[-122.7527433,48.0336534],[-122.7528476,48.0336098],[-122.7528739,48.0336378],[-122.7528984,48.0336276],[-122.7528772,48.0336049],[-122.7528886,48.0336002],[-122.7528558,48.0335652],[-122.7528882,48.0335516],[-122.7528601,48.0335216],[-122.7528398,48.03353],[-122.7528374,48.0335275],[-122.7528652,48.0335158],[-122.7528461,48.0334954],[-122.752801,48.0335143],[-122.7527842,48.0334963],[-122.7527752,48.0335],[-122.7527895,48.0335152],[-122.7526634,48.033568]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -9.28, 7.54; V0, V1 = -4.69, 11.09   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,axis='v',over=0.35)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.167,1.8,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.8,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.833,1.8,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.167,0.95,3.95,5.55,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,3.95,5.55,'rect')
    s.win(((U0,V0),(U1,V0)),0.833,0.95,3.95,5.55,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.167,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.167,0.95,3.95,5.55,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,3.95,5.55,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,3.95,5.55,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,3.95,5.55,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,3.95,5.55,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,3.95,5.55,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,3.95,5.55,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,3.95,5.55,'rect')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.chimney(U0+(U1-U0)*0.72,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 6.2m/total 9.0m from stories+photo proportion; Overture height None noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
