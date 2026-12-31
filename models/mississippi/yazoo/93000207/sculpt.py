#!/usr/bin/env python3
"""Augustus J. Oakes House (93000207), 308 Monroe St., Yazoo City.
Evidence: Two-story wood-frame Queen Anne/Colonial Revival free-classical house, weatherboard, low pyramidal hipped roof, southeast semi-octagonal tower/bay through both stories with steep octagonal roof, two-story veranda enveloping south facade and wrapping east/west on paired Tuscan columns, brick pier/infill foundation, concrete front steps with brick flank walls, tin cresting ornaments.
MATCH: Score 34.5, dist 5.5m, 328.5m2, named 'Oakes African American Culture Museum' in Overture; strong name/size match.
Frame: u width 24.2m at 180deg, v depth 20.2m, front facade at +v.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Status held; stage-5 fix round pending re-judge."""
import math, sys
from pathlib import Path
REF="93000207"; NAME="Augustus J. Oakes House"; GERS="fa2e1469-7dec-4e9f-8f96-873505dbd2a4"
ANG=180; EAVE=7.3; TOTAL=11.6; W=24.2; D=20.2
WALL=[0.86, 0.83, 0.76, 1]; ROOF=[0.4, 0.4, 0.42, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="wood"
ANCHOR=(-90.41368192, 32.84393779)
FOOTPRINTS=[
 {
  "gersId": "fa2e1469-7dec-4e9f-8f96-873505dbd2a4",
  "version": 3,
  "outline": [
   [
    -90.413735,
    32.8440571
   ],
   [
    -90.4137721,
    32.8440298
   ],
   [
    -90.41371,
    32.8439702
   ],
   [
    -90.4137951,
    32.8439076
   ],
   [
    -90.4137797,
    32.8438928
   ],
   [
    -90.4137848,
    32.843889
   ],
   [
    -90.4137468,
    32.8438526
   ],
   [
    -90.41374,
    32.8438576
   ],
   [
    -90.4136989,
    32.8438181
   ],
   [
    -90.4136632,
    32.8438179
   ],
   [
    -90.4135545,
    32.8439032
   ],
   [
    -90.4135536,
    32.8439297
   ],
   [
    -90.4135893,
    32.8439639
   ],
   [
    -90.4135826,
    32.8439689
   ],
   [
    -90.4136203,
    32.844005
   ],
   [
    -90.4136276,
    32.8439997
   ],
   [
    -90.4136471,
    32.8440184
   ],
   [
    -90.413674,
    32.8439987
   ],
   [
    -90.413735,
    32.8440571
   ]
  ]
 }
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000130000007a8d5da27a9a56c0723a24100a6c4040d35ff93d7b9a56c0baec212b096c4040cd0182397a9a56c038e62b37076c4040af6f719e7b9a56c0456c0b2a056c4040ebcfd95d7b9a56c039aae4ad046c40403ee53d737b9a56c0213a048e046c4040c7b4dbd37a9a56c081d2ab5c036c4040034356b77a9a56c0933d9d86036c40400979f30a7a9a56c0eda2433b026c4040c2e33675799a56c0c3239639026c404046274bad779a56c0b07e2205056c404028c984a9779a56c0c1cf6ee3056c40406f5e413f789a56c097c05202076c4040754c2723789a56c0a92b442c076c40408d5d47c1789a56c08b54185b086c404045aee5df789a56c0baaaa22e086c404075a5af31799a56c0739c80cb086c4040274d83a2799a56c0ea2e3f26086c40407a8d5da27a9a56c0723a24100a6c4040",-90.41368192,32.84393779)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.box(-W2,W2,-D2,D2,0,.9,mat='accent')
    s.walls(-W2+2.4,W2-2.4,-D2+1.5,D2-2.6,.9,EAVE)
    s.roof_hip(-W2+2.4,W2-2.4,-D2+1.5,D2-2.6,EAVE,9.45,3.4,over=.45)  # low pyramidal hip
    s.cyl(-W2+2.6,D2-2.6,2.7,.9,7.95,mat='wall',seg=8)  # SE semi-octagonal tower (u- = east)
    s.cone(-W2+2.6,D2-2.6,3.3,7.95,11.6,mat='roof',seg=8)  # steep octagonal tower roof, clear of main roof
    Lf=((-W2+2.4,-D2+1.5),(-W2+2.4,D2-2.6)); Rt=((W2-2.4,D2-2.6),(W2-2.4,-D2+1.5)); Bk=((W2-2.4,-D2+1.5),(-W2+2.4,-D2+1.5))
    Fm=((-W2+2.4,D2-2.6),(W2-2.4,D2-2.6))
    for t in (.2,.5,.8):
        s.win(Fm,t,1.05,1.7,4.1); s.win(Fm,t,1.05,5.0,7.0)
    s.win(Fm,.5,1.5,.9,3.6,'door')
    for seg in (Lf,Rt):
        for t in (.3,.6,.85):
            s.win(seg,t,.95,1.7,4.0); s.win(seg,t,.95,5.0,7.0)
    for t in (.25,.5,.75):
        s.win(Bk,t,.95,1.7,4.0); s.win(Bk,t,.95,5.0,7.0)
    s.box(-W2,W2,D2-2.6,D2,3.95,4.2,mat='trim')
    s.roof_shed_v(-W2,W2,D2-2.6,D2+.2,7.35,6.95,over=.08)  # veranda roof, pitched
    s.box(-W2,-W2+2.4,-D2+2,D2,3.95,4.2,mat='trim')     # side veranda floors wrap east/west
    s.box(W2-2.4,W2,-D2+2,D2,3.95,4.2,mat='trim')
    s.roof_shed_u(-W2,-W2+2.4,-D2+2,D2,6.95,7.35,over=.08)
    s.roof_shed_u(W2-2.4,W2,-D2+2,D2,7.35,6.95,over=.08)
    for u in (-W2+.4,W2-.4):
        s.rail(((u,-D2+2.4),(u,D2-.3)),4.2,5.1,n=11)
        s.rail(((u,-D2+2.4),(u,D2-.3)),.9,1.82,n=11)
        for v in (-6,-2,2,6):
            s.column(u,v,.9,3.95,.12); s.column(u,v,4.2,6.95,.11)
    for i in range(9):                                   # tin cresting along the hip ridge
        u=-5.6+i*1.4; s.box(u-.09,u+.09,-.75,-.35,9.45,9.82,mat='trim')
    s.column(-W2+2.6,D2-2.6,11.6,12.25,.07)              # tower finial
    for i in range(8):                                   # brick pier foundation read
        u=-W2+1.2+i*(W-2.4)/7; s.box(u-.42,u+.42,D2-.15,D2+.12,0,.95,mat='wall')
    for i in range(7):
        u=-W2+1+i*(W-2)/6
        s.column(u-.22,D2-.35,.9,3.95,.11); s.column(u+.22,D2-.35,.9,3.95,.11)
        s.column(u,D2-.35,4.2,6.95,.1)
    s.rail(((-W2+.4,D2-.3),(W2-.4,D2-.3)),4.2,5.1,n=15)
    s.chimney(2,-3,8.6,10.9,.65)
    s.steps(((-W2,D2),(W2,D2)),.5,w=2.8,top=.9,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.3m/total 10.6m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
