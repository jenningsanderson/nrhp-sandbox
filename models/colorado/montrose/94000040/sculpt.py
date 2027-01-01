#!/usr/bin/env python3
"""Montrose County Courthouse (94000040), 320 S. 1st St., Montrose, Colorado.
Evidence: Section 7 + Photo 1 viewed: Classical Revival courthouse rectangular 65x130ft hipped red tile roof three stories raised basement rock-faced sandstone smooth accents terra cotta cornice, projecting central bay two-story Roman Doric portico entablature dentils semicircular diamond window stepped parapet.
MATCH: score105 point-in+name margin75; 879m2 vs 65x130ft 785m2 close.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 41.3deg, W=41.1m D=22.1m centred CU=-0.01 CV=-5.02 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="94000040"; NAME='Montrose County Courthouse'; GERS="87365843-2ebe-4f49-94f9-c4c9e91635bc"
ANG=41.3; EAVE=12.2; TOTAL=15.0; W=41.1; D=22.1; CU=-0.01; CV=-5.02
WALL=[0.78, 0.68, 0.54, 1]; ROOF=[0.62, 0.38, 0.3, 1]; ACCENT=[0.88, 0.82, 0.7, 1]; TEXTURE='sandstone'
ANCHOR=(-107.8760848875,38.478103974999996)
FOOTPRINTS=[
 {'gersId': '87365843-2ebe-4f49-94f9-c4c9e91635bc', 'version': 2, 'outline': [[-107.8761643, 38.478108], [-107.8762991, 38.4780146], [-107.876139, 38.477873], [-107.8757862, 38.4781173], [-107.875948, 38.4782606], [-107.8760814, 38.4781683], [-107.8760882, 38.4781743], [-107.8761729, 38.4781157], [-107.8761643, 38.478108]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000000E9B6D1313F85AC05DFA97A4323D4340E900D24815F85AC0590119952F3D434002F04FA912F85AC01A5245F12A3D434070D28FE10CF85AC06F939BF2323D4340C83F33880FF85AC090FBB1A4373D43409268B8B711F85AC0F13D6D9E343D434056DA3DD411F85AC0D324C2D0343D43400EC97F3713F85AC0219A2FE5323D43400E9B6D1313F85AC05DFA97A4323D4340",-107.8760848875,38.478103974999996)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,6,over=0.4)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=9; SB=5
    for i,(h0,h1) in enumerate([(0.9, 3.52), (5.07, 7.58), (9.13, 11.65)]):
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
    s.box(CU-7,CU+7,CV+D2,CV+D2+3.4,9.6,10.3,mat='trim')
    for u in (CU-6,CU-3,CU,CU+3,CU+6): s.column(u,CV+D2+2.8,2.2,9.6,0.42)
    s.box(CU-7,CU+7,CV+D2,CV+D2+3.4,1.8,2.2,mat='trim')
    s.steps(F,0.5,w=8.0,top=2.2,n=8)
    s.win(F,0.5,2.6,10.6,12.4,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 9.98m below 3-story eave; form-based.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
