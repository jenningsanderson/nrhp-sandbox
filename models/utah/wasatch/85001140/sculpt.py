#!/usr/bin/env python3
"""White, Ethelbert and Stewart, William M., Ranch House (Off UT 35, Woodland).
Evidence: Ethelbert White / William M. Stewart Ranch House: log ranch house, west facade in photo with steep gable roof, dark log walls, small windows, moved to present site during ranch operation period. Photos p.1 viewed (west facade). Section 7 read (description page rotated in scan; continuation + photo used, gaps labelled).
MATCH: Top candidate score 26.5 (<34), margin 25.2, 156 m2, 13.5 m; <=25 m rule size convergence. Identity held (score below bar, description scan rotated).
Frame u at -17 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="85001140"; NAME='White, Ethelbert and Stewart, William M., Ranch House'; GERS="4f286b9a-ccbc-4eda-99d5-18553fbf9d42"
ANG=-17; EAVE=3.6; TOTAL=6.6
WALL=[0.46, 0.35, 0.26, 1]; ROOF=[0.44, 0.4, 0.36, 1]; ACCENT=[0.86, 0.83, 0.76, 1]; TEXTURE="stucco"
ANCHOR=(-111.13549975000001, 40.55809855)
FOOTPRINTS=[
 {'gersId': '4f286b9a-ccbc-4eda-99d5-18553fbf9d42', 'version': 4, 'outline': [[-111.1354207, 40.5581689], [-111.1355154, 40.5581903], [-111.1355788, 40.5580282], [-111.1354841, 40.5580068], [-111.1354207, 40.5581689]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e46c95bbaac85bc07892191472474440aec6c848acc85bc0e3b89dc772474440fb01b452adc85bc0759fd2776d47444031a880c5abc85bc00a794ec46c474440e46c95bbaac85bc07892191472474440",-111.13549975000001,40.55809855)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,0.5,mat='trim')
    s.walls(U0,U1,V0,V1,0.5,3.6)
    s.roof_gable(U0,U1,V0,V1,3.6,6.6,axis='v',over=0.55)
    W((U0,V0),(U0,V1),[0.5],1.1,0.5,2.7,'door')
    W((U0,V0),(U0,V1),[0.2,0.8],0.95,1.05,2.55); W((U0,V0),(U0,V1),[0.5],0.8,3.9,5.0)
    W((U0,V0),(U1,V0),[0.3,0.7],0.95,1.05,2.55); W((U0,V1),(U1,V1),[0.3,0.7],0.95,1.05,2.55)
    W((U1,V0),(U1,V1),[0.35,0.7],0.95,1.05,2.55)
    for i in range(7): s.band(U0,U1,V0,V1,0.68+i*0.42,0.88+i*0.42,mat='accent',off=0.045)
    s.chimney(CU,CV+2,5.4,7.3,0.8,mat='trim')
    s.steps(((U0,V0),(U0,V1)),0.5,w=1.9,top=0.5,n=3)

    s.box(U0-0.35,U0+0.35,CV-1.15,CV+1.15,0.22,0.52,mat='trim')
    s.band(U0,U1,V0,V1,3.32,3.62,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6/ridge 6.6 m log house photo proportion; Overture height 3.70 m corroborates eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
