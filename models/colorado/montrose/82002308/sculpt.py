#!/usr/bin/env python3
"""Denver and Rio Grande Depot (82002308), 20 N. Rio Grande Ave., Montrose, Colorado.
Evidence: Nomination + Photo 1 viewed: Mission depot one story arched arcades three sides east 9 bays west 11, concrete wainscot stucco walls stepped/curvilinear parapets brick string, terra cotta tile gable/hip roof two chimneys half-round parapet windows.
MATCH: score90 point-in name museum margin71; 607m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -63.4deg, W=41.0m D=16.6m centred CU=-4.46 CV=-1.52 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82002308"; NAME='Denver and Rio Grande Depot'; GERS="30141ce7-3cde-47fa-8279-be8ea730c93c"
ANG=-63.4; EAVE=4.8; TOTAL=7.6; W=41.0; D=16.6; CU=-4.46; CV=-1.52
WALL=[0.84, 0.76, 0.64, 1]; ROOF=[0.62, 0.42, 0.34, 1]; ACCENT=[0.62, 0.4, 0.32, 1]; TEXTURE='stucco'
ANCHOR=(-107.8799101090909,38.47804410909091)
FOOTPRINTS=[
 {'gersId': '30141ce7-3cde-47fa-8279-be8ea730c93c', 'version': 3, 'outline': [[-107.880004, 38.4782537], [-107.8801393, 38.4782059], [-107.8799482, 38.4779053], [-107.8799119, 38.4779177], [-107.8798951, 38.4778893], [-107.8797934, 38.4779281], [-107.8798128, 38.4779593], [-107.879781, 38.4779704], [-107.8798653, 38.4781082], [-107.8799093, 38.4781802], [-107.8799509, 38.4781671], [-107.880004, 38.4782537]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000C00000059164CFC51F85AC07358D06A373D4340285BC93354F85AC08BA0D6D9353D4340244B411251F85AC0E40A39002C3D43401E77007A50F85AC0FBD63D682C3D4340489A893350F85AC0DE4D017A2B3D4340250FFA884EF85AC072AB7BBF2C3D43408AA658DA4EF85AC0D72835C52D3D434019A9F7544EF85AC05F3A52222E3D4340A8188CB64FF85AC0877945A6323D43408FBC186F50F85AC0204C4002353D43407D65941D51F85AC0F7425C94343D434059164CFC51F85AC07358D06A373D4340",-107.8799101090909,38.47804410909091)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,6,over=0.4)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=9; SB=3
    for i,(h0,h1) in enumerate([(0.9, 4.25)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'arch')
            s.win(Bk,t,1.05,h0,h1,'arch')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'arch')
            s.win(Rt,t,1.05,h0,h1,'arch')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.box(CU-W2,CU+W2,CV+D2,CV+D2+2.4,3.6,3.85,mat='roof')
    for u in range(-18,19,6): s.column(CU+u,CV+D2+2.1,0.5,3.6,0.22)
    s.chimney(CU-6,CV,6.8,9.4,0.85); s.chimney(CU+6,CV,6.8,9.4,0.85)
    s.box(CU-3,CU+3,CV+D2-0.3,CV+D2+0.4,4.8,6.8,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 5.72m mid-roof; form eave/total.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
