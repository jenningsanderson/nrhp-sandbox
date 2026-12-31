#!/usr/bin/env python3
"""Dexter Cabin (70000163), 912 Harrison Ave., Leadville.
Evidence (text+photos): 1879 hunting-lodge cabin square-hewn logs chinked plaster, exterior severe/ordinary, relocated to Healy House property E10th/Harrison. Photo 1 viewed: one-story front-gable log cabin, tall brick chimney near ridge, front door+ tall window white trim, side windows, small rear/side shed addition, picket fence (not modelled).
MATCH: score38.6 dist1.4m but footprint 611m2 34.7x21.9m is merged museum-complex footprint, far larger than cabin; cabin modelled as small block at footprint center, remainder not modelled, flagged held-identity/footprint.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=34.7m at 13.7deg, v=21.9m, front at +v unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="70000163"; NAME='Dexter Cabin'; GERS="fbeb133a-6d22-43db-a0d9-50a1e6edb720"
ANG=13.7; EAVE=3.0; TOTAL=4.8; W=34.7; D=21.9
WALL=[0.35, 0.26, 0.19, 1]; ROOF=[0.3, 0.26, 0.22, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="wood"
ANCHOR=(-106.28870437500001,39.2518745)
FOOTPRINTS=[
 {'gersId': 'fbeb133a-6d22-43db-a0d9-50a1e6edb720', 'version': 2, 'outline': [[-106.288441, 39.251798], [-106.288488, 39.251944], [-106.2887, 39.251903], [-106.288715, 39.25195], [-106.288801, 39.251934], [-106.288784, 39.25188], [-106.288875, 39.251863], [-106.288831, 39.251724], [-106.288441, 39.251798]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000d6743dd175925ac05f99b7ea3aa0434076525f9676925ac0333674b33fa04340bc96900f7a925ac0d461855b3ea0434056b77a4e7a925ac0151dc9e53fa04340568330b77b925ac00f60915f3fa04340ebe6e26f7b925ac01c42959a3da04340736891ed7c925ac04609fa0b3da043408bc404357c925ac025cff57d38a04340d6743dd175925ac05f99b7ea3aa04340",-106.28870437500001,39.2518745)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-4.5,4.5,-3.2,3.2,0,EAVE)
    s.roof_gable(-4.5,4.5,-3.2,3.2,EAVE,TOTAL,axis='v',over=0.4)
    #STAGE2
    s.win(F,0.35,1.0,0.9,2.5); s.win(F,0.68,1.05,0.15,2.5,'door')
    for t in (0.3,0.65): s.win(Lf,t,0.9,1.0,2.4); s.win(Rt,t,0.9,1.0,2.4)
    #STAGE3
    s.chimney(0,-1.2,3.8,6.4,0.85,mat='accent')
    s.walls(4.5,7.0,-2.6,1.5,0,2.3,mat='wall'); s.roof_shed_u(4.5,7.0,-2.6,1.5,2.3,2.9,over=0.2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.0/total 4.8m one-story cabin photo; chimney 6.4m.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
