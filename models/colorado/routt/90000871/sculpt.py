#!/usr/bin/env python3
"""Bell Mercantile (90000871), 101--111 Moffat Ave., Oak Creek, Colorado.
Evidence: Section 7 + Photo 1 viewed (side with advertising signs): 1910 two-story frame general store, original shiplap siding, concrete beam foundation, rectangular plan, flat roof slanting to rear, front roof projection over storefront, two brick chimneys, recessed front entrance, multipaned storefront windows, smaller doctor-office storefront + second-floor entrance right.
MATCH: score90 point-in-footprint margin61.1; 297m2/18.7x15.8m.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -0.9deg, W=18.7m D=15.8m centred CU=-0.0 CV=-0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="90000871"; NAME='Bell Mercantile'; GERS="11251155-82be-47fa-9ef2-8013a9061873"
ANG=-0.9; EAVE=6.4; TOTAL=7.1; W=18.7; D=15.8; CU=-0.0; CV=-0.0
WALL=[0.87, 0.84, 0.78, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='wood'
ANCHOR=(-106.956712525,40.27564065)
FOOTPRINTS=[
 {'gersId': '11251155-82be-47fa-9ef2-8013a9061873', 'version': 4, 'outline': [[-106.9566011, 40.2757109], [-106.956821, 40.2757136], [-106.9568239, 40.2755704], [-106.9566041, 40.2755677], [-106.9566011, 40.2757109]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000054F4D1F338BD5AC04B53A97E4A23444011C8258E3CBD5AC0FE874F954A234440FFA14F9A3CBD5AC071DF0FE4452344400D2E670039BD5AC0BFAA69CD4523444054F4D1F338BD5AC04B53A97E4A234440",-106.956712525,40.27564065)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_shed_v(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,over=0.3)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=4; SB=5
    for i,(h0,h1) in enumerate([(0.45, 3.1), (4.2, 5.85)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.5,h0,h1,'rect')
            s.win(Bk,t,1.5,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.5,h0,h1,'rect')
            s.win(Rt,t,1.5,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.chimney(CU-4.0,CV-2.0,6.6,8.2,0.7); s.chimney(CU+4.0,CV-2.0,6.6,8.2,0.7)
    s.box(CU-W2,CU+W2,CV+D2,CV+D2+1.4,3.2,3.45,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 4.50m below two-story form; eave 6.4 shed total 7.1.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
