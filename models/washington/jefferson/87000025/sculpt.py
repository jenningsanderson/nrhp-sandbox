#!/usr/bin/env python3
"""Uncas School (87000025) — manual bespoke sculpt, Jefferson County, Washington.
Evidence (S7+photos): Uncas School 1st+basement hip wood shingle exposed rafters large 6-pane windows elevated entry brick basement.
Footprint: Overture 2026-12-16.0 GERS ef526aab-a03d-476f-b086-7886c35abbd3, 27.9 x 18.2 m in local u/v frame
(u at 89.4 deg from east), area 467.5 m2, rectangularity 0.92; sculpt
origin = footprint ring vertex-mean anchor (-122.883527, 47.9835147), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "87000025"; NAME = 'Uncas School'; GERS = "ef526aab-a03d-476f-b086-7886c35abbd3"
ANGLE = 89.4; EAVE = 4.4; TOTAL = 7.0
WALL = [0.88, 0.86, 0.8, 1]; ROOF = [0.38, 0.36, 0.34, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-122.883527, 47.9835147)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'ef526aab-a03d-476f-b086-7886c35abbd3','version':3,
  'outline':[[-122.8835754,47.9833883],[-122.8833576,47.9833915],[-122.883354,47.9836396],[-122.8835778,47.9836396],[-122.883579,47.9835502],[-122.8835995,47.9835502],[-122.8835947,47.9834793],[-122.8835778,47.9834785],[-122.8835754,47.9833883]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -14.0, 13.94; V0, V1 = -12.75, 5.44   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,inset=2.6,over=0.35)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.083,1.5,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.25,1.5,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.75,1.5,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.917,1.5,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.125,1.5,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.375,1.5,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.625,1.5,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.875,1.5,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.125,1.5,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.375,1.5,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.625,1.5,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.875,1.5,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.1,1.5,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.3,1.5,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,1.5,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.7,1.5,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.9,1.5,0.85,2.45,'rect')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.chimney(U0+(U1-U0)*0.72,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 4.4m/total 7.0m from stories+photo proportion; Overture height 4.829920291900635 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
