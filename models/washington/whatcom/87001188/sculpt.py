#!/usr/bin/env python3
"""Winchester Mountain Lookout (87001188) — manual bespoke sculpt, Whatcom County, Washington.
Evidence (S7+photos): Winchester Mountain lookout cabin catwalk sash/shutters.
Footprint: Overture 2026-12-16.0 GERS a7400d60-9744-461e-b568-dd19993cc5f9, 5.6 x 5.4 m in local u/v frame
(u at 28.1 deg from east), area 29.8 m2, rectangularity 0.99; sculpt
origin = footprint ring vertex-mean anchor (-121.6430571, 48.9565348), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "87001188"; NAME = 'Winchester Mountain Lookout'; GERS = "a7400d60-9744-461e-b568-dd19993cc5f9"
ANGLE = 28.1; EAVE = 2.9; TOTAL = 4.6
WALL = [0.8, 0.76, 0.68, 1]; ROOF = [0.4, 0.36, 0.32, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-121.6430571, 48.9565348)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'a7400d60-9744-461e-b568-dd19993cc5f9','version':1,
  'outline':[[-121.6430411,48.956568],[-121.6431081,48.9565443],[-121.6430731,48.9565016],[-121.6430061,48.9565253],[-121.6430411,48.956568]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -2.79, 2.79; V0, V1 = -2.68, 2.68   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.pyramid((U0+0*(U1-U0)+U0+1*(U1-U0))/2,(V0+0*(V1-V0)+V0+1*(V1-V0))/2,(U0+1*(U1-U0)-U0+0*(U1-U0))/2+0.35,(V0+1*(V1-V0)-V0+0*(V1-V0))/2+0.35,EAVE,TOTAL,mat='roof')
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.167,1.1,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.833,1.1,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.167,1.1,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,1.1,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,1.1,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,1.1,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,1.1,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,1.1,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,1.1,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,1.1,0.85,2.45,'rect')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.box(U0-0.8,U1+0.8,V0-0.8,V1+0.8,0.0,0.25,mat='trim')  # catwalk deck
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 2.9m/total 4.6m from stories+photo proportion; Overture height None noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
