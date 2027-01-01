#!/usr/bin/env python3
"""IOOF Hall (93000200), Jct. of 4th St. and Curtis Ave., De Beque, Colorado.
Evidence: Section 7 + Photo 1 viewed: IOOF two-story frame 25x93ft concrete foundation stamped metal siding resembling stone block, rolled asphalt roof slants rear, three-bay storefront recessed double doors transom band secondary cornice upper windows parapet.
MATCH: score90 point-in margin62; 230m2 vs 25x93ft 216m2 excellent.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.5deg, W=29.4m D=7.9m centred CU=0.0 CV=-0.07 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="93000200"; NAME='IOOF Hall'; GERS="e5f55984-f5c9-4a4a-8af7-e972ac30bfe1"
ANG=0.5; EAVE=6.2; TOTAL=7.4; W=29.4; D=7.9; CU=0.0; CV=-0.07
WALL=[0.72, 0.64, 0.56, 1]; ROOF=[0.48, 0.46, 0.44, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='stamped-metal'
ANCHOR=(-108.21466355000001,39.3334819)
FOOTPRINTS=[
 {'gersId': 'e5f55984-f5c9-4a4a-8af7-e972ac30bfe1', 'version': 2, 'outline': [[-108.2148339, 39.3335159], [-108.2148339, 39.3334468], [-108.2144932, 39.3334467], [-108.2144932, 39.3335182], [-108.2148339, 39.3335159]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009EA4AFD6BF0D5BC0179925A6B0AA43409EA4AFD6BF0D5BC0597A7E62AEAA4340B9CDAF41BA0D5BC0C5BAA761AEAA4340B9CDAF41BA0D5BC076CF70B9B0AA43409EA4AFD6BF0D5BC0179925A6B0AA4340",-108.21466355000001,39.3334819)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_shed_v(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,over=0.3)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=6
    for i,(h0,h1) in enumerate([(0.45, 3.1), (4.1, 5.65)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'rect')
            s.win(Bk,t,1.05,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'rect')
            s.win(Rt,t,1.05,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,3.7,4.1,mat='trim',off=0.12)
    s.box(CU-W2,CU+W2,CV+D2-0.25,CV+D2+0.05,6.2,7.8,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 5.24m mid; two-story form.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
