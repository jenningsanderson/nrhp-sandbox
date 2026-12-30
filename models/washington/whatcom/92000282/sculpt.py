#!/usr/bin/env python3
"""B. P. O. E. Building (92000282) — manual bespoke sculpt, Whatcom County, Washington.
Evidence (S7+photos): BPOE Elks 2st+half basement buff Roman brick Neoclassical 55ft front/125 deep stone cornice/parapet/pilasters arched 2nd windows.
Footprint: Overture 2026-12-16.0 GERS 47b1ead8-c8f4-4f62-9368-691d6dfc82e6, 39.5 x 16.4 m in local u/v frame
(u at -44.0 deg from east), area 642.0 m2, rectangularity 0.99; sculpt
origin = footprint ring vertex-mean anchor (-122.4766894, 48.751041), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "92000282"; NAME = 'B. P. O. E. Building'; GERS = "47b1ead8-c8f4-4f62-9368-691d6dfc82e6"
ANGLE = -44.0; EAVE = 8.0; TOTAL = 8.8
WALL = [0.78, 0.66, 0.52, 1]; ROOF = [0.4, 0.38, 0.36, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "brick"
ANCHOR = (-122.4766894, 48.751041)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'47b1ead8-c8f4-4f62-9368-691d6dfc82e6','version':1,
  'outline':[[-122.4768051,48.7512166],[-122.4769603,48.751112],[-122.4765742,48.7508646],[-122.476418,48.7509707],[-122.4768051,48.7512166]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -19.76, 19.73; V0, V1 = -8.16, 8.24   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE-0.12,EAVE+0.30,mat='roof')  # flat roof/parapet
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.1,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.3,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.7,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.9,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.1,0.95,4.85,6.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.3,0.95,4.85,6.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,4.85,6.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.7,0.95,4.85,6.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.9,0.95,4.85,6.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.062,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.188,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.312,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.438,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.562,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.688,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.812,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.938,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.062,0.95,4.85,6.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.188,0.95,4.85,6.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.312,0.95,4.85,6.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.438,0.95,4.85,6.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.562,0.95,4.85,6.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.688,0.95,4.85,6.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.812,0.95,4.85,6.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.938,0.95,4.85,6.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.062,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.188,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.312,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.438,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.562,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.688,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.812,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.938,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.062,0.95,4.85,6.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.188,0.95,4.85,6.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.312,0.95,4.85,6.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.438,0.95,4.85,6.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.562,0.95,4.85,6.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.688,0.95,4.85,6.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.812,0.95,4.85,6.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.938,0.95,4.85,6.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,4.85,6.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,4.85,6.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,4.85,6.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,4.85,6.45,'arch')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,4.0,4.18,mat='trim',off=0.04)  # story belt
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 8.0m/total 8.8m from stories+photo proportion; Overture height None noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
