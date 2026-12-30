#!/usr/bin/env python3
"""Miller, Alexander, House (87000076) — manual bespoke sculpt, Yakima County, Washington.
Evidence (S7+photos): Miller Alexander 2st+attic Queen Anne hip square/round/angled bays porte-cochere Tuscan.
Footprint: Overture 2026-12-16.0 GERS b6dd2ad2-6781-43ad-854d-85ecc5ff64a0, 16.6 x 19.1 m in local u/v frame
(u at -71.0 deg from east), area 254.6 m2, rectangularity 0.8; sculpt
origin = footprint ring vertex-mean anchor (-120.507369, 46.6072249), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "87000076"; NAME = 'Miller, Alexander, House'; GERS = "b6dd2ad2-6781-43ad-854d-85ecc5ff64a0"
ANGLE = -71.0; EAVE = 6.8; TOTAL = 9.8
WALL = [0.84, 0.78, 0.66, 1]; ROOF = [0.42, 0.36, 0.3, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-120.507369, 46.6072249)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'b6dd2ad2-6781-43ad-854d-85ecc5ff64a0','version':2,
  'outline':[[-120.5073567,46.607272],[-120.507501,46.607238],[-120.5074584,46.6071516],[-120.5073886,46.6071675],[-120.5073789,46.6071479],[-120.507212,46.6071868],[-120.5072824,46.6073282],[-120.5073738,46.6073074],[-120.5073567,46.607272]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -8.74, 7.89; V0, V1 = -9.11, 9.98   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,inset=2.6,over=0.35)
    s.roof_gable(U0+(U1-U0)*0.28,U0+(U1-U0)*0.72,V0,V1,EAVE,TOTAL-0.25,axis='u',over=0.35)  # cross gable
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U1,V0),(U1,V1)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,4.25,5.85,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,4.25,5.85,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,4.25,5.85,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U1,V0),(U1,V1)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V0),(U1,V0)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.125,0.95,4.25,5.85,'rect')
    s.win(((U0,V0),(U1,V0)),0.375,0.95,4.25,5.85,'rect')
    s.win(((U0,V0),(U1,V0)),0.625,0.95,4.25,5.85,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,4.25,5.85,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,4.25,5.85,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,4.25,5.85,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,4.25,5.85,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,4.25,5.85,'rect')
    s.win(((U0,V1),(U0,V0)),0.25,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.75,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.25,0.95,4.25,5.85,'rect')
    s.win(((U0,V1),(U0,V0)),0.75,0.95,4.25,5.85,'rect')
    s.box(U1,U1+0.85,(V0+V1)/2+1.6,(V0+V1)/2+4.0,0.45,EAVE-0.5,mat='wall')  # projecting bay
    s.box(U1,U1+0.95,(V0+V1)/2+1.5,(V0+V1)/2+4.1,EAVE-0.5,EAVE-0.28,mat='roof')
    _pr=(U1,U1+1.9,V0+0.4,V1-0.4); s.box(_pr[0],_pr[1],_pr[2],_pr[3],0,0.42,mat='trim')  # porch deck
    s.box(_pr[0]-0.15,_pr[1]+0.15,_pr[2]-0.15,_pr[3]+0.15,2.85,3.0700000000000003,mat='roof')  # porch roof
    for _cv in [V0+0.7,(V0+V1)/2,V1-0.7]: s.column(U1+1.65,_cv,0.42,2.85,r=0.13)
    _pw=(U1,U1+1.9,V0-1.9,V1-0.4); s.box(_pw[0],_pw[1],_pw[2],_pw[3],0,0.42,mat='trim')  # wrap return
    s.box(_pw[0]-0.15,_pw[1]+0.15,_pw[2]-0.15,_pw[3]+0.15,2.85,3.0700000000000003,mat='roof')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,3.4,3.58,mat='trim',off=0.04)  # story belt
    s.chimney(U0+(U1-U0)*0.72,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 6.8m/total 9.8m from stories+photo proportion; Overture height 6.4840569496154785 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
