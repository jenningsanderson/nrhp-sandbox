#!/usr/bin/env python3
"""Burgener--Boss Farmstead (102 W. 100 North, Midway).
Evidence: 1880 Burgener-Boss house: 1.5-story frame hall-parlor with original rear ell, three-bay symmetrical south facade, Greek Revival gable pedimented returns/raking cornice/pedimented window heads, dormers on south elevation, red clay tile roof (1948), white drop siding, shutters, pot-rock foundation, 912 sq ft first floor; granary, barn, smokehouse, coop, outhouse are separate farmstead buildings, NOT modelled. Photos pp.1-2 viewed (south front, side). Section 7 read.
MATCH: Top candidate score 21.3 (<34), 218 m2 south of point, 18.7 m, near-tie with 223 m2 north farmstead trace; south trace chosen by south-facing house position, <=25 m rule, footprint likely includes ell/porch/additions. Identity held (farmstead complex, near-tie).
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="94000534"; NAME='Burgener--Boss Farmstead'; GERS="b0fe5b68-d1dd-468b-868e-c51118e81a06"
ANG=0; EAVE=4.5; TOTAL=7.3
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.62, 0.3, 0.24, 1]; ACCENT=[0.36, 0.4, 0.36, 1]; TEXTURE="clapboard"
ANCHOR=(-111.47627812500001, 40.514043799999996)
FOOTPRINTS=[
 {'gersId': 'b0fe5b68-d1dd-468b-868e-c51118e81a06', 'version': 1, 'outline': [[-111.4761546, 40.5139961], [-111.4761526, 40.5140891], [-111.4764016, 40.514092], [-111.4764037, 40.513998], [-111.4761546, 40.5139961]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c2b5245179de5bc0c2e2cb9fca414440f239c14879de5bc073ddefabcd414440c6f0225d7dde5bc04f9143c4cd41444061ccf1657dde5bc0ce1abcafca414440c2b5245179de5bc0c2e2cb9fca414440",-111.47627812500001,40.514043799999996)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(CU-5.2,CU+5.2,V0,CV+1.2,0,0.5,mat='trim')
    s.walls(CU-5.2,CU+5.2,V0,CV+1.2,0.5,4.5)
    s.walls(CU-3.4,CU+3.4,CV+1.2,V1,0.5,3.9)
    s.roof_gable(CU-5.2,CU+5.2,V0,CV+1.2,4.5,7.3,axis='u',over=0.5)
    s.roof_gable(CU-3.4,CU+3.4,CV+0.4,V1,3.9,6.2,axis='v',over=0.45)
    W((CU-5.2,V0),(CU+5.2,V0),[0.5],1.1,0.5,2.85,'door')
    W((CU-5.2,V0),(CU+5.2,V0),[0.18,0.82],1.0,1.05,2.9)
    s.dormer(CU-2.8,V0+1.9,'S',4.2,w=1.3,h=1.5,depth=1.5); s.dormer(CU+2.8,V0+1.9,'S',4.2,w=1.3,h=1.5,depth=1.5)
    W((CU-5.2,V0),(CU-5.2,CV+1.2),[0.4,0.75],0.95,1.05,2.9); W((CU+5.2,V0),(CU+5.2,CV+1.2),[0.4,0.75],0.95,1.05,2.9)
    W((CU-3.4,V1),(CU+3.4,V1),[0.3,0.7],0.95,1.05,2.8)
    s.roof_shed_v(CU-3.6,CU+3.6,V0-1.9,V0,2.95,3.4,over=0.2)
    for t in (0.08,0.5,0.92): s.column(CU-3.6+7.2*t,V0-1.65,0.5,3.0,0.1)
    for t in (0.18,0.82):
        s.box(CU-5.2+10.4*t-0.75,CU-5.2+10.4*t-0.55,V0-0.14,V0+0.02,1.0,2.95,mat='accent')
        s.box(CU-5.2+10.4*t+0.55,CU-5.2+10.4*t+0.75,V0-0.14,V0+0.02,1.0,2.95,mat='accent')
    s.band(CU-5.2,CU+5.2,V0,CV+1.2,4.22,4.52,mat='trim',off=0.09)
    s.steps(((CU-5.2,V0),(CU+5.2,V0)),0.5,w=2.0,top=0.5,n=3)

    # stage-5: returns, raking cornice, heads, foundation, ell
    for u in (CU-5.2,CU+5.2):
        s.box(u-0.16,u+0.16,V0-0.2,V0+1.5,4.22,4.58,mat='trim')
        s.box(u-0.16,u+0.16,CV-0.3,CV+1.35,4.22,4.58,mat='trim')
        for i in range(8):
            t=i/7; v=V0+(CV+1.2-V0)/2*t
            s.box(u-0.14,u+0.14,v-0.12,v+0.12,4.45+2.85*t,4.72+2.85*t,mat='trim')
            v2=CV+1.2-(CV+1.2-V0)/2*t
            s.box(u-0.14,u+0.14,v2-0.12,v2+0.12,4.45+2.85*t,4.72+2.85*t,mat='trim')
    for t in (0.18,0.82):
        u=CU-5.2+10.4*t
        s.box(u-0.7,u+0.7,V0-0.18,V0+0.02,2.92,3.2,mat='trim')
        s.pyramid(u,V0-0.08,0.7,0.13,3.2,3.46)
    s.band(CU-5.2,CU+5.2,V0,CV+1.2,0.5,1.0,mat='trim',off=0.1)
    s.band(CU-3.4,CU+3.4,CV+1.2,V1,3.62,3.92,mat='trim',off=0.09)
    s.chimney(CU,CV+3.2,5.4,7.1,0.72,mat='wall')
    W((CU-3.4,CV+1.2),(CU-3.4,V1),[0.5],0.95,1.05,2.8)
    W((CU+3.4,CV+1.2),(CU+3.4,V1),[0.5],0.95,1.05,2.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.5/ridge 7.3 m 1.5-story hall-parlor, 8 ft + 7\'6" ceilings per Section 7.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
