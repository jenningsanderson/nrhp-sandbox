#!/usr/bin/env python3
"""Knight--Wood House (04001111), 1860 W. Littleton Blvd., Littleton, Colorado.
Evidence: Section 7 (1925 Bungalow/Craftsman, stucco walls asphalt roof) + Photo 1 viewed: one-story stucco bungalow, broad gable roof dormer, front gable porch wing, grouped windows, raised foundation steps, chimney.
MATCH: score90 point-in-footprint; adjacent named Knight-Wood House footprint 214m2 at 6m is duplicate outline of same house, rejected in favor of point-in 196m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 89.4deg, W=17.0m D=14.2m centred CU=-0.28 CV=-1.08 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="04001111"; NAME='Knight--Wood House'; GERS="1d239cbc-4de9-45c2-a09a-d9781fd45969"
ANG=89.4; EAVE=3.6; TOTAL=6.0; W=17.0; D=14.2; CU=-0.28; CV=-1.08
WALL=[0.78, 0.7, 0.58, 1]; ROOF=[0.35, 0.32, 0.3, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='stucco'
ANCHOR=(-105.010101075,39.612961625)
FOOTPRINTS=[
 {'gersId': '1d239cbc-4de9-45c2-a09a-d9781fd45969', 'version': 2, 'outline': [[-105.0101231, 39.6130096], [-105.0101709, 39.61301], [-105.0101726, 39.612883], [-105.0101046, 39.6128825], [-105.0101041, 39.6129189], [-105.0100061, 39.6129181], [-105.0100045, 39.613035], [-105.0101227, 39.6130359], [-105.0101231, 39.6130096]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000C9DB5BDBA5405AC028113C1977CE4340BDB7D8A3A6405AC07C0F971C77CE43402E14FAAAA6405AC01EA33CF372CE434082A2C38DA5405AC036E50AEF72CE43408EC3AA8BA5405AC0D64C632074CE4340AC10A0F0A3405AC03050AD1974CE43400514EAE9A3405AC0D5264EEE77CE43409F5CAED9A5405AC010E3DAF577CE4340C9DB5BDBA5405AC028113C1977CE4340",-105.010101075,39.612961625)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=4; SB=3
    for i,(h0,h1) in enumerate([(0.9, 3.05)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.62)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'rect')
            s.win(Bk,t,1.05,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'rect')
            s.win(Rt,t,1.05,h0,h1,'rect')
    s.win(F,0.62,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.dormer(CU+2.5,CV+D2-2.0,'S',4.3,w=2.0,h=1.2,depth=1.6)
    s.box(CU-1.0,CU+3.2,CV+D2,CV+D2+1.9,2.9,3.15,mat='roof')
    for u in (CU-0.7,CU+2.9): s.column(u,CV+D2+1.7,0.5,2.9,0.13)
    s.chimney(CU-W2+1.5,CV,5.0,7.0,0.65)
    s.steps(F,0.62,w=2.0,top=0.55,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 5.76m ~roof peak; eave 3.6 total 6.0 photo form.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
