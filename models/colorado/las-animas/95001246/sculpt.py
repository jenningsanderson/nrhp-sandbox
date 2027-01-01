#!/usr/bin/env python3
"""First Christian Church (95001246), 200 S. Walnut St., Trinidad, Colorado.
Evidence: Section 7 + Photo 1 viewed: two-story full basement red brick common bond church sloping site, concrete water table, gabled roof, arched windows, entry porch/tower element, doors basement level.
MATCH: score56 dist10m name First Christian Church margin18; 630m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -64.7deg, W=27.6m D=22.8m centred CU=0.0 CV=-0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="95001246"; NAME='First Christian Church'; GERS="24b33534-d454-45a3-95d8-1d6305fa4682"
ANG=-64.7; EAVE=7.4; TOTAL=10.2; W=27.6; D=22.8; CU=0.0; CV=-0.0
WALL=[0.58, 0.36, 0.3, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.84, 0.8, 0.72, 1]; TEXTURE='brick'
ANCHOR=(-104.501511,37.1690753)
FOOTPRINTS=[
 {'gersId': '24b33534-d454-45a3-95d8-1d6305fa4682', 'version': 2, 'outline': [[-104.5014606, 37.1692312], [-104.5016938, 37.1691439], [-104.5015614, 37.1689194], [-104.5013282, 37.1690067], [-104.5014606, 37.1692312]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000E24E33EE17205AC03EBB325EA9954240C8E64FC01B205AC0B168DF81A6954240E77BFC9419205AC07954A1269F95424001E4DFC215205AC006A7F402A2954240E24E33EE17205AC03EBB325EA9954240",-104.501511,37.1690753)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=6; SB=4
    for i,(h0,h1) in enumerate([(0.9, 3.15), (4.7, 6.85)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'arch')
            s.win(Bk,t,1.05,h0,h1,'arch')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'arch')
            s.win(Rt,t,1.05,h0,h1,'arch')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.box(CU-W2,CU-W2+5,CV+D2-4,CV+D2+1,0,9.2,mat='wall'); s.pyramid(CU-W2+2.5,CV+D2-1.5,3.0,3.0,9.2,11.4)
    s.steps(F,0.5,w=3.0,top=0.8,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 5.95m below eave; form-based.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
