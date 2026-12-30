#!/usr/bin/env python3
"""US Post Office--Sunnyside Main (91000656) — manual bespoke sculpt, Yakima County, Washington.
Evidence (S7+photos): Sunnyside PO 2st red brick flat 7 bays 5 central recessed piers.
Footprint: Overture 2026-12-16.0 GERS 88ed6b9b-ebf0-4cc0-9c6c-41d8e02f63fc, 26.9 x 19.6 m in local u/v frame
(u at -0.5 deg from east), area 427.5 m2, rectangularity 0.81; sculpt
origin = footprint ring vertex-mean anchor (-120.0111433, 46.3235313), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "91000656"; NAME = 'US Post Office--Sunnyside Main'; GERS = "88ed6b9b-ebf0-4cc0-9c6c-41d8e02f63fc"
ANGLE = -0.5; EAVE = 7.8; TOTAL = 8.6
WALL = [0.55, 0.34, 0.27, 1]; ROOF = [0.32, 0.3, 0.29, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "brick"
ANCHOR = (-120.0111433, 46.3235313)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'88ed6b9b-ebf0-4cc0-9c6c-41d8e02f63fc','version':2,
  'outline':[[-120.0109692,46.3236388],[-120.0113185,46.3236409],[-120.0113199,46.3235288],[-120.0111987,46.3235281],[-120.0111991,46.3234955],[-120.0110847,46.3234949],[-120.0110851,46.3234622],[-120.0109713,46.3234615],[-120.0109692,46.3236388]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -13.57, 13.29; V0, V1 = -7.61, 11.99   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE-0.12,EAVE+0.30,mat='roof')  # flat roof/parapet
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U1,V1),(U0,V1)),0.071,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.214,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.357,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.643,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.786,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.929,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.071,0.95,4.75,6.35,'rect')
    s.win(((U1,V1),(U0,V1)),0.214,0.95,4.75,6.35,'rect')
    s.win(((U1,V1),(U0,V1)),0.357,0.95,4.75,6.35,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,4.75,6.35,'rect')
    s.win(((U1,V1),(U0,V1)),0.643,0.95,4.75,6.35,'rect')
    s.win(((U1,V1),(U0,V1)),0.786,0.95,4.75,6.35,'rect')
    s.win(((U1,V1),(U0,V1)),0.929,0.95,4.75,6.35,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U1,V1),(U0,V1)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U1,V0),(U1,V1)),0.1,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.3,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.7,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.9,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.1,0.95,4.75,6.35,'rect')
    s.win(((U1,V0),(U1,V1)),0.3,0.95,4.75,6.35,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,4.75,6.35,'rect')
    s.win(((U1,V0),(U1,V1)),0.7,0.95,4.75,6.35,'rect')
    s.win(((U1,V0),(U1,V1)),0.9,0.95,4.75,6.35,'rect')
    s.win(((U0,V1),(U0,V0)),0.1,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.3,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.7,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.9,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.1,0.95,4.75,6.35,'rect')
    s.win(((U0,V1),(U0,V0)),0.3,0.95,4.75,6.35,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,4.75,6.35,'rect')
    s.win(((U0,V1),(U0,V0)),0.7,0.95,4.75,6.35,'rect')
    s.win(((U0,V1),(U0,V0)),0.9,0.95,4.75,6.35,'rect')
    s.win(((U0,V0),(U1,V0)),0.083,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.25,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.417,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.583,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.75,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.917,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.083,0.95,4.75,6.35,'rect')
    s.win(((U0,V0),(U1,V0)),0.25,0.95,4.75,6.35,'rect')
    s.win(((U0,V0),(U1,V0)),0.417,0.95,4.75,6.35,'rect')
    s.win(((U0,V0),(U1,V0)),0.583,0.95,4.75,6.35,'rect')
    s.win(((U0,V0),(U1,V0)),0.75,0.95,4.75,6.35,'rect')
    s.win(((U0,V0),(U1,V0)),0.917,0.95,4.75,6.35,'rect')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,3.9,4.08,mat='trim',off=0.04)  # story belt
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 7.8m/total 8.6m from stories+photo proportion; Overture height 6.317831516265869 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
