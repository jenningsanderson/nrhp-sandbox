#!/usr/bin/env python3
"""Sanitary Meat Market (04001593) — manual bespoke sculpt, Whatcom County, Washington.
Evidence (S7+photos): Sanitary Meat brick/concrete flat parapet storefront 46x110ft 2st residence addition.
Footprint: Overture 2026-12-16.0 GERS 59235e7c-e672-4439-90d2-157b1aa6b3fd, 20.9 x 8.1 m in local u/v frame
(u at -44.4 deg from east), area 168.2 m2, rectangularity 0.99; sculpt
origin = footprint ring vertex-mean anchor (-122.4814064, 48.7458211), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "04001593"; NAME = 'Sanitary Meat Market'; GERS = "59235e7c-e672-4439-90d2-157b1aa6b3fd"
ANGLE = -44.4; EAVE = 7.2; TOTAL = 8.0
WALL = [0.55, 0.34, 0.27, 1]; ROOF = [0.32, 0.3, 0.29, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "brick"
ANCHOR = (-122.4814064, 48.7458211)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'59235e7c-e672-4439-90d2-157b1aa6b3fd','version':2,
  'outline':[[-122.4812662,48.745781],[-122.4814687,48.7459129],[-122.4815464,48.7458613],[-122.4813442,48.7457293],[-122.4812662,48.745781]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -10.45, 10.45; V0, V1 = -4.05, 4.04   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE-0.12,EAVE+0.30,mat='roof')  # flat roof/parapet
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.125,1.8,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.375,1.8,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.625,1.8,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,1.8,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.125,0.95,4.45,6.05,'rect')
    s.win(((U0,V0),(U1,V0)),0.375,0.95,4.45,6.05,'rect')
    s.win(((U0,V0),(U1,V0)),0.625,0.95,4.45,6.05,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,4.45,6.05,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.25,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.75,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.25,0.95,4.45,6.05,'rect')
    s.win(((U0,V1),(U0,V0)),0.75,0.95,4.45,6.05,'rect')
    s.win(((U1,V0),(U1,V1)),0.25,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.75,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.25,0.95,4.45,6.05,'rect')
    s.win(((U1,V0),(U1,V1)),0.75,0.95,4.45,6.05,'rect')
    s.win(((U1,V1),(U0,V1)),0.167,0.95,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.833,0.95,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.167,0.95,4.45,6.05,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,4.45,6.05,'rect')
    s.win(((U1,V1),(U0,V1)),0.833,0.95,4.45,6.05,'rect')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.box((U0+U1)/2-2.8,(U0+U1)/2+2.8,V0-0.28,V0-0.05,EAVE-1.15,EAVE-0.45,mat='accent')  # sign band
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 7.2m/total 8.0m from stories+photo proportion; Overture height None noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
