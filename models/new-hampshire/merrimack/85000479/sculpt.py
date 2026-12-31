#!/usr/bin/env python3
"""Old Webster Meeting House (85000479), Off NH 127 on Battle St., Webster.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). Two-story rectangular clapboard meeting house, wood-shingle gable roof, granite-slab foundation; west facade 7 bays, 16/12 sash, center Greek Revival double door with 5-light transom; gable-end sides with end doors and single 12/12 attic window in each gable; east rear 5 bays with elevated center window. Photos viewed: south gable, rear long elevation, north side.
MATCH: Chosen 903afbcf score32.5 dist32.5m area186.5m2 name-sim 1.00 'Old Webster Meeting House' - exact-name convergence with large margin over 1bebed9c (11.1, unnamed 175.4m2); NRHP point offset 32.5m noted, identity confident by name/form 15.8x11.8m.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u width 15.8m at 115.1deg, v depth 11.8m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85000479"; NAME="Old Webster Meeting House"; GERS="903afbcf-88ee-4ca7-8fe0-5ac699fa7b47"
ANG=115.1; EAVE=7.6; TOTAL=10.6; W=15.8; D=11.8
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.35, 0.38, 0.36, 1]; TEXTURE="clapboard"
ANCHOR=(-71.7170562,43.3302497)
FOOTPRINTS=[
 {'gersId': '903afbcf-88ee-4ca7-8fe0-5ac699fa7b47', 'version': 2, 'outline': [[-71.7171641, 43.3302921], [-71.7170811, 43.3301623], [-71.7169483, 43.3302073], [-71.7170313, 43.330337], [-71.7171641, 43.3302921]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000061d74004e6ed51c047d0f30247aa45401a4520a8e4ed51c0a26f1cc242aa45400f5b1f7be2ed51c04233993b44aa454056ed3fd7e3ed51c052d4997b48aa454061d74004e6ed51c047d0f30247aa4540",-71.7170562,43.3302497)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,D2),(-W2,-D2)); Rt=((W2,-D2),(W2,D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # stage 1
    s.walls(-W2,W2,-D2,D2,0,EAVE); s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.35)
    # stage 2
    for i in range(7):
     t=(i+0.5)/7; s.win(F,t,0.95,4.3,6.7)
     if i!=3: s.win(F,t,0.95,1.1,3.5)
    s.win(F,0.5,1.9,0.25,3.1,'door'); s.win(F,0.5,1.9,3.2,3.75)
    for i in range(5):
     t=(i+0.5)/5; s.win(Bk,t,0.95,4.3,6.7)
     if i!=2: s.win(Bk,t,0.95,1.1,3.5)
    s.win(Bk,0.5,0.95,1.9,4.1)
    for seg in (Lf,Rt):
     for t in (0.18,0.38,0.62,0.82): s.win(seg,t,0.95,4.3,6.7); s.win(seg,t,0.95,1.1,3.5)
     s.win(seg,0.5,1.1,0.25,2.7,'door'); s.win(seg,0.5,0.85,8.0,9.5)
    # stage 3
    s.band(-W2,W2,-D2,D2,7.15,7.6,mat='trim',off=0.09); s.band(-W2,W2,-D2,D2,0,0.55,mat='accent',off=0.07)
    s.steps(F,0.5,w=2.4,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 10.6m from nomination form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
