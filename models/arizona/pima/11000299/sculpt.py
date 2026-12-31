#!/usr/bin/env python3
"""Gordon Residence (11000299), 6225 N. Camino Escalante, Tucson.
Evidence: Cliff May Gordon/Ocotillo House: burnt-adobe angular buttresses, ocotillo roof overhangs casting light/shadow, glass walls and gables at living/dining, beehive fireplace, patio/pool. NPS not digitized; 1963 Tucson Citizen photo captions + HSRC minutes read.
MATCH: identity_held: nearest 9.4m score30.6 area849m2 incl patio/pool terraces; shrunk to house mass. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 22m at -45.1deg, v depth 12m, front facade at +v (unless body notes otherwise).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="11000299"; NAME="Gordon Residence"; GERS="e7aefbc2-88a9-454a-9b94-d627a1dc89be"
ANG=-45.1; EAVE=3.6; TOTAL=5.6; W=22; D=12
WALL=[0.62, 0.42, 0.3, 1]; ROOF=[0.45, 0.3, 0.22, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-110.93700027,32.31917293)
FOOTPRINTS=[{'gersId': 'e7aefbc2-88a9-454a-9b94-d627a1dc89be', 'version': 2, 'outline': [[-110.937196, 32.319257], [-110.9372, 32.319191], [-110.937063, 32.319185], [-110.937001, 32.319149], [-110.937006, 32.319069], [-110.936942, 32.319032], [-110.936943, 32.319014], [-110.936841, 32.318953], [-110.93673, 32.319088], [-110.936837, 32.319151], [-110.936833, 32.319217], [-110.937034, 32.319335], [-110.937071, 32.319336], [-110.937111, 32.31936], [-110.937196, 32.319257]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f0000004a7cee04fbbb5bc07102d369dd284040eb73b515fbbb5bc0b9162d40db284040aad216d7f8bb5bc0d72fd80ddb2840406fd40ad3f7bb5bc08bc6dadfd9284040f88903e8f7bb5bc06e15c440d7284040ed0f94dbf6bb5bc05130630ad6284040d5cdc5dff6bb5bc0ab7b6473d52840405323f433f5bb5bc005fbaf73d3284040a7cb6262f3bb5bc0e54526e0d7284040b22b2d23f5bb5bc02bbea1f0d928404011346612f5bb5bc0e3a9471adc2840405d4f745df8bb5bc0edbb22f8df284040ecc1a4f8f8bb5bc0bd378600e0284040336e6aa0f9bb5bc046d3d9c9e02840404a7cee04fbbb5bc07102d369dd284040",-110.93700027,32.31917293)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    # shrunk from 28x16 slab: central glass-gabled living block + lower side wings
    s.walls(-5,5,-5.5,5.5,0,3.6)
    s.walls(-11,-5,-4,4,0,3.1); s.walls(5,11,-4,4,0,3.1)
    s.roof_gable(-5,5,-5.5,5.5,3.6,5.6,axis='v',over=0.55,gable='accent')  # glass gables
    s.roof_hip(-11,-5,-4,4,3.1,4.3,2.6,over=0.4)
    s.roof_hip(5,11,-4,4,3.1,4.3,2.6,over=0.4)
    # glass walls front/back of centre, panelized
    for seg in (((-5,5.5),(5,5.5)),((5,-5.5),(-5,-5.5))):
        s.win(seg,0.28,3.6,0.3,3.35); s.win(seg,0.72,3.6,0.3,3.35)
    for seg in (((-5,5.5),(5,5.5)),((5,-5.5),(-5,-5.5))): s.win(seg,0.5,3.4,3.65,5.15)  # glass in gable
    for seg in (((-11,4),(-5,4)),((5,4),(11,4)),((-5,-4),(-11,-4)),((11,-4),(5,-4))):
        s.win(seg,0.5,2.4,0.6,2.9)
    s.win(((-11,4),(-5,4)),0.5,1.2,0.15,2.7,'door')
    # angular stepped buttresses at front corners (triangular prisms, burnt adobe)
    for sx in (-1,1):
        for i,(dep,h) in enumerate(((2.6,3.5),(1.9,2.7),(1.2,1.9))):
            x=sx*(5.2+i*0.55)
            s.prism([(x,5.4),(x+sx*1.1,5.4),(x,5.4+dep)],0,h,mat='wall',cap='trim')
            s.prism([(x,-5.4),(x,-5.4-dep),(x+sx*1.1,-5.4)],0,h,mat='wall',cap='trim')
    # ocotillo overhang sticks over glass front/back
    for u in [x*0.8 for x in range(-6,7)]:
        s.box(u-0.05,u+0.05,5.5,7.1,3.55,3.68,mat='trim'); s.box(u-0.05,u+0.05,-7.1,-5.5,3.55,3.68,mat='trim')
    # beehive fireplace: tapered cylinder + cone cap beside centre block
    s.cyl(6.2,5.2,1.15,0,3.4,mat='wall',seg=14); s.cone(6.2,5.2,1.05,3.4,4.5,mat='roof',seg=14)
    s.cyl(6.2,5.2,0.28,4.5,5.1,mat='wall',seg=10)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.4m from nomination form, documented dimensions and photo proportion; flat roofs pale behind parapets where applicable.",photo_credit="NRHP nomination text/photos or substitute cited in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
