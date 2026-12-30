#!/usr/bin/env python3
"""Lincoln School (100001596) — manual bespoke sculpt, Jefferson County, Washington.
Evidence (S7 only; photos not digitized): Lincoln School brick belt courses grouped windows entrances E/W ends flat/parapet.
Footprint: Overture 2026-12-16.0 GERS bb7cc943-b8d7-4b23-a751-ba131e680dbe, 46.8 x 29.0 m in local u/v frame
(u at -10.7 deg from east), area 1077.5 m2, rectangularity 0.79; sculpt
origin = footprint ring vertex-mean anchor (-122.7689179, 48.1187865), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "100001596"; NAME = 'Lincoln School'; GERS = "bb7cc943-b8d7-4b23-a751-ba131e680dbe"
ANGLE = -10.7; EAVE = 8.4; TOTAL = 9.2
WALL = [0.55, 0.34, 0.27, 1]; ROOF = [0.32, 0.3, 0.29, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "brick"
ANCHOR = (-122.7689179, 48.1187865)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'bb7cc943-b8d7-4b23-a751-ba131e680dbe','version':1,
  'outline':[[-122.7692222,48.1188363],[-122.7692488,48.1187432],[-122.7691195,48.1187267],[-122.7691162,48.1187381],[-122.7690681,48.1187319],[-122.7690796,48.1186917],[-122.7688221,48.1186589],[-122.76881,48.1187013],[-122.7687588,48.1186947],[-122.7687631,48.1186799],[-122.7686306,48.1186631],[-122.7686033,48.1187585],[-122.7686388,48.118763],[-122.7686004,48.1188974],[-122.7687361,48.1189147],[-122.7687483,48.118872],[-122.7690315,48.1189081],[-122.7690192,48.1189509],[-122.7691515,48.1189677],[-122.7691903,48.1188322],[-122.7692222,48.1188363]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -23.27, 23.55; V0, V1 = -12.54, 16.45   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE-0.12,EAVE+0.30,mat='roof')  # flat roof/parapet
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.045,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.136,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.227,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.318,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.409,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.591,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.682,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.773,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.864,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.955,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.045,0.95,5.05,6.65,'rect')
    s.win(((U0,V0),(U1,V0)),0.136,0.95,5.05,6.65,'rect')
    s.win(((U0,V0),(U1,V0)),0.227,0.95,5.05,6.65,'rect')
    s.win(((U0,V0),(U1,V0)),0.318,0.95,5.05,6.65,'rect')
    s.win(((U0,V0),(U1,V0)),0.409,0.95,5.05,6.65,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,5.05,6.65,'rect')
    s.win(((U0,V0),(U1,V0)),0.591,0.95,5.05,6.65,'rect')
    s.win(((U0,V0),(U1,V0)),0.682,0.95,5.05,6.65,'rect')
    s.win(((U0,V0),(U1,V0)),0.773,0.95,5.05,6.65,'rect')
    s.win(((U0,V0),(U1,V0)),0.864,0.95,5.05,6.65,'rect')
    s.win(((U0,V0),(U1,V0)),0.955,0.95,5.05,6.65,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.083,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.25,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.417,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.583,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.75,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.917,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.083,0.95,5.05,6.65,'rect')
    s.win(((U0,V1),(U0,V0)),0.25,0.95,5.05,6.65,'rect')
    s.win(((U0,V1),(U0,V0)),0.417,0.95,5.05,6.65,'rect')
    s.win(((U0,V1),(U0,V0)),0.583,0.95,5.05,6.65,'rect')
    s.win(((U0,V1),(U0,V0)),0.75,0.95,5.05,6.65,'rect')
    s.win(((U0,V1),(U0,V0)),0.917,0.95,5.05,6.65,'rect')
    s.win(((U1,V0),(U1,V1)),0.083,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.25,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.417,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.583,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.75,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.917,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.083,0.95,5.05,6.65,'rect')
    s.win(((U1,V0),(U1,V1)),0.25,0.95,5.05,6.65,'rect')
    s.win(((U1,V0),(U1,V1)),0.417,0.95,5.05,6.65,'rect')
    s.win(((U1,V0),(U1,V1)),0.583,0.95,5.05,6.65,'rect')
    s.win(((U1,V0),(U1,V1)),0.75,0.95,5.05,6.65,'rect')
    s.win(((U1,V0),(U1,V1)),0.917,0.95,5.05,6.65,'rect')
    s.win(((U1,V1),(U0,V1)),0.05,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.15,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.35,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.45,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.55,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.65,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.85,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.95,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.05,0.95,5.05,6.65,'rect')
    s.win(((U1,V1),(U0,V1)),0.15,0.95,5.05,6.65,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,5.05,6.65,'rect')
    s.win(((U1,V1),(U0,V1)),0.35,0.95,5.05,6.65,'rect')
    s.win(((U1,V1),(U0,V1)),0.45,0.95,5.05,6.65,'rect')
    s.win(((U1,V1),(U0,V1)),0.55,0.95,5.05,6.65,'rect')
    s.win(((U1,V1),(U0,V1)),0.65,0.95,5.05,6.65,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,5.05,6.65,'rect')
    s.win(((U1,V1),(U0,V1)),0.85,0.95,5.05,6.65,'rect')
    s.win(((U1,V1),(U0,V1)),0.95,0.95,5.05,6.65,'rect')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,4.2,4.38,mat='trim',off=0.04)  # story belt
    s.chimney(U0+(U1-U0)*0.72,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 8.4m/total 9.2m from stories+photo proportion; Overture height None noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
