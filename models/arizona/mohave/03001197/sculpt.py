#!/usr/bin/env python3
"""Schoolhouse at Truxton Canyon Training School (03001197), AZ 66, Valentine.
Evidence: 1903 Colonial Revival schoolhouse, brick & structural clay tile on granite foundation, stamped-metal/shingle roof; originally 1.5 stories with rear auditorium, front given second story 1924, new rear auditorium 1927-28; front entry double doors with fanlight+sidelights, hipped half-story dormer centred above entry, segmental arches over door/windows, 2/2 double-hung singly placed, five closely spaced side windows lighting classrooms, eight steps to entry ~5ft above grade. Photos 1-3 viewed (campus views).
MATCH: Point-in-footprint score90 dist0 area670.5m2, margin 90 over next; long plan = front block + rear auditorium. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 21.4m at 64.6deg, v depth 38.8m, front facade at +v unless noted in stage-3 comments.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="03001197"; NAME="Schoolhouse at Truxton Canyon Training School"; GERS="7878aa34-5bcc-4c69-b794-47ef9d4281f0"
ANG=64.6; EAVE=7.6; TOTAL=10.2; W=21.4; D=38.8
WALL=[0.52, 0.27, 0.21, 1]; ROOF=[0.35, 0.36, 0.38, 1]; ACCENT=[0.85, 0.83, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-113.66090588,35.38668289)
FOOTPRINTS=[
 {'gersId': '7878aa34-5bcc-4c69-b794-47ef9d4281f0', 'version': 1, 'outline': [[-113.6609975, 35.3866602], [-113.6608615, 35.386608], [-113.660881, 35.3865744], [-113.6607662, 35.3865304], [-113.6606689, 35.386699], [-113.6607836, 35.386743], [-113.6608086, 35.3866997], [-113.6609446, 35.3867518], [-113.6609229, 35.3867894], [-113.6610599, 35.386842], [-113.6611564, 35.3866747], [-113.6610194, 35.3866221], [-113.6609975, 35.3866602]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000374f75c84d6a5cc019d5d8147eb14140df6b088e4b6a5cc09d2ff65e7cb141400f63d2df4b6a5cc044bc1a457bb1414057d350fe496a5cc0747401d479b14140ffbe3566486a5cc0ad32535a7fb14140ecee4b474a6a5cc07d7a6ccb80b14140987a27b04a6a5cc0bf6f32607fb14140f05d94ea4c6a5cc0a6553e1581b141405c2b908f4c6a5cc040b8a75082b141409ccc2ece4e6a5cc0105ce50984b14140a1e2ee62506a5cc066587b8e7eb14140614150244e6a5cc096b43dd57cb14140374f75c84d6a5cc019d5d8147eb14140",-113.66090588,35.38668289)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,-D2+15,0,EAVE); s.roof_gable(-W2,W2,-D2,-D2+15,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(-W2+1.5,W2-1.5,-D2+15,D2,0,5.6); s.roof_gable(-W2+1.5,W2-1.5,-D2+15,D2,5.6,8.2,axis='v',over=0.35)
    # Stage 2: openings/features (on modelled walls)
    s.win(F,0.2,1.0,1.2,3.0,'rect')
    s.win(F,0.4,1.0,1.2,3.0,'rect')
    s.win(F,0.6,1.0,1.2,3.0,'rect')
    s.win(F,0.8,1.0,1.2,3.0,'rect')
    s.win(F,0.2,1.0,4.4,6.4,'rect')
    s.win(F,0.4,1.0,4.4,6.4,'rect')
    s.win(F,0.6,1.0,4.4,6.4,'rect')
    s.win(F,0.8,1.0,4.4,6.4,'rect')
    s.win(F,0.5,1.15,0.25,2.45,'door')
    s.win(Lf,0.17,1.0,1.2,3.0,'rect')
    s.win(Lf,0.33,1.0,1.2,3.0,'rect')
    s.win(Lf,0.5,1.0,1.2,3.0,'rect')
    s.win(Lf,0.67,1.0,1.2,3.0,'rect')
    s.win(Lf,0.83,1.0,1.2,3.0,'rect')
    s.win(Lf,0.17,1.0,4.4,6.4,'rect')
    s.win(Lf,0.33,1.0,4.4,6.4,'rect')
    s.win(Lf,0.5,1.0,4.4,6.4,'rect')
    s.win(Lf,0.67,1.0,4.4,6.4,'rect')
    s.win(Lf,0.83,1.0,4.4,6.4,'rect')
    s.win(Rt,0.17,1.0,1.2,3.0,'rect')
    s.win(Rt,0.33,1.0,1.2,3.0,'rect')
    s.win(Rt,0.5,1.0,1.2,3.0,'rect')
    s.win(Rt,0.67,1.0,1.2,3.0,'rect')
    s.win(Rt,0.83,1.0,1.2,3.0,'rect')
    s.win(Rt,0.17,1.0,4.4,6.4,'rect')
    s.win(Rt,0.33,1.0,4.4,6.4,'rect')
    s.win(Rt,0.5,1.0,4.4,6.4,'rect')
    s.win(Rt,0.67,1.0,4.4,6.4,'rect')
    s.win(Rt,0.83,1.0,4.4,6.4,'rect')
    s.win(Bk,0.33,1.0,1.2,3.0,'rect')
    s.win(Bk,0.67,1.0,1.2,3.0,'rect')
    s.win(Bk,0.33,1.0,4.4,6.4,'rect')
    s.win(Bk,0.67,1.0,4.4,6.4,'rect')
    # Stage 3: materials/refinement + documented features
    s.dormer(0,-D2+0.4,'S',7.6,w=1.6,h=1.4,depth=1.6)  # hipped dormer above front entry (front=-v end)
    s.win(Bk,0.5,1.7,0.9,3.4,'door'); s.win(Bk,0.5,1.5,3.55,4.15,'arch')  # fanlight
    s.steps(Bk,0.5,w=2.6,top=0.9,n=5)
    s.band(-W2,W2,-D2,D2,7.25,7.6,mat='trim',off=0.08)
    # Stage 5 fix: phased front block vs rear auditorium; entry hierarchy
    s.box(-W2-0.25,W2+0.25,-D2+14.7,-D2+15.3,0,7.9,mat='wall')  # transverse junction wall/collar
    s.band(-W2,W2,-D2,-D2+15,0,1.0,mat='accent',off=0.1)  # granite foundation, front block
    for sx in (-1,1): s.box(sx*1.55-0.28,sx*1.55+0.28,-D2-0.35,-D2+0.05,0.9,4.5,mat='trim')  # entry pilasters
    s.box(-1.95,1.95,-D2-0.4,-D2+0.05,4.35,4.75,mat='trim')  # entry entablature under fanlight
    for t in (0.22,0.38,0.62,0.78): s.win(Bk,t,1.15,1.15,3.25,'arch')  # segmental arches, front
    for t in (0.25,0.5,0.75): s.win(Bk,t,1.15,4.7,6.8,'arch')
    for seg in (Lf,Rt):
        for i in range(5): s.win(seg,0.58+i*0.09,0.95,1.5,3.6,'arch')  # five classroom windows, rear auditorium sides
    s.steps(Bk,0.5,w=3.4,top=1.05,n=6)  # raised entry, eight-step hierarchy
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 10.2m from nomination form stories + photo proportion; Overture height None not relied on.",photo_credit="NRHP nomination Photos PDF / inventory form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
