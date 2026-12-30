#!/usr/bin/env python3
"""Olympia Public Library (82004299) — manual bespoke sculpt, Thurston County, Washington.
Evidence (S7+photos): Olympia Public Library square corner entry buff brick terra cotta/red brick formal stair lamp standards rear addition.
Footprint: Overture 2026-12-16.0 GERS e02d2c14-f70c-4b18-b89f-0a42d66ea024, 32.8 x 21.6 m in local u/v frame
(u at -84.1 deg from east), area 621.6 m2, rectangularity 0.88; sculpt
origin = footprint ring vertex-mean anchor (-122.8985163, 47.0427646), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "82004299"; NAME = 'Olympia Public Library'; GERS = "e02d2c14-f70c-4b18-b89f-0a42d66ea024"
ANGLE = -84.1; EAVE = 7.6; TOTAL = 8.4
WALL = [0.78, 0.66, 0.52, 1]; ROOF = [0.42, 0.4, 0.38, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "brick"
ANCHOR = (-122.8985163, 47.0427646)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'e02d2c14-f70c-4b18-b89f-0a42d66ea024','version':2,
  'outline':[[-122.8984747,47.0429648],[-122.898694,47.0429496],[-122.8986637,47.0427471],[-122.8986124,47.0427507],[-122.8986094,47.0427302],[-122.898621,47.0427207],[-122.8986156,47.0427176],[-122.8986217,47.0427126],[-122.8986022,47.0427014],[-122.8985807,47.042689],[-122.8985738,47.0426945],[-122.8985677,47.042691],[-122.8985554,47.0427008],[-122.898522,47.042703],[-122.8985166,47.042665],[-122.8983677,47.0426747],[-122.8983681,47.0426773],[-122.8983739,47.0426769],[-122.8983931,47.042812],[-122.8983869,47.0428124],[-122.8983892,47.042828],[-122.8983952,47.0428276],[-122.8984138,47.0429536],[-122.8984725,47.0429495],[-122.8984747,47.0429648]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -21.72, 11.04; V0, V1 = -11.32, 10.31   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE-0.12,EAVE+0.30,mat='roof')  # flat roof/parapet
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.1,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.3,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.7,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.9,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.1,0.95,4.65,6.25,'rect')
    s.win(((U0,V0),(U1,V0)),0.3,0.95,4.65,6.25,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,4.65,6.25,'rect')
    s.win(((U0,V0),(U1,V0)),0.7,0.95,4.65,6.25,'rect')
    s.win(((U0,V0),(U1,V0)),0.9,0.95,4.65,6.25,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.125,0.95,4.65,6.25,'rect')
    s.win(((U0,V1),(U0,V0)),0.375,0.95,4.65,6.25,'rect')
    s.win(((U0,V1),(U0,V0)),0.625,0.95,4.65,6.25,'rect')
    s.win(((U0,V1),(U0,V0)),0.875,0.95,4.65,6.25,'rect')
    s.win(((U1,V0),(U1,V1)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.125,0.95,4.65,6.25,'rect')
    s.win(((U1,V0),(U1,V1)),0.375,0.95,4.65,6.25,'rect')
    s.win(((U1,V0),(U1,V1)),0.625,0.95,4.65,6.25,'rect')
    s.win(((U1,V0),(U1,V1)),0.875,0.95,4.65,6.25,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,4.65,6.25,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,4.65,6.25,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,4.65,6.25,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,4.65,6.25,'rect')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,3.8,3.98,mat='trim',off=0.04)  # story belt
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 7.6m/total 8.4m from stories+photo proportion; Overture height 7.494729518890381 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
