#!/usr/bin/env python3
"""Mabton High School (85002917) — manual bespoke sculpt, Yakima County, Washington.
Evidence (S7+photos): Mabton HS 2.5st tan brick hip dormers all slopes N pavilion curvilinear parapet round-arch entry Palladian top.
Footprint: Overture 2026-12-16.0 GERS fe7617a0-6bd8-49ea-9869-7dc5a43fb7bc, 28.4 x 21.9 m in local u/v frame
(u at -0.3 deg from east), area 621.5 m2, rectangularity 1.0; sculpt
origin = footprint ring vertex-mean anchor (-119.9914008, 46.2121396), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "85002917"; NAME = 'Mabton High School'; GERS = "fe7617a0-6bd8-49ea-9869-7dc5a43fb7bc"
ANGLE = -0.3; EAVE = 8.2; TOTAL = 11.2
WALL = [0.76, 0.62, 0.47, 1]; ROOF = [0.4, 0.36, 0.32, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "brick"
ANCHOR = (-119.9914008, 46.2121396)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'fe7617a0-6bd8-49ea-9869-7dc5a43fb7bc','version':2,
  'outline':[[-119.9912158,46.2122379],[-119.9915842,46.2122393],[-119.9915858,46.2120412],[-119.9912174,46.2120398],[-119.9912158,46.2122379]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -14.19, 14.19; V0, V1 = -10.95, 10.95   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,inset=2.6,over=0.35)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U1,V1),(U0,V1)),0.071,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.214,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.357,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.643,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.786,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.929,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.071,0.95,4.13,5.73,'arch')
    s.win(((U1,V1),(U0,V1)),0.214,0.95,4.13,5.73,'arch')
    s.win(((U1,V1),(U0,V1)),0.357,0.95,4.13,5.73,'arch')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,4.13,5.73,'arch')
    s.win(((U1,V1),(U0,V1)),0.643,0.95,4.13,5.73,'arch')
    s.win(((U1,V1),(U0,V1)),0.786,0.95,4.13,5.73,'arch')
    s.win(((U1,V1),(U0,V1)),0.929,0.95,4.13,5.73,'arch')
    s.win(((U1,V1),(U0,V1)),0.071,0.95,7.41,7.85,'arch')
    s.win(((U1,V1),(U0,V1)),0.214,0.95,7.41,7.85,'arch')
    s.win(((U1,V1),(U0,V1)),0.357,0.95,7.41,7.85,'arch')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,7.41,7.85,'arch')
    s.win(((U1,V1),(U0,V1)),0.643,0.95,7.41,7.85,'arch')
    s.win(((U1,V1),(U0,V1)),0.786,0.95,7.41,7.85,'arch')
    s.win(((U1,V1),(U0,V1)),0.929,0.95,7.41,7.85,'arch')
    s.win(((U1,V1),(U0,V1)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U1,V1),(U0,V1)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U1,V0),(U1,V1)),0.1,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.3,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.7,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.9,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.1,0.95,4.13,5.73,'arch')
    s.win(((U1,V0),(U1,V1)),0.3,0.95,4.13,5.73,'arch')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,4.13,5.73,'arch')
    s.win(((U1,V0),(U1,V1)),0.7,0.95,4.13,5.73,'arch')
    s.win(((U1,V0),(U1,V1)),0.9,0.95,4.13,5.73,'arch')
    s.win(((U1,V0),(U1,V1)),0.1,0.95,7.41,7.85,'arch')
    s.win(((U1,V0),(U1,V1)),0.3,0.95,7.41,7.85,'arch')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,7.41,7.85,'arch')
    s.win(((U1,V0),(U1,V1)),0.7,0.95,7.41,7.85,'arch')
    s.win(((U1,V0),(U1,V1)),0.9,0.95,7.41,7.85,'arch')
    s.win(((U0,V1),(U0,V0)),0.1,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.3,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.7,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.9,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.1,0.95,4.13,5.73,'arch')
    s.win(((U0,V1),(U0,V0)),0.3,0.95,4.13,5.73,'arch')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,4.13,5.73,'arch')
    s.win(((U0,V1),(U0,V0)),0.7,0.95,4.13,5.73,'arch')
    s.win(((U0,V1),(U0,V0)),0.9,0.95,4.13,5.73,'arch')
    s.win(((U0,V1),(U0,V0)),0.1,0.95,7.41,7.85,'arch')
    s.win(((U0,V1),(U0,V0)),0.3,0.95,7.41,7.85,'arch')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,7.41,7.85,'arch')
    s.win(((U0,V1),(U0,V0)),0.7,0.95,7.41,7.85,'arch')
    s.win(((U0,V1),(U0,V0)),0.9,0.95,7.41,7.85,'arch')
    s.win(((U0,V0),(U1,V0)),0.083,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.25,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.417,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.583,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.75,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.917,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.083,0.95,4.13,5.73,'arch')
    s.win(((U0,V0),(U1,V0)),0.25,0.95,4.13,5.73,'arch')
    s.win(((U0,V0),(U1,V0)),0.417,0.95,4.13,5.73,'arch')
    s.win(((U0,V0),(U1,V0)),0.583,0.95,4.13,5.73,'arch')
    s.win(((U0,V0),(U1,V0)),0.75,0.95,4.13,5.73,'arch')
    s.win(((U0,V0),(U1,V0)),0.917,0.95,4.13,5.73,'arch')
    s.win(((U0,V0),(U1,V0)),0.083,0.95,7.41,7.85,'arch')
    s.win(((U0,V0),(U1,V0)),0.25,0.95,7.41,7.85,'arch')
    s.win(((U0,V0),(U1,V0)),0.417,0.95,7.41,7.85,'arch')
    s.win(((U0,V0),(U1,V0)),0.583,0.95,7.41,7.85,'arch')
    s.win(((U0,V0),(U1,V0)),0.75,0.95,7.41,7.85,'arch')
    s.win(((U0,V0),(U1,V0)),0.917,0.95,7.41,7.85,'arch')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,3.28,3.46,mat='trim',off=0.04)  # story belt
    s.dormer(U0+(U1-U0)*0.17,V1-0.55,'N',EAVE+0.25,w=1.15,h=1.45,depth=1.45)
    s.dormer(U0+(U1-U0)*0.5,V1-0.55,'N',EAVE+0.25,w=1.15,h=1.45,depth=1.45)
    s.dormer(U0+(U1-U0)*0.83,V1-0.55,'N',EAVE+0.25,w=1.15,h=1.45,depth=1.45)
    s.chimney(U0+(U1-U0)*0.72,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 8.2m/total 11.2m from stories+photo proportion; Overture height 3.1974565982818604 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
