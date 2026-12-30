#!/usr/bin/env python3
"""Moore, Edward B., House (87000081) — manual bespoke sculpt, Yakima County, Washington.
Evidence (S7+photos): Moore Colonial Revival 2.5st classical portico/dormers.
Footprint: Overture 2026-12-16.0 GERS 243c92bf-3136-4316-9067-abbda6e82c7f, 243.8 x 122.8 m in local u/v frame
(u at -71.0 deg from east), area 19641.7 m2, rectangularity 0.66; sculpt
origin = footprint ring vertex-mean anchor (-120.507505, 46.5975202), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "87000081"; NAME = 'Moore, Edward B., House'; GERS = "243c92bf-3136-4316-9067-abbda6e82c7f"
ANGLE = -71.0; EAVE = 7.4; TOTAL = 10.4
WALL = [0.88, 0.86, 0.8, 1]; ROOF = [0.38, 0.36, 0.34, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-120.507505, 46.5975202)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'243c92bf-3136-4316-9067-abbda6e82c7f','version':2,
  'outline':[[-120.5073747,46.5986458],[-120.5080162,46.5984953],[-120.5077727,46.5980053],[-120.508369,46.5978654],[-120.5083151,46.5977567],[-120.5082033,46.5977829],[-120.5081695,46.5977147],[-120.508249,46.5976961],[-120.5081387,46.597473],[-120.5080668,46.5974898],[-120.5079831,46.5973203],[-120.5081003,46.597293],[-120.5079036,46.5968936],[-120.5077863,46.5969209],[-120.5077234,46.5967929],[-120.5079808,46.5967332],[-120.5078081,46.5963817],[-120.5071665,46.5965305],[-120.5070955,46.596386],[-120.5064832,46.596528],[-120.5067218,46.5970139],[-120.5066853,46.5970224],[-120.5068319,46.5973205],[-120.5066045,46.5973733],[-120.5067797,46.5977296],[-120.5068738,46.5977077],[-120.5069551,46.5978729],[-120.5071425,46.5978294],[-120.5071854,46.5979166],[-120.5072254,46.5979073],[-120.507394,46.5982495],[-120.5073719,46.5982495],[-120.5074339,46.5983743],[-120.50726,46.5984151],[-120.5073747,46.5986458]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -7.38, 21.87; V0, V1 = -10.03, 7.17   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,inset=2.6,over=0.35)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.1,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.3,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.7,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.9,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.1,0.95,3.81,5.41,'rect')
    s.win(((U0,V0),(U1,V0)),0.3,0.95,3.81,5.41,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,3.81,5.41,'rect')
    s.win(((U0,V0),(U1,V0)),0.7,0.95,3.81,5.41,'rect')
    s.win(((U0,V0),(U1,V0)),0.9,0.95,3.81,5.41,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.7,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.125,0.95,3.81,5.41,'rect')
    s.win(((U0,V1),(U0,V0)),0.375,0.95,3.81,5.41,'rect')
    s.win(((U0,V1),(U0,V0)),0.625,0.95,3.81,5.41,'rect')
    s.win(((U0,V1),(U0,V0)),0.875,0.95,3.81,5.41,'rect')
    s.win(((U1,V0),(U1,V1)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.125,0.95,3.81,5.41,'rect')
    s.win(((U1,V0),(U1,V1)),0.375,0.95,3.81,5.41,'rect')
    s.win(((U1,V0),(U1,V1)),0.625,0.95,3.81,5.41,'rect')
    s.win(((U1,V0),(U1,V1)),0.875,0.95,3.81,5.41,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,3.81,5.41,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,3.81,5.41,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,3.81,5.41,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,3.81,5.41,'rect')
    s.box((U0+U1)/2-2.6,(U0+U1)/2+2.6,V0-2.2,V0,0,0.45,mat='trim')  # portico deck
    for _cu in ((U0+U1)/2-2.3,(U0+U1)/2-0.8,(U0+U1)/2+0.8,(U0+U1)/2+2.3): s.column(_cu,V0-1.95,0.45,6.4,r=0.17)
    s.roof_gable((U0+U1)/2-2.8,(U0+U1)/2+2.8,V0-2.2,V0,6.4,7.9,axis='v',over=0.25)  # pediment
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,2.96,3.14,mat='trim',off=0.04)  # story belt
    s.dormer(U0+(U1-U0)*0.25,V0+0.55,'S',EAVE+0.25,w=1.15,h=1.45,depth=1.45)
    s.dormer(U0+(U1-U0)*0.75,V0+0.55,'S',EAVE+0.25,w=1.15,h=1.45,depth=1.45)
    s.chimney(U0+(U1-U0)*0.3,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    s.chimney(U0+(U1-U0)*0.57,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 7.4m/total 10.4m from stories+photo proportion; Overture height 7.0340986251831055 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
