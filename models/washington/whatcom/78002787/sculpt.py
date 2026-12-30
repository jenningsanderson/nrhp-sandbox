#!/usr/bin/env python3
"""Roth, Lottie, Block (78002787) — manual bespoke sculpt, Whatcom County, Washington.
Evidence (S7+photos): Roth Block 3st Chuckanut sandstone brick rear shopfronts round-arch Romanesque entry courtyard.
Footprint: Overture 2026-12-16.0 GERS 5d2f16f4-0f0d-4d8b-947c-b3dac2237aa6, 31.1 x 17.7 m in local u/v frame
(u at -44.4 deg from east), area 547.2 m2, rectangularity 1.0; sculpt
origin = footprint ring vertex-mean anchor (-122.4884238, 48.755984), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "78002787"; NAME = 'Roth, Lottie, Block'; GERS = "5d2f16f4-0f0d-4d8b-947c-b3dac2237aa6"
ANGLE = -44.4; EAVE = 11.4; TOTAL = 12.2
WALL = [0.76, 0.7, 0.6, 1]; ROOF = [0.4, 0.38, 0.36, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "ashlar"
ANCHOR = (-122.4884238, 48.755984)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'5d2f16f4-0f0d-4d8b-947c-b3dac2237aa6','version':4,
  'outline':[[-122.4881881,48.7559427],[-122.48849,48.7561387],[-122.4886594,48.7560252],[-122.4883576,48.7558293],[-122.4881881,48.7559427]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -15.55, 15.56; V0, V1 = -8.83, 8.83   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE-0.12,EAVE+0.30,mat='roof')  # flat roof/parapet
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.083,1.8,0.35,3.4,'arch')
    s.win(((U0,V0),(U1,V0)),0.25,1.8,0.35,3.4,'arch')
    s.win(((U0,V0),(U1,V0)),0.417,1.8,0.35,3.4,'arch')
    s.win(((U0,V0),(U1,V0)),0.583,1.8,0.35,3.4,'arch')
    s.win(((U0,V0),(U1,V0)),0.75,1.8,0.35,3.4,'arch')
    s.win(((U0,V0),(U1,V0)),0.917,1.8,0.35,3.4,'arch')
    s.win(((U0,V0),(U1,V0)),0.083,0.95,4.65,6.25,'arch')
    s.win(((U0,V0),(U1,V0)),0.25,0.95,4.65,6.25,'arch')
    s.win(((U0,V0),(U1,V0)),0.417,0.95,4.65,6.25,'arch')
    s.win(((U0,V0),(U1,V0)),0.583,0.95,4.65,6.25,'arch')
    s.win(((U0,V0),(U1,V0)),0.75,0.95,4.65,6.25,'arch')
    s.win(((U0,V0),(U1,V0)),0.917,0.95,4.65,6.25,'arch')
    s.win(((U0,V0),(U1,V0)),0.083,0.95,8.45,10.05,'arch')
    s.win(((U0,V0),(U1,V0)),0.25,0.95,8.45,10.05,'arch')
    s.win(((U0,V0),(U1,V0)),0.417,0.95,8.45,10.05,'arch')
    s.win(((U0,V0),(U1,V0)),0.583,0.95,8.45,10.05,'arch')
    s.win(((U0,V0),(U1,V0)),0.75,0.95,8.45,10.05,'arch')
    s.win(((U0,V0),(U1,V0)),0.917,0.95,8.45,10.05,'arch')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.125,0.95,0.35,3.4,'arch')
    s.win(((U0,V1),(U0,V0)),0.375,0.95,0.35,3.4,'arch')
    s.win(((U0,V1),(U0,V0)),0.625,0.95,0.35,3.4,'arch')
    s.win(((U0,V1),(U0,V0)),0.875,0.95,0.35,3.4,'arch')
    s.win(((U0,V1),(U0,V0)),0.125,0.95,4.65,6.25,'arch')
    s.win(((U0,V1),(U0,V0)),0.375,0.95,4.65,6.25,'arch')
    s.win(((U0,V1),(U0,V0)),0.625,0.95,4.65,6.25,'arch')
    s.win(((U0,V1),(U0,V0)),0.875,0.95,4.65,6.25,'arch')
    s.win(((U0,V1),(U0,V0)),0.125,0.95,8.45,10.05,'arch')
    s.win(((U0,V1),(U0,V0)),0.375,0.95,8.45,10.05,'arch')
    s.win(((U0,V1),(U0,V0)),0.625,0.95,8.45,10.05,'arch')
    s.win(((U0,V1),(U0,V0)),0.875,0.95,8.45,10.05,'arch')
    s.win(((U1,V0),(U1,V1)),0.125,0.95,0.35,3.4,'arch')
    s.win(((U1,V0),(U1,V1)),0.375,0.95,0.35,3.4,'arch')
    s.win(((U1,V0),(U1,V1)),0.625,0.95,0.35,3.4,'arch')
    s.win(((U1,V0),(U1,V1)),0.875,0.95,0.35,3.4,'arch')
    s.win(((U1,V0),(U1,V1)),0.125,0.95,4.65,6.25,'arch')
    s.win(((U1,V0),(U1,V1)),0.375,0.95,4.65,6.25,'arch')
    s.win(((U1,V0),(U1,V1)),0.625,0.95,4.65,6.25,'arch')
    s.win(((U1,V0),(U1,V1)),0.875,0.95,4.65,6.25,'arch')
    s.win(((U1,V0),(U1,V1)),0.125,0.95,8.45,10.05,'arch')
    s.win(((U1,V0),(U1,V1)),0.375,0.95,8.45,10.05,'arch')
    s.win(((U1,V0),(U1,V1)),0.625,0.95,8.45,10.05,'arch')
    s.win(((U1,V0),(U1,V1)),0.875,0.95,8.45,10.05,'arch')
    s.win(((U1,V1),(U0,V1)),0.1,0.95,0.35,3.4,'arch')
    s.win(((U1,V1),(U0,V1)),0.3,0.95,0.35,3.4,'arch')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,0.35,3.4,'arch')
    s.win(((U1,V1),(U0,V1)),0.7,0.95,0.35,3.4,'arch')
    s.win(((U1,V1),(U0,V1)),0.9,0.95,0.35,3.4,'arch')
    s.win(((U1,V1),(U0,V1)),0.1,0.95,4.65,6.25,'arch')
    s.win(((U1,V1),(U0,V1)),0.3,0.95,4.65,6.25,'arch')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,4.65,6.25,'arch')
    s.win(((U1,V1),(U0,V1)),0.7,0.95,4.65,6.25,'arch')
    s.win(((U1,V1),(U0,V1)),0.9,0.95,4.65,6.25,'arch')
    s.win(((U1,V1),(U0,V1)),0.1,0.95,8.45,10.05,'arch')
    s.win(((U1,V1),(U0,V1)),0.3,0.95,8.45,10.05,'arch')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,8.45,10.05,'arch')
    s.win(((U1,V1),(U0,V1)),0.7,0.95,8.45,10.05,'arch')
    s.win(((U1,V1),(U0,V1)),0.9,0.95,8.45,10.05,'arch')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 11.4m/total 12.2m from stories+photo proportion; Overture height 12.684086799621582 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
