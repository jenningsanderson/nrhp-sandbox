#!/usr/bin/env python3
"""U. S. Post Office and Courthouse (79002568) — manual bespoke sculpt, Yakima County, Washington.
Evidence (S7+photos): US Post Office/Courthouse Yakima 3st limestone Renaissance Revival flat roof rusticated ground 118x72ft + E wings.
Footprint: Overture 2026-12-16.0 GERS 32b67746-2d42-4ae5-b791-77ca3d7908e9, 37.6 x 36.4 m in local u/v frame
(u at 18.3 deg from east), area 1350.8 m2, rectangularity 0.99; sculpt
origin = footprint ring vertex-mean anchor (-120.502146, 46.602033), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "79002568"; NAME = 'U. S. Post Office and Courthouse'; GERS = "32b67746-2d42-4ae5-b791-77ca3d7908e9"
ANGLE = 18.3; EAVE = 12.4; TOTAL = 13.2
WALL = [0.8, 0.74, 0.62, 1]; ROOF = [0.42, 0.4, 0.38, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "ashlar"
ANCHOR = (-120.502146, 46.602033)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'32b67746-2d42-4ae5-b791-77ca3d7908e9','version':2,
  'outline':[[-120.501839,46.6019315],[-120.5019908,46.6022411],[-120.5024536,46.6021355],[-120.5023006,46.601824],[-120.501839,46.6019315]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -18.8, 18.78; V0, V1 = -18.24, 18.13   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE-0.12,EAVE+0.30,mat='roof')  # flat roof/parapet
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.056,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.167,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.278,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.389,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.611,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.722,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.833,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.944,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.056,0.95,4.98,6.58,'arch')
    s.win(((U0,V0),(U1,V0)),0.167,0.95,4.98,6.58,'arch')
    s.win(((U0,V0),(U1,V0)),0.278,0.95,4.98,6.58,'arch')
    s.win(((U0,V0),(U1,V0)),0.389,0.95,4.98,6.58,'arch')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,4.98,6.58,'arch')
    s.win(((U0,V0),(U1,V0)),0.611,0.95,4.98,6.58,'arch')
    s.win(((U0,V0),(U1,V0)),0.722,0.95,4.98,6.58,'arch')
    s.win(((U0,V0),(U1,V0)),0.833,0.95,4.98,6.58,'arch')
    s.win(((U0,V0),(U1,V0)),0.944,0.95,4.98,6.58,'arch')
    s.win(((U0,V0),(U1,V0)),0.056,0.95,9.12,10.72,'arch')
    s.win(((U0,V0),(U1,V0)),0.167,0.95,9.12,10.72,'arch')
    s.win(((U0,V0),(U1,V0)),0.278,0.95,9.12,10.72,'arch')
    s.win(((U0,V0),(U1,V0)),0.389,0.95,9.12,10.72,'arch')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,9.12,10.72,'arch')
    s.win(((U0,V0),(U1,V0)),0.611,0.95,9.12,10.72,'arch')
    s.win(((U0,V0),(U1,V0)),0.722,0.95,9.12,10.72,'arch')
    s.win(((U0,V0),(U1,V0)),0.833,0.95,9.12,10.72,'arch')
    s.win(((U0,V0),(U1,V0)),0.944,0.95,9.12,10.72,'arch')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.071,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.214,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.357,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.643,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.786,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.929,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.071,0.95,4.98,6.58,'arch')
    s.win(((U0,V1),(U0,V0)),0.214,0.95,4.98,6.58,'arch')
    s.win(((U0,V1),(U0,V0)),0.357,0.95,4.98,6.58,'arch')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,4.98,6.58,'arch')
    s.win(((U0,V1),(U0,V0)),0.643,0.95,4.98,6.58,'arch')
    s.win(((U0,V1),(U0,V0)),0.786,0.95,4.98,6.58,'arch')
    s.win(((U0,V1),(U0,V0)),0.929,0.95,4.98,6.58,'arch')
    s.win(((U0,V1),(U0,V0)),0.071,0.95,9.12,10.72,'arch')
    s.win(((U0,V1),(U0,V0)),0.214,0.95,9.12,10.72,'arch')
    s.win(((U0,V1),(U0,V0)),0.357,0.95,9.12,10.72,'arch')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,9.12,10.72,'arch')
    s.win(((U0,V1),(U0,V0)),0.643,0.95,9.12,10.72,'arch')
    s.win(((U0,V1),(U0,V0)),0.786,0.95,9.12,10.72,'arch')
    s.win(((U0,V1),(U0,V0)),0.929,0.95,9.12,10.72,'arch')
    s.win(((U1,V0),(U1,V1)),0.071,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.214,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.357,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.643,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.786,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.929,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.071,0.95,4.98,6.58,'arch')
    s.win(((U1,V0),(U1,V1)),0.214,0.95,4.98,6.58,'arch')
    s.win(((U1,V0),(U1,V1)),0.357,0.95,4.98,6.58,'arch')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,4.98,6.58,'arch')
    s.win(((U1,V0),(U1,V1)),0.643,0.95,4.98,6.58,'arch')
    s.win(((U1,V0),(U1,V1)),0.786,0.95,4.98,6.58,'arch')
    s.win(((U1,V0),(U1,V1)),0.929,0.95,4.98,6.58,'arch')
    s.win(((U1,V0),(U1,V1)),0.071,0.95,9.12,10.72,'arch')
    s.win(((U1,V0),(U1,V1)),0.214,0.95,9.12,10.72,'arch')
    s.win(((U1,V0),(U1,V1)),0.357,0.95,9.12,10.72,'arch')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,9.12,10.72,'arch')
    s.win(((U1,V0),(U1,V1)),0.643,0.95,9.12,10.72,'arch')
    s.win(((U1,V0),(U1,V1)),0.786,0.95,9.12,10.72,'arch')
    s.win(((U1,V0),(U1,V1)),0.929,0.95,9.12,10.72,'arch')
    s.win(((U1,V1),(U0,V1)),0.062,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.188,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.312,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.438,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.562,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.688,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.812,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.938,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.062,0.95,4.98,6.58,'arch')
    s.win(((U1,V1),(U0,V1)),0.188,0.95,4.98,6.58,'arch')
    s.win(((U1,V1),(U0,V1)),0.312,0.95,4.98,6.58,'arch')
    s.win(((U1,V1),(U0,V1)),0.438,0.95,4.98,6.58,'arch')
    s.win(((U1,V1),(U0,V1)),0.562,0.95,4.98,6.58,'arch')
    s.win(((U1,V1),(U0,V1)),0.688,0.95,4.98,6.58,'arch')
    s.win(((U1,V1),(U0,V1)),0.812,0.95,4.98,6.58,'arch')
    s.win(((U1,V1),(U0,V1)),0.938,0.95,4.98,6.58,'arch')
    s.win(((U1,V1),(U0,V1)),0.062,0.95,9.12,10.72,'arch')
    s.win(((U1,V1),(U0,V1)),0.188,0.95,9.12,10.72,'arch')
    s.win(((U1,V1),(U0,V1)),0.312,0.95,9.12,10.72,'arch')
    s.win(((U1,V1),(U0,V1)),0.438,0.95,9.12,10.72,'arch')
    s.win(((U1,V1),(U0,V1)),0.562,0.95,9.12,10.72,'arch')
    s.win(((U1,V1),(U0,V1)),0.688,0.95,9.12,10.72,'arch')
    s.win(((U1,V1),(U0,V1)),0.812,0.95,9.12,10.72,'arch')
    s.win(((U1,V1),(U0,V1)),0.938,0.95,9.12,10.72,'arch')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,4.13,4.31,mat='trim',off=0.04)  # story belt
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 12.4m/total 13.2m from stories+photo proportion; Overture height 11.153111457824707 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
