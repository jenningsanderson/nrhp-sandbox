#!/usr/bin/env python3
"""First Methodist Episcopal Church (05000783), 216 Broom St., Trinidad, Colorado.
Evidence: Section 7 + Photo 1 viewed: Romanesque Revival buff brick irregular plan two stories raised basement, central metal dome complex roof, three short square crenellated corner towers limestone trim/belt/dripstone/coping, arched tower entrances, sandstone foundation.
MATCH: score108 point-in+name margin96; 513m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 89.9deg, W=29.5m D=20.0m centred CU=1.42 CV=-3.58 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="05000783"; NAME='First Methodist Episcopal Church'; GERS="4ab9a542-5f6a-4437-9932-169f39ae9e06"
ANG=89.9; EAVE=7.2; TOTAL=10.0; W=29.5; D=20.0; CU=1.42; CV=-3.58
WALL=[0.78, 0.66, 0.5, 1]; ROOF=[0.45, 0.55, 0.52, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE='brick'
ANCHOR=(-104.51115335882353,37.17354065294118)
FOOTPRINTS=[
 {'gersId': '4ab9a542-5f6a-4437-9932-169f39ae9e06', 'version': 2, 'outline': [[-104.5109995, 37.1736867], [-104.5112174, 37.1736872], [-104.5112175, 37.1736523], [-104.5112034, 37.1736523], [-104.5112035, 37.1736277], [-104.5111843, 37.1735898], [-104.511201, 37.1735507], [-104.5112013, 37.1735271], [-104.5112256, 37.1735273], [-104.5112261, 37.1734922], [-104.5112088, 37.1734921], [-104.5112093, 37.1734486], [-104.511176, 37.17342], [-104.5110678, 37.17342], [-104.5110328, 37.1734472], [-104.5110327, 37.173485], [-104.5110001, 37.1734849], [-104.5109995, 37.1736867]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000120000006E313F37B4205AC00520A45D3B9642405B892FC9B7205AC0EEDDD5613B96424025E99AC9B7205AC006B0123D3A964240A826778EB7205AC006B0123D3A9642407286E28EB7205AC00097B66E39964240A2AE5A3EB7205AC0A8F5C83038964240AE2B6684B7205AC05559CAE8369642400D4BA885B7205AC020BCD12236964240313894EBB7205AC04A3B7F24369642402517ADEDB7205AC0388E0EFE349642405B5B1DA5B7205AC0A3CE37FD349642404F3A36A7B7205AC0BC4450903396424002A08A1BB7205AC0753C66A0329642407AC2B755B5205AC0753C66A032964240BBCBEAC2B4205AC098CA918433964240F16B7FC2B4205AC05CACA8C1349642402D70C339B4205AC0C7ECD1C0349642406E313F37B4205AC00520A45D3B964240",-104.51115335882353,37.17354065294118)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,5,over=0.4)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=5; SB=4
    for i,(h0,h1) in enumerate([(0.9, 3.05), (4.6, 6.65)]):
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
    for u,v in ((CU-W2+2,CV+D2-2),(CU+W2-2,CV+D2-2),(CU-W2+2,CV-D2+2)):
        s.box(u-1.8,u+1.8,v-1.8,v+1.8,0,9.6,mat='wall'); s.band(u-1.8,u+1.8,v-1.8,v+1.8,9.2,9.9,mat='trim',off=0.15)
    s.cyl(CU,CV,3.2,9.2,10.6,mat='roof'); s.cone(CU,CV,3.6,10.6,12.2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 5.19m below eave; dome/towers form.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
