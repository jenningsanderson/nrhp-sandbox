#!/usr/bin/env python3
"""Miami Community Church (05000137), 305 Live Oak, Miami.
Evidence: 1920 Trost & Trost stucco-clad concrete church 'Spanish lines', rectangular plan, flat roof behind parapet with raked cornice, three-bay facade with pilasters, triangular central parapet, side bays suggesting bell towers (former Mission arch/bell), arched recesses with divided-light casements, paired entries. Photos viewed.
MATCH: Nearest candidate dist 15.1m, area 884.5m2 oversize/square vs rectangular church; modelled documented rectangular mass within footprint, flagged merged/oversize. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 17m at 37.4deg, v depth 30m, front facade at +v.
Stage-5 fix applied (see README). No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="05000137"; NAME="Miami Community Church"; GERS="0fffa3f6-570b-4440-98f3-e31072e1ce14"
ANG=37.4; EAVE=7.6; TOTAL=10.05; W=17; D=30
WALL=[0.82, 0.76, 0.66, 1]; ROOF=[0.5, 0.46, 0.42, 1]; ACCENT=[0.3, 0.25, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-110.86856705,33.39944085)
FOOTPRINTS=[{'gersId':'0fffa3f6-570b-4440-98f3-e31072e1ce14','version':2,'outline':[[-110.8685461, 33.39963], [-110.8687909, 33.3994747], [-110.868588, 33.3992517], [-110.8683432, 33.399407], [-110.8685461, 33.39963]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000060a4614296b75bc010406a1327b34040fea325459ab75bc02a0aaafc21b34040ad6c1ff296b75bc0ab2f01ae1ab340400e6d5bef92b75bc09065c1c41fb3404060a4614296b75bc010406a1327b34040",-110.86856705,33.39944085)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: nave + front corner bell-tower bays, not over-deep 2-storey block
    s.walls(-7,7,-13,11,0,EAVE)
    s.box(-7,7,-13,11,EAVE-0.15,EAVE+0.25,mat='roof')  # flat roof behind parapet
    s.band(-7,7,-13,11,EAVE-0.5,EAVE,mat='trim',off=0.08)  # raked cornice read
    for u0,u1 in ((-8.5,-5),(5,8.5)):  # side bays suggesting bell towers
        s.walls(u0,u1,7,14,0,8.9)
        s.box(u0-0.15,u1+0.15,6.85,14.15,8.9,9.25,mat='trim')
        seg=((u0,14),(u1,14))
        s.win(seg,0.5,1.1,6.2,8.3,'arch')   # former bell opening
        s.win(seg,0.5,1.2,1.2,5.2,'arch')
    F=((-5,11),(5,11))
    for u in (-5,-1.7,1.7,5):  # facade pilasters
        s.box(u-0.32,u+0.32,10.9,11.22,0,EAVE,mat='trim')
    s.win(F,0.38,1.05,0.12,2.9,'door'); s.win(F,0.62,1.05,0.12,2.9,'door')  # paired entries
    s.win(F,0.5,1.5,3.6,6.9,'arch')  # central arched recess, single level
    for seg in (((-7,-13),(-7,7)),((7,7),(7,-13))):
        for t in (0.16,0.38,0.6,0.82):
            s.win(seg,t,1.15,1.6,6.4,'arch')  # tall single-level side arches
    s.roof_gable(-3.2,3.2,10.7,11.35,EAVE,9.15,axis='v',over=0.08)  # triangular parapet
    s.box(-0.07,0.07,10.95,11.09,8.95,10.05,mat='trim')
    s.box(-0.42,0.42,10.95,11.09,9.55,9.7,mat='trim')  # cross
    s.steps(F,0.5,w=3.4,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 10.05m after stage-5 fix; nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
