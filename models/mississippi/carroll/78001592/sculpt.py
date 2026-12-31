#!/usr/bin/env python3
"""Cotesworth (78001592), N of North Carrollton on Old Grenada Rd., North Carrollton.
Evidence: 1840s/1861 Greek Revival 2-story frame house, gable roof, 5-bay south principal elevation rusticated siding, flat-roofed portico with giant-order square columns + simple entablature across facade, central double-leaf doors with sidelights and pedimented cornice, cantilevered balcony with iron balustrade above, paired full-length 6/6 windows flanking, large fixed louvered panels at portico ends upper story; clapboard secondary elevations; stuccoed end chimneys E/W; inset rear gallery with giant square columns connecting to 2-story kitchen quarters NW; 1-story 2-bay library wing east via breezeway; detached hexagonal library SE not modeled. Text+Photos PDF read/viewed.
MATCH: NRHP longitude -89.290 is ~57 km wrong; corrected point 33.537028,-89.909028 (Wikipedia/Wikidata) gives 984f6b78 (372 m2) 2 m away in latest Overture; nearby 162 m2 footprint may be library/kitchen, main house modeled, anchor unverified.
Frame: u width 17m at 189deg, v depth 12m, principal facade at +v. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001592"; NAME="Cotesworth"; GERS="984f6b78-ce54-40cf-b080-baaefb102aa2"
ANG=189; EAVE=7.8; TOTAL=10.2; W=17; D=12
WALL=[0.95, 0.94, 0.9, 1]; ROOF=[0.48, 0.48, 0.5, 1]; ACCENT=[0.25, 0.3, 0.26, 1]; TEXTURE="weatherboard"
ANCHOR=(-89.908996,33.5370327)
FOOTPRINTS=[
 {'gersId': '984f6b78-ce54-40cf-b080-baaefb102aa2', 'version': 4, 'outline': [[-89.9091593, 33.5370805], [-89.9091296, 33.5369316], [-89.9088542, 33.5369697], [-89.9088726, 33.537062], [-89.9089744, 33.537048], [-89.9089856, 33.5371045], [-89.9091593, 33.5370805]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000ac167daa2f7a56c0e068c70dbfc44040d6f4ea2d2f7a56c03018b72cbac440404375ceaa2a7a56c0b238526cbbc44040c04efbf72a7a56c051f69672bec44040ae39f6a22c7a56c0ec3026fdbdc440403c22f0d12c7a56c068041bd7bfc44040ac167daa2f7a56c0e068c70dbfc44040",-89.908996,33.5370327)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (stage-5 fix round folded in) (south front at +v, u westward)
    s.walls(-W2,W2,-D2,D2-3.2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2-3.2,EAVE,TOTAL,axis='u',over=0.45)
    s.walls(-W2-6.5,-W2-1.2,-1,3.5,0,3.8)  # east library wing (u negative = east)
    s.roof_gable(-W2-6.5,-W2-1.2,-1,3.5,3.8,5.6,axis='u',over=0.35)
    s.walls(-W2-1.2,-W2,0.2,2.3,0,3.1,sides='NS')  # breezeway link
    s.box(-W2-1.4,-W2+0.2,-0.1,2.6,3.1,3.35,mat='roof')
    for t in (0.3,0.7): s.win(((-W2-6.5,3.5),(-W2-1.2,3.5)),t,1.0,1.0,3.2)
    s.walls(W2-5,W2,-D2-5,-D2,0,6.8)  # NW kitchen quarters
    s.roof_gable(W2-5,W2,-D2-5,-D2,6.8,8.8,axis='u',over=0.35)
    # Openings/features
    FW=((-W2,D2-3.2),(W2,D2-3.2))
    for t in (0.1,0.3,0.7,0.9):
        s.win(FW,t,1.25,0.7,3.9); s.win(FW,t,1.15,4.7,7.2)
    s.win(FW,0.5,2.0,0.1,3.6,'door'); s.win(FW,0.5,1.5,4.5,7.2,'door')
    for seg in (Lf,Rt):
        for t in (0.3,0.7):
            s.win(seg,t,1.1,1.0,3.8); s.win(seg,t,1.1,4.7,7.1)
    for t in (0.2,0.5,0.8): s.win(Bk,t,1.1,4.7,7.1)
    s.win(Bk,0.5,1.6,0.1,3.4,'door')
    # Features/materials (stage-5)
    for u in (-7.6,-4.56,-1.52,1.52,4.56,7.6):  # six giant-order square columns
        s.box(u-0.27,u+0.27,D2-0.62,D2-0.08,0,7.55,mat='trim')
        s.box(u-0.36,u+0.36,D2-0.71,D2-0.0,7.2,7.55,mat='trim')
    s.box(-W2-0.2,W2+0.2,D2-3.2,D2+0.15,7.55,8.05,mat='trim')  # flat portico roof/entablature
    s.box(-1.6,1.6,D2-3.2,D2-2.0,4.05,4.18,mat='trim')  # cantilevered balcony
    s.rail(((-1.6,D2-2.05),(1.6,D2-2.05)),4.18,5.05,n=15)  # iron balustrade
    for u in (-1.3,0,1.3): s.box(u-0.08,u+0.08,D2-2.7,D2-2.25,3.55,4.05,mat='accent')
    # inset rear gallery with giant square columns to kitchen quarters
    s.box(W2-5,W2+0.2,-D2-2.6,-D2,3.9,4.15,mat='roof')
    for u in (W2-4.6,W2-2.4,W2-0.2): s.box(u-0.22,u+0.22,-D2-2.5,-D2-2.06,0,3.9,mat='trim')
    s.rail(((W2-4.6,-D2-2.3),(W2-0.2,-D2-2.3)),0.1,1.0,n=11)
    s.box(-W2-0.05,-W2+1.5,D2-3.25,D2-3.05,4.6,7.3,mat='accent')
    s.box(W2-1.5,W2+0.05,D2-3.25,D2-3.05,4.6,7.3,mat='accent')
    s.band(-W2,W2,-D2,D2-3.2,7.45,7.8,mat='trim')
    s.chimney(-W2-0.45,-1,0,10.9,1.2); s.chimney(W2+0.45,-1,0,10.9,1.2)
    s.steps(((-W2,D2),(W2,D2)),0.5,w=3.0,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 10.2m from nomination description + photo proportion; Overture ML height not used.",photo_credit="NRHP nomination (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
