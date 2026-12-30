#!/usr/bin/env python3
"""Richards, T.G., and Company Store (03000861) — manual bespoke sculpt, Whatcom County, Washington.
Evidence (S7+photos): Richards Store brick/stucco classical gable+pediment cast-iron shutters grade raised to 2nd floor.
Footprint: Overture 2026-12-16.0 GERS cee7ef38-92c4-4f23-a5de-967780d9ce28, 15.1 x 8.6 m in local u/v frame
(u at -42.7 deg from east), area 128.4 m2, rectangularity 1.0; sculpt
origin = footprint ring vertex-mean anchor (-122.4863142, 48.7548386), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "03000861"; NAME = 'Richards, T.G., and Company Store'; GERS = "cee7ef38-92c4-4f23-a5de-967780d9ce28"
ANGLE = -42.7; EAVE = 6.8; TOTAL = 9.4
WALL = [0.66, 0.52, 0.42, 1]; ROOF = [0.4, 0.36, 0.32, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "brick"
ANCHOR = (-122.4863142, 48.7548386)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'cee7ef38-92c4-4f23-a5de-967780d9ce28','version':2,
  'outline':[[-122.4861883,48.7548088],[-122.4863385,48.7549008],[-122.4863579,48.754887],[-122.4864182,48.7548442],[-122.4862679,48.7547522],[-122.4861883,48.7548088]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -6.03, 9.02; V0, V1 = -4.72, 3.84   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,axis='u',over=0.35)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.167,1.8,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.8,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.833,1.8,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.167,0.95,4.25,5.85,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,4.25,5.85,'rect')
    s.win(((U0,V0),(U1,V0)),0.833,0.95,4.25,5.85,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.25,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.75,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.25,0.95,4.25,5.85,'rect')
    s.win(((U0,V1),(U0,V0)),0.75,0.95,4.25,5.85,'rect')
    s.win(((U1,V0),(U1,V1)),0.25,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.75,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.25,0.95,4.25,5.85,'rect')
    s.win(((U1,V0),(U1,V1)),0.75,0.95,4.25,5.85,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,4.25,5.85,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,4.25,5.85,'rect')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 6.8m/total 9.4m from stories+photo proportion; Overture height 6.79233455657959 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
