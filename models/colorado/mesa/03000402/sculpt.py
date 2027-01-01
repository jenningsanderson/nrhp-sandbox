#!/usr/bin/env python3
"""Crissey, Herbert and Edith, House (03000402), 218 W. 1st St., Palisade, Colorado.
Evidence: Section 7 + Photo 1 viewed: Classic Cottage weatherboard asphalt hip roof dormers, cobblestone chimneys concrete caps diamond-pane upper sash, one-story north extension half-hip triple casements, porch.
MATCH: score34 dist6m margin8; 268m2 oversize incl extension flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -0.8deg, W=13.8m D=22.5m centred CU=0.0 CV=-3.35 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="03000402"; NAME='Crissey, Herbert and Edith, House'; GERS="dc2f34b2-248c-4fca-8fc2-d4c5a6d789b0"
ANG=-0.8; EAVE=3.8; TOTAL=6.8; W=13.8; D=22.5; CU=0.0; CV=-3.35
WALL=[0.88, 0.82, 0.7, 1]; ROOF=[0.46, 0.42, 0.38, 1]; ACCENT=[0.62, 0.56, 0.5, 1]; TEXTURE='weatherboard'
ANCHOR=(-108.352523015,39.112465900000004)
FOOTPRINTS=[
 {'gersId': 'dc2f34b2-248c-4fca-8fc2-d4c5a6d789b0', 'version': 2, 'outline': [[-108.352595, 39.1124156], [-108.3525965, 39.1123347], [-108.3524535, 39.1123332], [-108.3524521, 39.1124122], [-108.3524441, 39.1124121], [-108.3524436, 39.112443], [-108.3524503, 39.112443], [-108.3524492, 39.1125079], [-108.352463, 39.112508], [-108.3524627, 39.1125231], [-108.3525057, 39.1125236], [-108.3525055, 39.112537], [-108.3525386, 39.1125374], [-108.3525389, 39.1125227], [-108.352583, 39.1125232], [-108.3525833, 39.1125078], [-108.3525938, 39.1125079], [-108.3525948, 39.1124549], [-108.352603, 39.112455], [-108.3526037, 39.1124157], [-108.352595, 39.1124156]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000015000000EB6E9EEA90165BC0B5C766A2638E4340C80BE9F090165BC05D5AC3FB608E434016F71F998E165BC0A5202EEF608E434004BA40938E165BC0F155E185638E4340C3CAB2718E165BC05C960A85638E4340CFEB996F8E165BC002D53F88648E4340C9FDB38B8E165BC002D53F88648E434016E016878E165BC05485ABA8668E43403483F8C08E165BC0E94482A9668E4340D563B6BF8E165BC0B3452D28678E4340D44911748F165BC09C035F2C678E4340408A3A738F165BC0844BC79C678E4340F8640FFE8F165BC0D74922A0678E4340578451FF8F165BC06047D224678E4340098849B890165BC048050429678E434069A78BB990165BC0C0C5D4A7668E43406EF195E590165BC05485ABA8668E434057AFC7E990165BC032E312EC648E43402D5E2C0C91165BC0C6A2E9EC648E4340B6FC1B0F91165BC04A873DA3638E4340EB6E9EEA90165BC0B5C766A2638E4340",-108.352523015,39.112465900000004)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,3.4,over=0.4)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=4
    for i,(h0,h1) in enumerate([(0.9, 3.25)]):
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
    s.dormer(CU,CV+D2-2.4,'S',4.3,w=2.6,h=1.4,depth=1.7)
    s.chimney(CU+W2-1.6,CV,5.2,7.8,0.8,mat='accent'); s.chimney(CU-W2+1.6,CV,5.2,7.8,0.8,mat='accent')
    s.box(CU-W2,CU+W2,CV+D2,CV+D2+2.2,2.9,3.15,mat='roof')
    for u in (CU-W2+0.6,CU+W2-0.6): s.column(u,CV+D2+1.9,0.5,2.9,0.13)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 6.27m ~ridge; form eave/total.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
