#!/usr/bin/env python3
"""Daylight Building (04001370) — manual bespoke sculpt, Whatcom County, Washington.
Evidence (S7+photos): Daylight 2st sandstone/dark red brick flat parapet cornice 110x120ft storefront+upper openings.
Footprint: Overture 2026-12-16.0 GERS 8273f17c-e796-401d-a04e-4f71cd34d1bf, 34.5 x 34.3 m in local u/v frame
(u at 45.8 deg from east), area 1169.7 m2, rectangularity 0.99; sculpt
origin = footprint ring vertex-mean anchor (-122.4786141, 48.7477698), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "04001370"; NAME = 'Daylight Building'; GERS = "8273f17c-e796-401d-a04e-4f71cd34d1bf"
ANGLE = 45.8; EAVE = 8.2; TOTAL = 9.0
WALL = [0.74, 0.66, 0.54, 1]; ROOF = [0.4, 0.38, 0.36, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "ashlar"
ANCHOR = (-122.4786141, 48.7477698)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'8273f17c-e796-401d-a04e-4f71cd34d1bf','version':2,
  'outline':[[-122.4786173,48.7479895],[-122.4789448,48.747766],[-122.4786094,48.7475527],[-122.4782848,48.7477709],[-122.4786173,48.7479895]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -17.23, 17.24; V0, V1 = -17.24, 17.11   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE-0.12,EAVE+0.30,mat='roof')  # flat roof/parapet
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.083,1.8,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.25,1.8,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.417,1.8,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.583,1.8,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.75,1.8,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.917,1.8,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.083,0.95,4.95,6.55,'rect')
    s.win(((U0,V0),(U1,V0)),0.25,0.95,4.95,6.55,'rect')
    s.win(((U0,V0),(U1,V0)),0.417,0.95,4.95,6.55,'rect')
    s.win(((U0,V0),(U1,V0)),0.583,0.95,4.95,6.55,'rect')
    s.win(((U0,V0),(U1,V0)),0.75,0.95,4.95,6.55,'rect')
    s.win(((U0,V0),(U1,V0)),0.917,0.95,4.95,6.55,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.083,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.25,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.417,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.583,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.75,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.917,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.083,0.95,4.95,6.55,'rect')
    s.win(((U0,V1),(U0,V0)),0.25,0.95,4.95,6.55,'rect')
    s.win(((U0,V1),(U0,V0)),0.417,0.95,4.95,6.55,'rect')
    s.win(((U0,V1),(U0,V0)),0.583,0.95,4.95,6.55,'rect')
    s.win(((U0,V1),(U0,V0)),0.75,0.95,4.95,6.55,'rect')
    s.win(((U0,V1),(U0,V0)),0.917,0.95,4.95,6.55,'rect')
    s.win(((U1,V0),(U1,V1)),0.083,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.25,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.417,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.583,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.75,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.917,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.083,0.95,4.95,6.55,'rect')
    s.win(((U1,V0),(U1,V1)),0.25,0.95,4.95,6.55,'rect')
    s.win(((U1,V0),(U1,V1)),0.417,0.95,4.95,6.55,'rect')
    s.win(((U1,V0),(U1,V1)),0.583,0.95,4.95,6.55,'rect')
    s.win(((U1,V0),(U1,V1)),0.75,0.95,4.95,6.55,'rect')
    s.win(((U1,V0),(U1,V1)),0.917,0.95,4.95,6.55,'rect')
    s.win(((U1,V1),(U0,V1)),0.1,0.95,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.3,0.95,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.7,0.95,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.9,0.95,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.1,0.95,4.95,6.55,'rect')
    s.win(((U1,V1),(U0,V1)),0.3,0.95,4.95,6.55,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,4.95,6.55,'rect')
    s.win(((U1,V1),(U0,V1)),0.7,0.95,4.95,6.55,'rect')
    s.win(((U1,V1),(U0,V1)),0.9,0.95,4.95,6.55,'rect')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 8.2m/total 9.0m from stories+photo proportion; Overture height 9.465203285217285 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
