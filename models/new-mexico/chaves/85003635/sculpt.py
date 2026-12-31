#!/usr/bin/env python3
"""Diamond A Ranch (85003635), US 380 14 mi. W of Roswell, Roswell.
Evidence read/viewed: NPS nomination Section 7 read; Photos not digitized. Diamond A Ranch headquarters house + bunkhouse, stone late-1880s/early-1890s pitched metal roofs. HQ L-shaped two-feet stone walls, hipped gable metal roof, shed portal inside L square posts, 1930s cement-block/wood SW addition front entrance, 2/2 windows, two chimneys brick on slope + stone on ridge. Bunkhouse to rear (separate, not modelled).
MATCH: Assumptive nearest <=25m: 332m2 12-vertex L/irregular footprint 12.8m NW of point converging with L-shaped HQ; score 27.2, US 380 ranch road evidence weak/rural. Bunkhouse candidate 591m2 south rejected as second building. Anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at 180deg, v outward to front (+v = front);
model envelope 23.0x16.0m centred at offset (0.0,0.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85003635"; NAME='Diamond A Ranch'; GERS="d3840629-e64b-45a7-aeb7-e747d69fb0c6"
ANG=180; EAVE=3.8; TOTAL=6.2; W=23.0; D=16.0
OU=0.0; OV=0.0
WALL=[0.66, 0.58, 0.48, 1]; ROOF=[0.58, 0.56, 0.54, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="stone"
ANCHOR=(-104.853043575,33.351815716666664)
FOOTPRINTS=[
 {'gersId': 'd3840629-e64b-45a7-aeb7-e747d69fb0c6', 'version': 4, 'outline': [[-104.8530193, 33.3518378], [-104.8528412, 33.351789], [-104.8528129, 33.351861], [-104.853072, 33.351932], [-104.8531022, 33.3518552], [-104.8530914, 33.3518522], [-104.8531057, 33.3518158], [-104.8531396, 33.3518251], [-104.8531706, 33.3517462], [-104.8530738, 33.3517197], [-104.8530507, 33.3517783], [-104.8530435, 33.3517763]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000d61643de97365ac0903f620509ad40409cab41f394365ac0d80b056c07ad4040d8c68e7c94365ac072deffc709ad404088484dbb98365ac03b35971b0cad40405249f83999365ac0ba76589709ad4040eddfab0c99365ac049032e7e09ad4040ff61a64899365ac0a89bd54c08ad40400b3bd6d699365ac0ba34d99a08ad4040283adc589a365ac003bffc0406ad4040c404dac298365ac0f16db02605ad40401d95f66198365ac0a3f8421207ad40402fa4c34398365ac002017c0107ad4040d61643de97365ac0903f620509ad4040",-104.853043575,33.351815716666664)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,OV-1,V1,0,EAVE)
    s.roof_gable(U0,U1,OV-1,V1,EAVE,TOTAL,axis='u',over=0.45)  # hipped-gable read as clear gable, metal roof
    s.walls(U0,OU-2,V0,OV-1,0,EAVE-0.3)
    s.roof_gable(U0,OU-2,V0,OV-1,EAVE-0.3,TOTAL-0.8,axis='v',over=0.35)
    for t in (0.16,0.36,0.62,0.84): s.win(F,t,1.05,0.95,2.8)  # 2/2 sash, regular rhythm
    s.win(((U0,V0),(OU-2,V0)),0.5,1.15,0.2,2.7,'door')
    Rt=((U1,V1),(U1,OV-1)); Bk=((OU-2,V0),(U0,V0))  # L-plan wall planes only
    for t in (0.3,0.65):
        s.win(Lf,t,1.0,0.95,2.8); s.win(Rt,t,1.0,0.95,2.8); s.win(Bk,t,1.0,0.95,2.8)
    s.box(OU-2,U1-1,OV-3.2,OV-1,0,0.25,mat='trim')
    s.box(OU-2,U1-1,OV-3.35,OV-1,2.85,3.1,mat='roof')
    for i in range(5):
        cu=OU-1+i*(W/2-1)/4
        s.box(cu-0.11,cu+0.11,OV-3.11,OV-2.89,0.25,2.85,mat='trim')  # square portal posts inside the L
    s.chimney(OU+3,OV+2.5,5.2,6.8,0.7,mat='wall')
    s.chimney(OU-5,OV-4,4.8,6.2,0.65,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One story + hipped gable metal roof from Section 7.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
