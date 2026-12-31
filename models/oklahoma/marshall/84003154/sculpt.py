#!/usr/bin/env python3
"""Marshall County Courthouse (84003154), Courthouse Sq., Madill.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok2-1). 1914 Marshall County Courthouse: large 3-story approximately square faced-stone-block building, all four sides identical, central portion of each side slightly recessed with five window bays separated by Ionic columns rising above first floor to frieze, modern metal windows, large corner pilasters, centered recessed doorways each side, projecting cornice surmounted by parapet, flat roof. Photo: west front, pale stone, regular bays, flagpole.
MATCH: score 90 point-in-footprint area 635.2m2; footprint 24.9x26.8m square-ish matches text. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 21.8deg from east; model rect u[-12.45,12.45] v[-13.4,13.4] m about anchor.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84003154"; NAME='Marshall County Courthouse'; GERS="9d1885db-64b9-44c2-bbba-eef5f7a898a8"
ANG=21.8; EAVE=12.0; TOTAL=13.0
U0,U1,V0,V1=-12.45,12.45,-13.4,13.4
WALL=[0.84, 0.8, 0.72, 1]; ROOF=[0.45, 0.44, 0.42, 1]; ACCENT=[0.3, 0.32, 0.35, 1]; TEXTURE="stone"
ANCHOR=(-96.77063838,34.09077770)
FOOTPRINTS=[
 {'gersId': '9d1885db-64b9-44c2-bbba-eef5f7a898a8', 'version': 2, 'outline': [[-96.7705642, 34.0909264], [-96.7708115, 34.0908507], [-96.7707126, 34.090629], [-96.7704652, 34.0907047], [-96.7705642, 34.0909264]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fa9d81ec503158c0e82bed79a30b41405df8c1f9543158c0cba8e8fea00b41405ee7f05a533158c0db8827bb990b4140312d454d4f3158c0f80b2c369c0b4140fa9d81ec503158c0e82bed79a30b4140",-96.77063838,34.09077770)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,EAVE+0.3,mat='roof')  # flat roof
    [s.win(seg,t,1.55,h,h+2.5) for seg in (F,Bk,Lf,Rt) for t in (0.18,0.34,0.5,0.66,0.82) for h in (4.6,8.6)]  # five bays x upper floors, all sides
    [s.win(seg,t,1.5,1.1,3.7) for seg in (F,Bk,Lf,Rt) for t in (0.18,0.34,0.66,0.82)]  # first floor
    [s.win(seg,0.5,2.0,0.2,3.9,'door') for seg in (F,Bk,Lf,Rt)]  # centered doorways each side
    [s.column(u,V1+0.28,4.0,11.5,0.30) for u in (-8.3,-4.15,0,4.15,8.3)]  # Ionic columns front (simplified shafts)
    [s.column(u,V0-0.28,4.0,11.5,0.30) for u in (-8.3,-4.15,0,4.15,8.3)]
    [s.column(U0-0.28,v,4.0,11.5,0.30) for v in (-8.9,-4.45,0,4.45,8.9)]
    [s.column(U1+0.28,v,4.0,11.5,0.30) for v in (-8.9,-4.45,0,4.45,8.9)]
    s.band(U0,U1,V0,V1,11.45,12.0,mat='trim',off=0.22)  # projecting cornice/frieze
    s.band(U0,U1,V0,V1,12.0,12.75,mat='wall',off=0.05)  # parapet
    [s.box(u-0.65,u+0.65,v-0.65,v+0.65,0,EAVE,mat='wall') for u in (U0,U1) for v in (V0,V1)]  # corner pilasters
    s.band(U0,U1,V0,V1,3.95,4.3,mat='trim',off=0.1); s.steps(F,0.5,w=3.2,top=0.6,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12.0m/total 13.0m from nomination dimensions/storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
