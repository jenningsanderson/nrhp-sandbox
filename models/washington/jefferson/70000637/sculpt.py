#!/usr/bin/env python3
"""Leader Building (70000637) — manual bespoke sculpt, Jefferson County, Washington.
Evidence (S7+photos): Leader/Fowler 2st all-stone sandstone stucco sides name/date plate front.
Footprint: Overture 2026-12-16.0 GERS edba5aea-30c8-4f32-98a2-a4c61c40b668, 22.6 x 8.0 m in local u/v frame
(u at 31.4 deg from east), area 179.4 m2, rectangularity 1.0; sculpt
origin = footprint ring vertex-mean anchor (-122.7555609, 48.1153342), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "70000637"; NAME = 'Leader Building'; GERS = "edba5aea-30c8-4f32-98a2-a4c61c40b668"
ANGLE = 31.4; EAVE = 7.4; TOTAL = 8.0
WALL = [0.72, 0.68, 0.6, 1]; ROOF = [0.36, 0.34, 0.32, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "ashlar"
ANCHOR = (-122.7555609, 48.1153342)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'edba5aea-30c8-4f32-98a2-a4c61c40b668','version':1,
  'outline':[[-122.7557184,48.1153117],[-122.7556618,48.1152504],[-122.7554035,48.1153567],[-122.75546,48.1154179],[-122.7557184,48.1153117]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -11.28, 11.28; V0, V1 = -3.99, 3.98   # footprint bounds in u/v (m)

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
    s.win(((U0,V0),(U1,V0)),0.083,0.95,4.55,6.15,'rect')
    s.win(((U0,V0),(U1,V0)),0.25,0.95,4.55,6.15,'rect')
    s.win(((U0,V0),(U1,V0)),0.417,0.95,4.55,6.15,'rect')
    s.win(((U0,V0),(U1,V0)),0.583,0.95,4.55,6.15,'rect')
    s.win(((U0,V0),(U1,V0)),0.75,0.95,4.55,6.15,'rect')
    s.win(((U0,V0),(U1,V0)),0.917,0.95,4.55,6.15,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.25,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.75,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.25,0.95,4.55,6.15,'rect')
    s.win(((U0,V1),(U0,V0)),0.75,0.95,4.55,6.15,'rect')
    s.win(((U1,V0),(U1,V1)),0.25,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.75,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.25,0.95,4.55,6.15,'rect')
    s.win(((U1,V0),(U1,V1)),0.75,0.95,4.55,6.15,'rect')
    s.win(((U1,V1),(U0,V1)),0.1,0.95,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.3,0.95,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.7,0.95,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.9,0.95,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.1,0.95,4.55,6.15,'rect')
    s.win(((U1,V1),(U0,V1)),0.3,0.95,4.55,6.15,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,4.55,6.15,'rect')
    s.win(((U1,V1),(U0,V1)),0.7,0.95,4.55,6.15,'rect')
    s.win(((U1,V1),(U0,V1)),0.9,0.95,4.55,6.15,'rect')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.box((U0+U1)/2-2.8,(U0+U1)/2+2.8,V0-0.28,V0-0.05,EAVE-1.15,EAVE-0.45,mat='accent')  # sign band
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 7.4m/total 8.0m from stories+photo proportion; Overture height None noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
