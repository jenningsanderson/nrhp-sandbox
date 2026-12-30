#!/usr/bin/env python3
"""Mount Baker Theatre (78002786) — manual bespoke sculpt, Whatcom County, Washington.
Evidence (S7+photos): Mount Baker Theatre Spanish Revival red tile octagonal tower tiled dome arcaded base marquee loggia shopfronts.
Footprint: Overture 2026-12-16.0 GERS 3fee4063-1e17-4164-8c5e-42960b21aa13, 76.9 x 40.5 m in local u/v frame
(u at 89.9 deg from east), area 3111.4 m2, rectangularity 1.0; sculpt
origin = footprint ring vertex-mean anchor (-122.4776537, 48.7523748), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "78002786"; NAME = 'Mount Baker Theatre'; GERS = "3fee4063-1e17-4164-8c5e-42960b21aa13"
ANGLE = 89.9; EAVE = 8.0; TOTAL = 8.8
WALL = [0.84, 0.78, 0.66, 1]; ROOF = [0.62, 0.34, 0.24, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "stucco"
ANCHOR = (-122.4776537, 48.7523748)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'3fee4063-1e17-4164-8c5e-42960b21aa13','version':2,
  'outline':[[-122.4774341,48.7519774],[-122.4774328,48.7525719],[-122.4774325,48.7526732],[-122.4779838,48.7526737],[-122.4779852,48.7519779],[-122.4774341,48.7519774]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -43.91, 33.01; V0, V1 = -16.19, 24.27   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE-0.12,EAVE+0.30,mat='roof')  # flat roof/parapet
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.071,1.8,0.35,3.4,'arch')
    s.win(((U0,V0),(U1,V0)),0.214,1.8,0.35,3.4,'arch')
    s.win(((U0,V0),(U1,V0)),0.357,1.8,0.35,3.4,'arch')
    s.win(((U0,V0),(U1,V0)),0.5,1.8,0.35,3.4,'arch')
    s.win(((U0,V0),(U1,V0)),0.643,1.8,0.35,3.4,'arch')
    s.win(((U0,V0),(U1,V0)),0.786,1.8,0.35,3.4,'arch')
    s.win(((U0,V0),(U1,V0)),0.929,1.8,0.35,3.4,'arch')
    s.win(((U0,V0),(U1,V0)),0.071,0.95,4.85,6.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.214,0.95,4.85,6.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.357,0.95,4.85,6.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,4.85,6.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.643,0.95,4.85,6.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.786,0.95,4.85,6.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.929,0.95,4.85,6.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.056,0.95,0.35,3.4,'arch')
    s.win(((U0,V1),(U0,V0)),0.167,0.95,0.35,3.4,'arch')
    s.win(((U0,V1),(U0,V0)),0.278,0.95,0.35,3.4,'arch')
    s.win(((U0,V1),(U0,V0)),0.389,0.95,0.35,3.4,'arch')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,0.35,3.4,'arch')
    s.win(((U0,V1),(U0,V0)),0.611,0.95,0.35,3.4,'arch')
    s.win(((U0,V1),(U0,V0)),0.722,0.95,0.35,3.4,'arch')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,0.35,3.4,'arch')
    s.win(((U0,V1),(U0,V0)),0.944,0.95,0.35,3.4,'arch')
    s.win(((U0,V1),(U0,V0)),0.056,0.95,4.85,6.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.167,0.95,4.85,6.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.278,0.95,4.85,6.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.389,0.95,4.85,6.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,4.85,6.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.611,0.95,4.85,6.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.722,0.95,4.85,6.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,4.85,6.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.944,0.95,4.85,6.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.056,0.95,0.35,3.4,'arch')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,0.35,3.4,'arch')
    s.win(((U1,V0),(U1,V1)),0.278,0.95,0.35,3.4,'arch')
    s.win(((U1,V0),(U1,V1)),0.389,0.95,0.35,3.4,'arch')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,0.35,3.4,'arch')
    s.win(((U1,V0),(U1,V1)),0.611,0.95,0.35,3.4,'arch')
    s.win(((U1,V0),(U1,V1)),0.722,0.95,0.35,3.4,'arch')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,0.35,3.4,'arch')
    s.win(((U1,V0),(U1,V1)),0.944,0.95,0.35,3.4,'arch')
    s.win(((U1,V0),(U1,V1)),0.056,0.95,4.85,6.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,4.85,6.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.278,0.95,4.85,6.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.389,0.95,4.85,6.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,4.85,6.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.611,0.95,4.85,6.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.722,0.95,4.85,6.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,4.85,6.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.944,0.95,4.85,6.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.083,0.95,0.35,3.4,'arch')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,0.35,3.4,'arch')
    s.win(((U1,V1),(U0,V1)),0.417,0.95,0.35,3.4,'arch')
    s.win(((U1,V1),(U0,V1)),0.583,0.95,0.35,3.4,'arch')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,0.35,3.4,'arch')
    s.win(((U1,V1),(U0,V1)),0.917,0.95,0.35,3.4,'arch')
    s.win(((U1,V1),(U0,V1)),0.083,0.95,4.85,6.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,4.85,6.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.417,0.95,4.85,6.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.583,0.95,4.85,6.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,4.85,6.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.917,0.95,4.85,6.45,'arch')
    s.box((U0+U1)/2-3.4,(U0+U1)/2+3.4,V0-2.3,V0,3.15,3.95,mat='accent')  # marquee
    s.box((U0+U1)/2-0.35,(U0+U1)/2+0.35,V0-0.55,V0-0.1,3.95,8.6,mat='accent')  # vertical sign
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.cyl(U0+2.2,V0+2.2,1.7,0,24.0,mat='wall',seg=8)  # tall octagonal tower (photo)
    s.cone(U0+2.2,V0+2.2,2.0,24.0,26.5,mat='roof',seg=8)  # tiled dome
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 8.0m/total 8.8m from stories+photo proportion; Overture height 13.41853141784668 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
