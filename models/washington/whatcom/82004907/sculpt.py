#!/usr/bin/env python3
"""Fairhaven Library (82004907) — manual bespoke sculpt, Whatcom County, Washington.
Evidence (S7+photos): Fairhaven Library stucco gable + Jacobethan stepped central gable polygonal bay round-arch porch portal divided stair.
Footprint: Overture 2026-12-16.0 GERS cb9301e4-189a-4f0a-90ad-e0031f7bdb19, 20.2 x 19.3 m in local u/v frame
(u at -89.9 deg from east), area 360.1 m2, rectangularity 0.92; sculpt
origin = footprint ring vertex-mean anchor (-122.5018353, 48.7214195), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "82004907"; NAME = 'Fairhaven Library'; GERS = "cb9301e4-189a-4f0a-90ad-e0031f7bdb19"
ANGLE = -89.9; EAVE = 7.6; TOTAL = 10.6
WALL = [0.82, 0.78, 0.7, 1]; ROOF = [0.42, 0.36, 0.3, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "stucco"
ANCHOR = (-122.5018353, 48.7214195)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'cb9301e4-189a-4f0a-90ad-e0031f7bdb19','version':2,
  'outline':[[-122.5019917,48.7215196],[-122.501991,48.7213365],[-122.5017857,48.7213368],[-122.5017859,48.7214021],[-122.5017286,48.7214021],[-122.501729,48.72152],[-122.5019917,48.7215196]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -11.09, 9.15; V0, V1 = -11.46, 7.84   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,axis='u',over=0.35)
    s.roof_gable(U0+(U1-U0)*0.28,U0+(U1-U0)*0.72,V0,V1,EAVE,TOTAL-0.25,axis='v',over=0.35)  # cross gable
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V1),(U0,V0)),0.167,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.167,0.95,4.65,6.25,'arch')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,4.65,6.25,'arch')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,4.65,6.25,'arch')
    s.win(((U0,V1),(U0,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V1),(U0,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U1,V1),(U0,V1)),0.125,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,4.65,6.25,'arch')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,4.65,6.25,'arch')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,4.65,6.25,'arch')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,4.65,6.25,'arch')
    s.win(((U0,V0),(U1,V0)),0.125,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.375,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.625,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.125,0.95,4.65,6.25,'arch')
    s.win(((U0,V0),(U1,V0)),0.375,0.95,4.65,6.25,'arch')
    s.win(((U0,V0),(U1,V0)),0.625,0.95,4.65,6.25,'arch')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,4.65,6.25,'arch')
    s.win(((U1,V0),(U1,V1)),0.25,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.75,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.25,0.95,4.65,6.25,'arch')
    s.win(((U1,V0),(U1,V1)),0.75,0.95,4.65,6.25,'arch')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,3.8,3.98,mat='trim',off=0.04)  # story belt
    s.chimney(U0+(U1-U0)*0.72,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 7.6m/total 10.6m from stories+photo proportion; Overture height 10.039323806762695 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
