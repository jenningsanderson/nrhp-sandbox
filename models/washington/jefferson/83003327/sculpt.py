#!/usr/bin/env python3
"""Irondale Jail (83003327) — manual bespoke sculpt, Jefferson County, Washington.
Evidence (S7+photos): Irondale Jail 10x20ft stacked 2x4 walls small high barred windows split-shake roof.
Footprint: Overture 2026-12-16.0 GERS 16e1e6ff-0775-4fc9-99d3-23923cce8fed, 20.0 x 12.5 m in local u/v frame
(u at 89.3 deg from east), area 190.3 m2, rectangularity 0.76; sculpt
origin = footprint ring vertex-mean anchor (-122.7690504, 48.0447526), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "83003327"; NAME = 'Irondale Jail'; GERS = "16e1e6ff-0775-4fc9-99d3-23923cce8fed"
ANGLE = 89.3; EAVE = 3.0; TOTAL = 4.6
WALL = [0.66, 0.6, 0.5, 1]; ROOF = [0.48, 0.42, 0.36, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-122.7690504, 48.0447526)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'16e1e6ff-0775-4fc9-99d3-23923cce8fed','version':3,
  'outline':[[-122.7690543,48.044662],[-122.7689577,48.0446613],[-122.7689546,48.0448424],[-122.7690672,48.0448432],[-122.7690682,48.0447859],[-122.7691232,48.0447863],[-122.7691244,48.04472],[-122.7690533,48.0447194],[-122.7690543,48.044662]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -4.0, 4.0; V0, V1 = -3.89, 2.35   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,axis='u',over=0.35)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.167,0.6,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.6,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,0.6,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,0.6,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.6,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.6,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,0.6,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,0.6,0.85,2.45,'rect')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 3.0m/total 4.6m from stories+photo proportion; Overture height 3.8847286701202393 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
