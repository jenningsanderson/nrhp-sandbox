#!/usr/bin/env python3
"""Pickett House (71000881) — manual bespoke sculpt, Whatcom County, Washington.
Evidence (S7+photos): Pickett 2st frame 1856 + lean-to chimney.
Footprint: Overture 2026-12-16.0 GERS 1d6138c6-91c1-4afc-a10e-c0443bec5da7, 10.7 x 7.3 m in local u/v frame
(u at 41.3 deg from east), area 77.7 m2, rectangularity 0.99; sculpt
origin = footprint ring vertex-mean anchor (-122.4856298, 48.7561293), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "71000881"; NAME = 'Pickett House'; GERS = "1d6138c6-91c1-4afc-a10e-c0443bec5da7"
ANGLE = 41.3; EAVE = 5.8; TOTAL = 8.2
WALL = [0.88, 0.86, 0.8, 1]; ROOF = [0.38, 0.36, 0.34, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-122.4856298, 48.7561293)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'1d6138c6-91c1-4afc-a10e-c0443bec5da7','version':2,
  'outline':[[-122.4855422,48.7561363],[-122.4856086,48.7561857],[-122.4857173,48.7561223],[-122.485651,48.7560729],[-122.4855422,48.7561363]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -5.34, 5.34; V0, V1 = -3.66, 3.66   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,axis='u',over=0.35)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.167,0.95,3.75,5.35,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,3.75,5.35,'rect')
    s.win(((U0,V0),(U1,V0)),0.833,0.95,3.75,5.35,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.25,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.75,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.25,0.95,3.75,5.35,'rect')
    s.win(((U0,V1),(U0,V0)),0.75,0.95,3.75,5.35,'rect')
    s.win(((U1,V0),(U1,V1)),0.25,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.75,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.25,0.95,3.75,5.35,'rect')
    s.win(((U1,V0),(U1,V1)),0.75,0.95,3.75,5.35,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,3.75,5.35,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,3.75,5.35,'rect')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,2.9,3.08,mat='trim',off=0.04)  # story belt
    s.chimney(U0+(U1-U0)*0.72,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 5.8m/total 8.2m from stories+photo proportion; Overture height None noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
