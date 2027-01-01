#!/usr/bin/env python3
"""Latuda, Frank, House (09001275), 431 W. Colorado Ave., Trinidad, Colorado.
Evidence: Section 7 read, Photos PDF placeholder (text-only): 1925 two-story Mediterranean Revival tan vitrified brick 53x54ft, complex hipped Imperial Mission red tile roof vestibule front gable, visor tile roofs one-story office/sunparlor/garage, soldier courses, multi-pane casement/double-hung concrete sills, garden wall.
MATCH: score39 dist1m margin18; 217m2 vs 53x54ft 266m2 close.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -89.5deg, W=16.5m D=13.1m centred CU=-0.0 CV=0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="09001275"; NAME='Latuda, Frank, House'; GERS="cdf0ba7d-d018-4a17-a472-383475ff214f"
ANG=-89.5; EAVE=6.6; TOTAL=9.6; W=16.5; D=13.1; CU=-0.0; CV=0.0
WALL=[0.78, 0.64, 0.48, 1]; ROOF=[0.62, 0.36, 0.28, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE='brick'
ANCHOR=(-104.51345085,37.1754485)
FOOTPRINTS=[
 {'gersId': 'cdf0ba7d-d018-4a17-a472-383475ff214f', 'version': 4, 'outline': [[-104.5135238, 37.1753732], [-104.5133763, 37.1753742], [-104.5133779, 37.1755238], [-104.5135254, 37.1755228], [-104.5135238, 37.1753732]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000EEADED92DD205AC0254C07A172964240A8C24428DB205AC0F5C76AA9729642404EBFFA2EDB205AC0B7555A907796424095AAA399DD205AC0E7D9F68777964240EEADED92DD205AC0254C07A172964240",-104.51345085,37.1754485)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,3.6,over=0.4)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=4; SB=4
    for i,(h0,h1) in enumerate([(0.9, 2.75), (4.3, 6.05)]):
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
    s.box(CU-1.8,CU+1.8,CV+D2,CV+D2+1.8,0,3.4,mat='wall')
    s.roof_gable(CU-1.8,CU+1.8,CV+D2,CV+D2+1.8,3.4,5.2,axis='v',over=0.25)
    s.chimney(CU+3,CV,8.0,10.4,0.75)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 5.37m below eave; form-based.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
