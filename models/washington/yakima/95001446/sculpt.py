#!/usr/bin/env python3
"""Grandview Road--Yellowstone Trail (95001446) — manual bespoke sculpt, Yakima County, Washington.
Evidence (S7+photos): Grandview Road/Yellowstone Trail historic concrete road segment, NOT a building; low road slab only.
Footprint: Overture 2026-12-16.0 GERS 39f517a6-cba9-4e51-a4d9-3d5ca7322480, 11.8 x 10.1 m in local u/v frame
(u at -1.4 deg from east), area 118.2 m2, rectangularity 1.0; sculpt
origin = footprint ring vertex-mean anchor (-119.9427145, 46.2518152), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "95001446"; NAME = 'Grandview Road--Yellowstone Trail'; GERS = "39f517a6-cba9-4e51-a4d9-3d5ca7322480"
ANGLE = -1.4; EAVE = 0.35; TOTAL = 0.5
WALL = [0.62, 0.62, 0.6, 1]; ROOF = [0.55, 0.55, 0.53, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "ashlar"
ANCHOR = (-119.9427145, 46.2518152)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'39f517a6-cba9-4e51-a4d9-3d5ca7322480','version':3,
  'outline':[[-119.9426397,46.2517685],[-119.9426365,46.2518594],[-119.9427893,46.2518619],[-119.9427925,46.2517711],[-119.9426397,46.2517685]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -5.88, 5.88; V0, V1 = -5.02, 5.03   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE-0.12,EAVE+0.30,mat='roof')  # flat roof/parapet
    # --- identity: openings / porch / tower from nomination + photo ---
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 0.35m/total 0.5m from stories+photo proportion; Overture height 3.4166531562805176 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
