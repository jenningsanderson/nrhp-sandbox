#!/usr/bin/env python3
"""Orchard Terrace Apartments (15000456) — manual bespoke sculpt, Whatcom County, Washington.
Evidence (S7 only; photos not digitized): Orchard Terrace 2st apartments lapped/shingle red brick lower checkerboard gable awnings/trellises; six buildings, matched one.
Footprint: Overture 2026-12-16.0 GERS e58ae414-3a3a-40c0-b030-07ba4291da0b, 44.6 x 19.2 m in local u/v frame
(u at 56.2 deg from east), area 498.3 m2, rectangularity 0.58; sculpt
origin = footprint ring vertex-mean anchor (-122.4823619, 48.743667), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "15000456"; NAME = 'Orchard Terrace Apartments'; GERS = "e58ae414-3a3a-40c0-b030-07ba4291da0b"
ANGLE = 56.2; EAVE = 6.6; TOTAL = 9.2
WALL = [0.84, 0.78, 0.66, 1]; ROOF = [0.42, 0.36, 0.3, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-122.4823619, 48.743667)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'e58ae414-3a3a-40c0-b030-07ba4291da0b','version':2,
  'outline':[[-122.4821493,48.7437832],[-122.4823369,48.7438653],[-122.4824118,48.7437909],[-122.4823001,48.743742],[-122.4824185,48.7436244],[-122.4824807,48.7436516],[-122.4826246,48.7435086],[-122.4825137,48.7434601],[-122.4823744,48.7435984],[-122.4823167,48.7435732],[-122.4821929,48.7436962],[-122.4822235,48.7437095],[-122.4821493,48.7437832]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -25.27, 19.36; V0, V1 = -8.52, 10.66   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,axis='u',over=0.35)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.062,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.188,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.312,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.688,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.812,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.938,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.062,0.95,4.15,5.75,'rect')
    s.win(((U0,V0),(U1,V0)),0.188,0.95,4.15,5.75,'rect')
    s.win(((U0,V0),(U1,V0)),0.312,0.95,4.15,5.75,'rect')
    s.win(((U0,V0),(U1,V0)),0.438,0.95,4.15,5.75,'rect')
    s.win(((U0,V0),(U1,V0)),0.562,0.95,4.15,5.75,'rect')
    s.win(((U0,V0),(U1,V0)),0.688,0.95,4.15,5.75,'rect')
    s.win(((U0,V0),(U1,V0)),0.812,0.95,4.15,5.75,'rect')
    s.win(((U0,V0),(U1,V0)),0.938,0.95,4.15,5.75,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.167,0.95,4.15,5.75,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,4.15,5.75,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,4.15,5.75,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,4.15,5.75,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,4.15,5.75,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,4.15,5.75,'rect')
    s.win(((U1,V1),(U0,V1)),0.071,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.214,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.357,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.643,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.786,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.929,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.071,0.95,4.15,5.75,'rect')
    s.win(((U1,V1),(U0,V1)),0.214,0.95,4.15,5.75,'rect')
    s.win(((U1,V1),(U0,V1)),0.357,0.95,4.15,5.75,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,4.15,5.75,'rect')
    s.win(((U1,V1),(U0,V1)),0.643,0.95,4.15,5.75,'rect')
    s.win(((U1,V1),(U0,V1)),0.786,0.95,4.15,5.75,'rect')
    s.win(((U1,V1),(U0,V1)),0.929,0.95,4.15,5.75,'rect')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,3.3,3.48,mat='trim',off=0.04)  # story belt
    s.chimney(U0+(U1-U0)*0.72,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 6.6m/total 9.2m from stories+photo proportion; Overture height 7.017018795013428 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
