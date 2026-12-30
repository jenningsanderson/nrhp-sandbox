#!/usr/bin/env python3
"""General Administration Building (07000134) — manual bespoke sculpt, Thurston County, Washington.
Evidence (S7+photos): General Administration 4st International 216x120ft off-white concrete window banding concrete awnings sandstone pylon W of entry brass seal flat parapet penthouses.
Footprint: Overture 2026-12-16.0 GERS 88c3dfea-cd07-4ee2-ae92-03f1a5a39e41, 69.4 x 70.1 m in local u/v frame
(u at -0.0 deg from east), area 4677.6 m2, rectangularity 0.96; sculpt
origin = footprint ring vertex-mean anchor (-122.9026544, 47.0383687), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "07000134"; NAME = 'General Administration Building'; GERS = "88c3dfea-cd07-4ee2-ae92-03f1a5a39e41"
ANGLE = -0.0; EAVE = 14.5; TOTAL = 15.2
WALL = [0.86, 0.84, 0.8, 1]; ROOF = [0.46, 0.44, 0.42, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "ashlar"
ANCHOR = (-122.9026544, 47.0383687)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'88c3dfea-cd07-4ee2-ae92-03f1a5a39e41','version':4,
  'outline':[[-122.9022786,47.0382238],[-122.9022607,47.0382238],[-122.9022604,47.0383036],[-122.9022713,47.0383037],[-122.902271,47.0384326],[-122.9022612,47.0384326],[-122.9022611,47.0385003],[-122.902271,47.0385004],[-122.9022707,47.038832],[-122.9031641,47.0388325],[-122.9031644,47.0385013],[-122.9031747,47.0385012],[-122.9031746,47.0384325],[-122.9031645,47.0384325],[-122.9031648,47.0382031],[-122.9029355,47.038203],[-122.9029355,47.0381984],[-122.9028243,47.0381984],[-122.9028243,47.0382019],[-122.902593,47.0382018],[-122.9025931,47.0382261],[-122.9022786,47.038226],[-122.9022786,47.0382238]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -39.48, 29.9; V0, V1 = -18.84, 51.24   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE-0.12,EAVE+0.30,mat='roof')  # flat roof/parapet
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.045,2.2,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.136,2.2,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.227,2.2,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.318,2.2,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.409,2.2,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.591,2.2,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.682,2.2,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.773,2.2,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.864,2.2,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.955,2.2,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.045,2.2,4.47,6.08,'rect')
    s.win(((U0,V0),(U1,V0)),0.136,2.2,4.47,6.08,'rect')
    s.win(((U0,V0),(U1,V0)),0.227,2.2,4.47,6.08,'rect')
    s.win(((U0,V0),(U1,V0)),0.318,2.2,4.47,6.08,'rect')
    s.win(((U0,V0),(U1,V0)),0.409,2.2,4.47,6.08,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,2.2,4.47,6.08,'rect')
    s.win(((U0,V0),(U1,V0)),0.591,2.2,4.47,6.08,'rect')
    s.win(((U0,V0),(U1,V0)),0.682,2.2,4.47,6.08,'rect')
    s.win(((U0,V0),(U1,V0)),0.773,2.2,4.47,6.08,'rect')
    s.win(((U0,V0),(U1,V0)),0.864,2.2,4.47,6.08,'rect')
    s.win(((U0,V0),(U1,V0)),0.955,2.2,4.47,6.08,'rect')
    s.win(((U0,V0),(U1,V0)),0.045,2.2,8.1,9.7,'rect')
    s.win(((U0,V0),(U1,V0)),0.136,2.2,8.1,9.7,'rect')
    s.win(((U0,V0),(U1,V0)),0.227,2.2,8.1,9.7,'rect')
    s.win(((U0,V0),(U1,V0)),0.318,2.2,8.1,9.7,'rect')
    s.win(((U0,V0),(U1,V0)),0.409,2.2,8.1,9.7,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,2.2,8.1,9.7,'rect')
    s.win(((U0,V0),(U1,V0)),0.591,2.2,8.1,9.7,'rect')
    s.win(((U0,V0),(U1,V0)),0.682,2.2,8.1,9.7,'rect')
    s.win(((U0,V0),(U1,V0)),0.773,2.2,8.1,9.7,'rect')
    s.win(((U0,V0),(U1,V0)),0.864,2.2,8.1,9.7,'rect')
    s.win(((U0,V0),(U1,V0)),0.955,2.2,8.1,9.7,'rect')
    s.win(((U0,V0),(U1,V0)),0.045,2.2,11.72,13.32,'rect')
    s.win(((U0,V0),(U1,V0)),0.136,2.2,11.72,13.32,'rect')
    s.win(((U0,V0),(U1,V0)),0.227,2.2,11.72,13.32,'rect')
    s.win(((U0,V0),(U1,V0)),0.318,2.2,11.72,13.32,'rect')
    s.win(((U0,V0),(U1,V0)),0.409,2.2,11.72,13.32,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,2.2,11.72,13.32,'rect')
    s.win(((U0,V0),(U1,V0)),0.591,2.2,11.72,13.32,'rect')
    s.win(((U0,V0),(U1,V0)),0.682,2.2,11.72,13.32,'rect')
    s.win(((U0,V0),(U1,V0)),0.773,2.2,11.72,13.32,'rect')
    s.win(((U0,V0),(U1,V0)),0.864,2.2,11.72,13.32,'rect')
    s.win(((U0,V0),(U1,V0)),0.955,2.2,11.72,13.32,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.071,2.2,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.214,2.2,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.357,2.2,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,2.2,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.643,2.2,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.786,2.2,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.929,2.2,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.071,2.2,4.47,6.08,'rect')
    s.win(((U0,V1),(U0,V0)),0.214,2.2,4.47,6.08,'rect')
    s.win(((U0,V1),(U0,V0)),0.357,2.2,4.47,6.08,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,2.2,4.47,6.08,'rect')
    s.win(((U0,V1),(U0,V0)),0.643,2.2,4.47,6.08,'rect')
    s.win(((U0,V1),(U0,V0)),0.786,2.2,4.47,6.08,'rect')
    s.win(((U0,V1),(U0,V0)),0.929,2.2,4.47,6.08,'rect')
    s.win(((U0,V1),(U0,V0)),0.071,2.2,8.1,9.7,'rect')
    s.win(((U0,V1),(U0,V0)),0.214,2.2,8.1,9.7,'rect')
    s.win(((U0,V1),(U0,V0)),0.357,2.2,8.1,9.7,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,2.2,8.1,9.7,'rect')
    s.win(((U0,V1),(U0,V0)),0.643,2.2,8.1,9.7,'rect')
    s.win(((U0,V1),(U0,V0)),0.786,2.2,8.1,9.7,'rect')
    s.win(((U0,V1),(U0,V0)),0.929,2.2,8.1,9.7,'rect')
    s.win(((U0,V1),(U0,V0)),0.071,2.2,11.72,13.32,'rect')
    s.win(((U0,V1),(U0,V0)),0.214,2.2,11.72,13.32,'rect')
    s.win(((U0,V1),(U0,V0)),0.357,2.2,11.72,13.32,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,2.2,11.72,13.32,'rect')
    s.win(((U0,V1),(U0,V0)),0.643,2.2,11.72,13.32,'rect')
    s.win(((U0,V1),(U0,V0)),0.786,2.2,11.72,13.32,'rect')
    s.win(((U0,V1),(U0,V0)),0.929,2.2,11.72,13.32,'rect')
    s.win(((U1,V0),(U1,V1)),0.071,2.2,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.214,2.2,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.357,2.2,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,2.2,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.643,2.2,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.786,2.2,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.929,2.2,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.071,2.2,4.47,6.08,'rect')
    s.win(((U1,V0),(U1,V1)),0.214,2.2,4.47,6.08,'rect')
    s.win(((U1,V0),(U1,V1)),0.357,2.2,4.47,6.08,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,2.2,4.47,6.08,'rect')
    s.win(((U1,V0),(U1,V1)),0.643,2.2,4.47,6.08,'rect')
    s.win(((U1,V0),(U1,V1)),0.786,2.2,4.47,6.08,'rect')
    s.win(((U1,V0),(U1,V1)),0.929,2.2,4.47,6.08,'rect')
    s.win(((U1,V0),(U1,V1)),0.071,2.2,8.1,9.7,'rect')
    s.win(((U1,V0),(U1,V1)),0.214,2.2,8.1,9.7,'rect')
    s.win(((U1,V0),(U1,V1)),0.357,2.2,8.1,9.7,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,2.2,8.1,9.7,'rect')
    s.win(((U1,V0),(U1,V1)),0.643,2.2,8.1,9.7,'rect')
    s.win(((U1,V0),(U1,V1)),0.786,2.2,8.1,9.7,'rect')
    s.win(((U1,V0),(U1,V1)),0.929,2.2,8.1,9.7,'rect')
    s.win(((U1,V0),(U1,V1)),0.071,2.2,11.72,13.32,'rect')
    s.win(((U1,V0),(U1,V1)),0.214,2.2,11.72,13.32,'rect')
    s.win(((U1,V0),(U1,V1)),0.357,2.2,11.72,13.32,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,2.2,11.72,13.32,'rect')
    s.win(((U1,V0),(U1,V1)),0.643,2.2,11.72,13.32,'rect')
    s.win(((U1,V0),(U1,V1)),0.786,2.2,11.72,13.32,'rect')
    s.win(((U1,V0),(U1,V1)),0.929,2.2,11.72,13.32,'rect')
    s.win(((U1,V1),(U0,V1)),0.05,2.2,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.15,2.2,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,2.2,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.35,2.2,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.45,2.2,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.55,2.2,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.65,2.2,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,2.2,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.85,2.2,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.95,2.2,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.05,2.2,4.47,6.08,'rect')
    s.win(((U1,V1),(U0,V1)),0.15,2.2,4.47,6.08,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,2.2,4.47,6.08,'rect')
    s.win(((U1,V1),(U0,V1)),0.35,2.2,4.47,6.08,'rect')
    s.win(((U1,V1),(U0,V1)),0.45,2.2,4.47,6.08,'rect')
    s.win(((U1,V1),(U0,V1)),0.55,2.2,4.47,6.08,'rect')
    s.win(((U1,V1),(U0,V1)),0.65,2.2,4.47,6.08,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,2.2,4.47,6.08,'rect')
    s.win(((U1,V1),(U0,V1)),0.85,2.2,4.47,6.08,'rect')
    s.win(((U1,V1),(U0,V1)),0.95,2.2,4.47,6.08,'rect')
    s.win(((U1,V1),(U0,V1)),0.05,2.2,8.1,9.7,'rect')
    s.win(((U1,V1),(U0,V1)),0.15,2.2,8.1,9.7,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,2.2,8.1,9.7,'rect')
    s.win(((U1,V1),(U0,V1)),0.35,2.2,8.1,9.7,'rect')
    s.win(((U1,V1),(U0,V1)),0.45,2.2,8.1,9.7,'rect')
    s.win(((U1,V1),(U0,V1)),0.55,2.2,8.1,9.7,'rect')
    s.win(((U1,V1),(U0,V1)),0.65,2.2,8.1,9.7,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,2.2,8.1,9.7,'rect')
    s.win(((U1,V1),(U0,V1)),0.85,2.2,8.1,9.7,'rect')
    s.win(((U1,V1),(U0,V1)),0.95,2.2,8.1,9.7,'rect')
    s.win(((U1,V1),(U0,V1)),0.05,2.2,11.72,13.32,'rect')
    s.win(((U1,V1),(U0,V1)),0.15,2.2,11.72,13.32,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,2.2,11.72,13.32,'rect')
    s.win(((U1,V1),(U0,V1)),0.35,2.2,11.72,13.32,'rect')
    s.win(((U1,V1),(U0,V1)),0.45,2.2,11.72,13.32,'rect')
    s.win(((U1,V1),(U0,V1)),0.55,2.2,11.72,13.32,'rect')
    s.win(((U1,V1),(U0,V1)),0.65,2.2,11.72,13.32,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,2.2,11.72,13.32,'rect')
    s.win(((U1,V1),(U0,V1)),0.85,2.2,11.72,13.32,'rect')
    s.win(((U1,V1),(U0,V1)),0.95,2.2,11.72,13.32,'rect')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,3.62,3.8,mat='trim',off=0.04)  # story belt
    s.box(U0+(U1-U0)*0.30,U0+(U1-U0)*0.42,V0-1.2,V0,0,14.5,mat='trim')  # sandstone pylon
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 14.5m/total 15.2m from stories+photo proportion; Overture height 10.988752365112305 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
