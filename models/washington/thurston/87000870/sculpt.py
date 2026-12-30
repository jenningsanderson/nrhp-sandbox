#!/usr/bin/env python3
"""Jeffers Studio (87000870) — manual bespoke sculpt, Thurston County, Washington.
Evidence (S7+photos): Jeffers Studio 1913 Wohleb Mission Revival commercial (S7 form OCR; photo-judged).
Footprint: Overture 2026-12-16.0 GERS 0f6c9193-1981-4073-b71c-7f03f2f22f7a, 13.8 x 9.5 m in local u/v frame
(u at 5.6 deg from east), area 128.7 m2, rectangularity 0.99; sculpt
origin = footprint ring vertex-mean anchor (-122.9001195, 47.0440347), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "87000870"; NAME = 'Jeffers Studio'; GERS = "0f6c9193-1981-4073-b71c-7f03f2f22f7a"
ANGLE = 5.6; EAVE = 7.4; TOTAL = 8.1
WALL = [0.84, 0.78, 0.66, 1]; ROOF = [0.62, 0.36, 0.26, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "stucco"
ANCHOR = (-122.9001195, 47.0440347)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'0f6c9193-1981-4073-b71c-7f03f2f22f7a','version':1,
  'outline':[[-122.900202,47.0439868],[-122.9000233,47.0439979],[-122.9000362,47.0440831],[-122.9002163,47.044071],[-122.900202,47.0439868]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -6.92, 6.86; V0, V1 = -4.76, 4.71   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE-0.12,EAVE+0.30,mat='roof')  # flat roof/parapet
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.167,1.8,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.8,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.833,1.8,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.167,0.95,4.55,6.15,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,4.55,6.15,'rect')
    s.win(((U0,V0),(U1,V0)),0.833,0.95,4.55,6.15,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.167,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.167,0.95,4.55,6.15,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,4.55,6.15,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,4.55,6.15,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,4.55,6.15,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,4.55,6.15,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,4.55,6.15,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,4.55,6.15,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,4.55,6.15,'rect')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.box((U0+U1)/2-2.8,(U0+U1)/2+2.8,V0-0.28,V0-0.05,EAVE-1.15,EAVE-0.45,mat='accent')  # sign band
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 7.4m/total 8.1m from stories+photo proportion; Overture height None noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
