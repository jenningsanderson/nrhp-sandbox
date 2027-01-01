#!/usr/bin/env python3
"""Summer Saloon (74000591), 3rd and Front Sts., Fairplay, Colorado.
Evidence: Nomination + Photo 1 viewed: one-story false-front stone saloon simulated cut stone tinted mortar, three-bay pier/spandrel facade entablature frieze wood box cornice date stone, flat/sloped roof, large storefront windows central double door.
MATCH: weak nearest score7 dist33m 59m2/11x6.1m; alternatives 39m smaller, size convergence flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 54.4deg, W=11.0m D=6.1m centred CU=-1.49 CV=-0.1 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="74000591"; NAME='Summer Saloon'; GERS="700b5cbd-bc37-4c1c-9001-a8622e02478b"
ANG=54.4; EAVE=4.6; TOTAL=5.6; W=11.0; D=6.1; CU=-1.49; CV=-0.1
WALL=[0.66, 0.56, 0.46, 1]; ROOF=[0.44, 0.42, 0.4, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='stone'
ANCHOR=(-106.00486755,39.2250766625)
FOOTPRINTS=[
 {'gersId': '700b5cbd-bc37-4c1c-9001-a8622e02478b', 'version': 1, 'outline': [[-106.0048848, 39.225009], [-106.0048296, 39.2250692], [-106.0048456, 39.225078], [-106.0048269, 39.2250984], [-106.0048564, 39.2251147], [-106.0048714, 39.2250983], [-106.0048834, 39.225105], [-106.0049423, 39.2250407], [-106.0048848, 39.225009]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000D70F560850805AC020274C18CD9C43406083CF204F805AC01FAB4A11CF9C4340E361EB634F805AC049861C5BCF9C434007697C154F805AC0E3303D06D09C434048CB37914F805AC0A72CF98ED09C4340E3EB21D04F805AC04E716605D09C4340C5D2760250805AC042959A3DD09C43407D3782F950805AC06D623722CE9C4340D70F560850805AC020274C18CD9C4340",-106.00486755,39.2250766625)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.box(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.18,EAVE+0.12,mat='roof')
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.5,EAVE+0.12,mat='trim',off=0.1)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=2
    for i,(h0,h1) in enumerate([(0.45, 3.1)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.8,h0,h1,'rect')
            s.win(Bk,t,1.8,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.8,h0,h1,'rect')
            s.win(Rt,t,1.8,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,4.2,5.6,mat='trim',off=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'one-story false-front/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
