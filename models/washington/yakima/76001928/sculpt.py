#!/usr/bin/env python3
"""Donald House (76001928) — manual bespoke sculpt, Yakima County, Washington.
Evidence (S7+photos): 2.5st stone 1st/shingle 2nd Prairie/bungalow, shed dormers, broad wrap verandah.
Footprint: Overture 2026-12-16.0 GERS fe9dfb2e-b22b-44b9-b58e-b4cfe528fce2, 29.0 x 21.9 m in local u/v frame
(u at -71.2 deg from east), area 529.2 m2, rectangularity 0.83; sculpt
origin = footprint ring vertex-mean anchor (-120.5070008, 46.6065758), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "76001928"; NAME = 'Donald House'; GERS = "fe9dfb2e-b22b-44b9-b58e-b4cfe528fce2"
ANGLE = -71.2; EAVE = 7.4; TOTAL = 10.2
WALL = [0.7, 0.64, 0.55, 1]; ROOF = [0.48, 0.4, 0.32, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "ashlar"
ANCHOR = (-120.5070008, 46.6065758)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'fe9dfb2e-b22b-44b9-b58e-b4cfe528fce2','version':2,
  'outline':[[-120.5070919,46.6065402],[-120.5070194,46.6063932],[-120.5067926,46.6064461],[-120.5068836,46.6066315],[-120.506925,46.6066223],[-120.5069422,46.6066558],[-120.5070092,46.6066398],[-120.5070231,46.6066684],[-120.5071858,46.6066304],[-120.5071353,46.6065298],[-120.5070919,46.6065402]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -10.27, 18.69; V0, V1 = -11.45, 10.47   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,inset=2.6,over=0.35)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U1,V0),(U1,V1)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.125,0.95,3.81,5.41,'rect')
    s.win(((U1,V0),(U1,V1)),0.375,0.95,3.81,5.41,'rect')
    s.win(((U1,V0),(U1,V1)),0.625,0.95,3.81,5.41,'rect')
    s.win(((U1,V0),(U1,V1)),0.875,0.95,3.81,5.41,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U1,V0),(U1,V1)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V0),(U1,V0)),0.1,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.3,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.7,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.9,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.1,0.95,3.81,5.41,'rect')
    s.win(((U0,V0),(U1,V0)),0.3,0.95,3.81,5.41,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,3.81,5.41,'rect')
    s.win(((U0,V0),(U1,V0)),0.7,0.95,3.81,5.41,'rect')
    s.win(((U0,V0),(U1,V0)),0.9,0.95,3.81,5.41,'rect')
    s.win(((U1,V1),(U0,V1)),0.1,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.3,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.7,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.9,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.1,0.95,3.81,5.41,'rect')
    s.win(((U1,V1),(U0,V1)),0.3,0.95,3.81,5.41,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,3.81,5.41,'rect')
    s.win(((U1,V1),(U0,V1)),0.7,0.95,3.81,5.41,'rect')
    s.win(((U1,V1),(U0,V1)),0.9,0.95,3.81,5.41,'rect')
    s.win(((U0,V1),(U0,V0)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.167,0.95,3.81,5.41,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,3.81,5.41,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,3.81,5.41,'rect')
    _pr=(U1,U1+1.9,V0+0.4,V1-0.4); s.box(_pr[0],_pr[1],_pr[2],_pr[3],0,0.42,mat='trim')  # porch deck
    s.box(_pr[0]-0.15,_pr[1]+0.15,_pr[2]-0.15,_pr[3]+0.15,2.85,3.0700000000000003,mat='roof')  # porch roof
    for _cv in [V0+0.7,(V0+V1)/2,V1-0.7]: s.column(U1+1.65,_cv,0.42,2.85,r=0.13)
    _pw=(U1,U1+1.9,V0-1.9,V1-0.4); s.box(_pw[0],_pw[1],_pw[2],_pw[3],0,0.42,mat='trim')  # wrap return
    s.box(_pw[0]-0.15,_pw[1]+0.15,_pw[2]-0.15,_pw[3]+0.15,2.85,3.0700000000000003,mat='roof')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,2.96,3.14,mat='trim',off=0.04)  # story belt
    s.dormer(U1-0.55,V0+(V1-V0)*0.25,'E',EAVE+0.25,w=1.15,h=1.45,depth=1.45)
    s.dormer(U1-0.55,V0+(V1-V0)*0.75,'E',EAVE+0.25,w=1.15,h=1.45,depth=1.45)
    s.chimney(U0+(U1-U0)*0.3,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    s.chimney(U0+(U1-U0)*0.57,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 7.4m/total 10.2m from stories+photo proportion; Overture height 9.816567420959473 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
