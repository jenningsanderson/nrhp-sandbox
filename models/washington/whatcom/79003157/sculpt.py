#!/usr/bin/env python3
"""U.S. Post Office and Courthouse (79003157) — manual bespoke sculpt, Whatcom County, Washington.
Evidence (S7+photos): US PO/Courthouse Bellingham 3st Chuckanut sandstone truncated hip red mission tile 7 arched bays light court.
Footprint: Overture 2026-12-16.0 GERS ef97b7c8-a471-4e24-bc1c-91ef10eba0e0, 38.2 x 33.3 m in local u/v frame
(u at 45.3 deg from east), area 1264.9 m2, rectangularity 0.99; sculpt
origin = footprint ring vertex-mean anchor (-122.4776415, 48.7511652), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "79003157"; NAME = 'U.S. Post Office and Courthouse'; GERS = "ef97b7c8-a471-4e24-bc1c-91ef10eba0e0"
ANGLE = 45.3; EAVE = 11.6; TOTAL = 14.6
WALL = [0.76, 0.7, 0.6, 1]; ROOF = [0.62, 0.34, 0.24, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "ashlar"
ANCHOR = (-122.4776415, 48.7511652)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'ef97b7c8-a471-4e24-bc1c-91ef10eba0e0','version':2,
  'outline':[[-122.477622,48.7513925],[-122.4779859,48.7511483],[-122.477661,48.7509379],[-122.4772971,48.7511821],[-122.477622,48.7513925]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -19.11, 19.11; V0, V1 = -16.65, 16.65   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,inset=2.6,over=0.35)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.071,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.214,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.357,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.643,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.786,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.929,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.071,0.95,4.72,6.32,'arch')
    s.win(((U0,V0),(U1,V0)),0.214,0.95,4.72,6.32,'arch')
    s.win(((U0,V0),(U1,V0)),0.357,0.95,4.72,6.32,'arch')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,4.72,6.32,'arch')
    s.win(((U0,V0),(U1,V0)),0.643,0.95,4.72,6.32,'arch')
    s.win(((U0,V0),(U1,V0)),0.786,0.95,4.72,6.32,'arch')
    s.win(((U0,V0),(U1,V0)),0.929,0.95,4.72,6.32,'arch')
    s.win(((U0,V0),(U1,V0)),0.071,0.95,8.58,10.18,'arch')
    s.win(((U0,V0),(U1,V0)),0.214,0.95,8.58,10.18,'arch')
    s.win(((U0,V0),(U1,V0)),0.357,0.95,8.58,10.18,'arch')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,8.58,10.18,'arch')
    s.win(((U0,V0),(U1,V0)),0.643,0.95,8.58,10.18,'arch')
    s.win(((U0,V0),(U1,V0)),0.786,0.95,8.58,10.18,'arch')
    s.win(((U0,V0),(U1,V0)),0.929,0.95,8.58,10.18,'arch')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.083,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.25,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.417,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.583,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.75,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.917,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.083,0.95,4.72,6.32,'arch')
    s.win(((U0,V1),(U0,V0)),0.25,0.95,4.72,6.32,'arch')
    s.win(((U0,V1),(U0,V0)),0.417,0.95,4.72,6.32,'arch')
    s.win(((U0,V1),(U0,V0)),0.583,0.95,4.72,6.32,'arch')
    s.win(((U0,V1),(U0,V0)),0.75,0.95,4.72,6.32,'arch')
    s.win(((U0,V1),(U0,V0)),0.917,0.95,4.72,6.32,'arch')
    s.win(((U0,V1),(U0,V0)),0.083,0.95,8.58,10.18,'arch')
    s.win(((U0,V1),(U0,V0)),0.25,0.95,8.58,10.18,'arch')
    s.win(((U0,V1),(U0,V0)),0.417,0.95,8.58,10.18,'arch')
    s.win(((U0,V1),(U0,V0)),0.583,0.95,8.58,10.18,'arch')
    s.win(((U0,V1),(U0,V0)),0.75,0.95,8.58,10.18,'arch')
    s.win(((U0,V1),(U0,V0)),0.917,0.95,8.58,10.18,'arch')
    s.win(((U1,V0),(U1,V1)),0.083,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.25,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.417,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.583,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.75,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.917,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.083,0.95,4.72,6.32,'arch')
    s.win(((U1,V0),(U1,V1)),0.25,0.95,4.72,6.32,'arch')
    s.win(((U1,V0),(U1,V1)),0.417,0.95,4.72,6.32,'arch')
    s.win(((U1,V0),(U1,V1)),0.583,0.95,4.72,6.32,'arch')
    s.win(((U1,V0),(U1,V1)),0.75,0.95,4.72,6.32,'arch')
    s.win(((U1,V0),(U1,V1)),0.917,0.95,4.72,6.32,'arch')
    s.win(((U1,V0),(U1,V1)),0.083,0.95,8.58,10.18,'arch')
    s.win(((U1,V0),(U1,V1)),0.25,0.95,8.58,10.18,'arch')
    s.win(((U1,V0),(U1,V1)),0.417,0.95,8.58,10.18,'arch')
    s.win(((U1,V0),(U1,V1)),0.583,0.95,8.58,10.18,'arch')
    s.win(((U1,V0),(U1,V1)),0.75,0.95,8.58,10.18,'arch')
    s.win(((U1,V0),(U1,V1)),0.917,0.95,8.58,10.18,'arch')
    s.win(((U1,V1),(U0,V1)),0.083,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.417,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.583,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.917,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.083,0.95,4.72,6.32,'arch')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,4.72,6.32,'arch')
    s.win(((U1,V1),(U0,V1)),0.417,0.95,4.72,6.32,'arch')
    s.win(((U1,V1),(U0,V1)),0.583,0.95,4.72,6.32,'arch')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,4.72,6.32,'arch')
    s.win(((U1,V1),(U0,V1)),0.917,0.95,4.72,6.32,'arch')
    s.win(((U1,V1),(U0,V1)),0.083,0.95,8.58,10.18,'arch')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,8.58,10.18,'arch')
    s.win(((U1,V1),(U0,V1)),0.417,0.95,8.58,10.18,'arch')
    s.win(((U1,V1),(U0,V1)),0.583,0.95,8.58,10.18,'arch')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,8.58,10.18,'arch')
    s.win(((U1,V1),(U0,V1)),0.917,0.95,8.58,10.18,'arch')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,3.87,4.05,mat='trim',off=0.04)  # story belt
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 11.6m/total 14.6m from stories+photo proportion; Overture height 13.041473388671875 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
