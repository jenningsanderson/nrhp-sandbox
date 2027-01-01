#!/usr/bin/env python3
"""Holly Gymnasium (07000344), N. Main St., Holly, Colorado.
Evidence: Section7: WPA Modernist Niobrara limestone gym 125x77ft, main gym 83x77 truncated gable, west/east flat extensions 71x21 stepped parapets, ashlar, 6/6 sash sandstone lintels, 6 windows ends 14 sides, west double entry stone steps.
MATCH: score90 point-in; footprint 37.9x27.9 vs text 38.1x23.5.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -0.1deg, W=38.1m D=23.5m centred CU=-2.62 CV=-4.7 (footprint extents); front facade W side.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="07000344"; NAME='Holly Gymnasium'; GERS="ae26e562-358b-4756-b91c-1aade8dfd068"
ANG=-0.1; EAVE=6.8; TOTAL=9.8; W=38.1; D=23.5; CU=-2.62; CV=-4.7
WALL=[0.8, 0.74, 0.62, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.68, 0.6, 0.48, 1]; TEXTURE="stone"
ANCHOR=(-102.122270425,38.0551027875)
FOOTPRINTS=[
 {'gersId': 'ae26e562-358b-4756-b91c-1aade8dfd068', 'version': 4, 'outline': [[-102.1223149, 38.0551865], [-102.122315, 38.0551453], [-102.1225162, 38.0551456], [-102.1225166, 38.0549344], [-102.1220847, 38.0549339], [-102.1220843, 38.0551451], [-102.1221659, 38.0551452], [-102.1221658, 38.0551863], [-102.1223149, 38.0551865]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000011d4df01d48759c02157ea5910074340db334b02d48759c099034e000f074340bc0e304ed78759c05842d2020f074340e58ddd4fd78759c073b6251708074340e375583cd08759c08bf8f31208074340b9f6aa3ad08759c06f84a0fe0e074340ee4bec90d18759c0044477ff0e07434024ec8090d18759c0f8d73c581007434011d4df01d48759c02157ea5910074340",-102.122270425,38.0551027875)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+CU,D2+CV),(-W2+CU,-D2+CV)); Bk=((W2+CU,-D2+CV),(W2+CU,D2+CV)); Lf=((W2+CU,D2+CV),(-W2+CU,D2+CV)); Rt=((-W2+CU,-D2+CV),(W2+CU,-D2+CV))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.4)
    s.box(CU-W2,CU-W2+6.4,CV-D2+1,CV+D2-1,0,5.6,mat='wall')
    s.box(CU+W2-6.4,CU+W2,CV-D2+1,CV+D2-1,0,5.6,mat='wall')
    # STAGE2 openings/features
    s.win(F,0.5,2.4,0.5,3.6,'door')
    for t in (0.16,0.32,0.68,0.84):
        s.win(F,t,1.4,1.6,4.2)
    for seg in (Lf,Rt):
        for i in range(8):
            t=0.09+i*0.117
            s.win(seg,t,1.4,2.2,5.2)
    for t in (0.25,0.5,0.75):
        s.win(Bk,t,1.4,1.6,4.2)
    # STAGE3 materials/refinement
    s.band(CU-W2,CU-W2+6.4,CV-D2+1,CV+D2-1,5.15,5.6,mat='trim',off=0.12)
    s.band(CU+W2-6.4,CU+W2,CV-D2+1,CV+D2-1,5.15,5.6,mat='trim',off=0.12)
    s.steps(F,0.5,w=3.6,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/total 9.8m ridge gym volume; Overture 2.95m artefact.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
