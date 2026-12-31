#!/usr/bin/env python3
"""Stratton's Inn (82001703), Brookfield, Orange County, VT.
Evidence: Stratton's Inn/Tavern c.1795-98, two-story Federal central-chimney plan, ~38x31ft, wood frame clapboard, five-by-four bays, central entrance east with splayed lintel/cornice + five-light transom, side entrances west/south, high hip roof pierced by large central chimney (12x12ft in cellar tapering), cornerboards/frieze/molded box cornice, 12/12-appearing sash, stone foundation, 1890s shed west, 1963 three-bay garage SW corner gable roof matching pitch with open porch three arched bays (Sec.7). Photos 1-4 viewed (east front, garage left, entrance detail).
Match: assumptive nearest 43.5m (score 0, beyond scoring radius) east of NRHP point on East St, elongated 239m2 outline consistent with house+SW garage merged; next candidates 121m+ rejected; identity flagged assumptive.
Footprint problem: assumptive identity, 43.5m from point; merged house+garage outline; house and garage modelled as separate blocks inside.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 164.7 deg; front at -v.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent stage-3 judge's largest discrepancy (see JUDGE.md); pending independent re-judge, no score claimed."""
import math, sys
from pathlib import Path
REF='82001703'; NAME="Stratton's Inn"; GERS='17da1414-311e-48a3-8151-ad96d5d6abd7'
ANG=164.7; EAVE=6.0; TOTAL=10.0
WALL=[0.93, 0.92, 0.88]; ROOF=[0.36, 0.37, 0.4]; ACCENT=[0.45, 0.32, 0.26]; TEXTURE='clapboard'
ANCHOR=(-72.58358125, 44.04742703333333)
FOOTPRINTS=[
 {'gersId': '17da1414-311e-48a3-8151-ad96d5d6abd7', 'version': 1, 'outline': [[-72.5835482, 44.0473029], [-72.5835278, 44.0474685], [-72.5835252, 44.0474899], [-72.5835279, 44.0474901], [-72.5836672, 44.0474989], [-72.5836912, 44.0473119], [-72.5835482, 44.0473029]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder, P
PANEL=[True,1.8]; install_panelization(Builder,PANEL)  # panelized walls/openings: painter renderers mis-sort single-quad walls over windows
PTS=footprint_from_wkb('01030000000100000007000000f0a88cda582552c0c3407c050e064640a353fc84582552c08b8ba372130646401499147a582552c0f6b12726140646406eb36785582552c01f31d52714064640ddefabcd5a2552c0490ca77114064640a2bd55325b2552c0169bfb500e064640f0a88cda582552c0c3407c050e064640',-72.58358125,44.04742703333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5.8,5.8,-11, -1.6,0,6.0)
    s.roof_hip(-5.8,5.8,-11,-1.6,6.0,9.2,inset=3.6)
    s.walls(-5.2,1.8,1.2,8.6,0,3.2)
    s.roof_gable(-5.2,1.8,1.2,8.6,3.2,5.6,axis="v")
    s.walls(2.0,5.8,-1.6,0.5,0,2.6)  # 1890s single-pitch west (rear) shed
    s.roof_shed_v(2.0,5.8,-1.6,0.5,3.1,2.6)
    s.win(((-5.8,-11),(5.8,-11)),0.5,1.2,0.15,2.7,"door")
    for u in (-4.6,-2.3,2.3,4.6):
        s.win(((-5.8,-11),(5.8,-11)),(u+5.8)/11.6,1.05,0.95,2.9); s.win(((-5.8,-11),(5.8,-11)),(u+5.8)/11.6,1.05,3.7,5.5)
    s.win(((-5.8,-11),(5.8,-11)),0.5,1.05,3.7,5.5)
    for x in (-5.8,5.8):  # documented five-by-four bays: four side bays
        for v in (-9.9,-7.6,-5.3,-3.0):
            s.win(((x,-11),(x,-1.6)),(v+11)/9.4,1.0,3.7,5.5)
            if not (x>0 and v==-5.3): s.win(((x,-11),(x,-1.6)),(v+11)/9.4,1.0,0.95,2.9)
    s.win(((5.8,-11),(5.8,-1.6)),0.606,1.05,0.15,2.6,"door")  # south side entrance
    s.win(((-5.8,-1.6),(5.8,-1.6)),0.5,1.1,0.15,2.65,"door")  # west/rear kitchen entrance
    for u in (-3.9,3.9): s.win(((-5.8,-1.6),(5.8,-1.6)),(u+5.8)/11.6,1.0,3.7,5.5)
    s.win(((2.0,0.5),(5.8,0.5)),0.5,0.9,0.85,2.3)
    for u in (-3.9,-1.7,0.5): s.win(((-5.2,1.2),(1.8,1.2)),(u+5.2)/7,1.55,0.15,2.45,"arch")  # recessed garage bays behind open porch
    s.steps(((-5.8,-11),(5.8,-11)),0.5,w=1.9,top=0.45,n=3)
    s.band(-5.8,5.8,-11,-1.6,0,0.55,mat="accent",off=0.06)
    s.band(-5.8,5.8,-11,-1.6,5.55,6.0,mat="trim",off=0.12)
    s.win(((-5.8,-11),(5.8,-11)),0.5,1.1,2.72,3.02)  # five-light transom
    s.box(-1.05,1.05,-11.38,-10.95,3.02,3.38,mat="trim")  # splayed lintel + cornice
    for u in (-0.82,0.82): s.box(u-0.14,u+0.14,-11.28,-11.0,0.15,3.02,mat="trim")
    for u in (-5.65,5.65):
        for v in (-10.85,-1.75): s.box(u-0.16,u+0.16,v-0.16,v+0.16,0,6.0,mat="trim")  # cornerboards
    # open three-arched garage porch: piers + spandrel + shed roof, no solid connector
    for u in (-5.05,-2.8,-0.6,1.65): s.box(u-0.18,u+0.18,-0.62,-0.34,0,2.45,mat="wall")
    s.box(-5.2,1.8,-0.62,-0.34,2.45,2.88,mat="wall")
    s.box(-5.2,1.8,-0.62,1.2,0,0.12,mat="accent")
    s.roof_shed_v(-5.2,1.8,-0.75,1.3,2.88,3.3)
    s.chimney(0,-6.3,7.8,10.0,w=1.5,mat="accent")
    s.band(-5.2,1.8,1.2,8.6,2.95,3.2,mat="trim",off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0m, high hip ridge 9.2m, massive central chimney 10.0m; Overture height 5.1m below eave, not used. Garage eave 3.2m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
