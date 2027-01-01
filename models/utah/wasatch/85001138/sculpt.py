#!/usr/bin/env python3
"""Stewart, Samuel W., Ranch House (Off UT 35, Woodland).
Evidence: c.1913 Samuel W. Stewart Ranch House: one-story log hall-and-parlor house, rectangular, broad side to street, central door flanked by window each side, 2/2 double-hung windows, lean-to addition on south rear replacing open porch, small gable roof over porch, smaller east gable window, exterior horizontal aluminum siding over sawed logs. Photos p.1 viewed (northeast corner). Section 7 read.
MATCH: Top candidate score 33.8 (<34), margin 33.8, 146 m2, 6.2 m; <=25 m rule size convergence. Identity held (score just below bar).
Frame u at -13 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="85001138"; NAME='Stewart, Samuel W., Ranch House'; GERS="9fb93e69-912b-4046-8a6e-c0b5db960b63"
ANG=-13; EAVE=3.4; TOTAL=5.8
WALL=[0.82, 0.8, 0.74, 1]; ROOF=[0.44, 0.4, 0.38, 1]; ACCENT=[0.3, 0.32, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-111.13558920000001, 40.55730306666667)
FOOTPRINTS=[
 {'gersId': '9fb93e69-912b-4046-8a6e-c0b5db960b63', 'version': 5, 'outline': [[-111.1355806, 40.557296], [-111.1354955, 40.5572811], [-111.1354795, 40.5573331], [-111.1356805, 40.5573691], [-111.1357075, 40.55728], [-111.1355916, 40.5572591], [-111.1355806, 40.557296]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000036be405aadc85bc08718af7955474440555051f5abc85bc0e696b1fc54474440d27135b2abc85bc039bde6b0564744401e8d43fdaec85bc08626e4de574744409a94826eafc85bc0815b77f35447444030e76388adc85bc0fff224445447444036be405aadc85bc08718af7955474440",-111.13558920000001,40.55730306666667)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,0.45,mat='trim')
    s.walls(U0,U1,CV-2.8,V1,0.45,3.4)
    s.walls(U0+1,U1-1,V0,CV-2.8,0.45,2.7)
    s.roof_gable(U0,U1,CV-2.8,V1,3.4,5.45,axis='u',over=0.5)
    s.roof_shed_v(U0+1,U1-1,V0,CV-2.6,2.55,3.35,over=0.35)
    W((U0,V1),(U1,V1),[0.5],1.1,0.45,2.65,'door')
    W((U0,V1),(U1,V1),[0.2,0.8],1.0,1.05,2.6)
    W((U1,CV-2.8),(U1,V1),[0.5],0.62,1.95,2.75); W((U0,CV-2.8),(U0,V1),[0.5],0.95,1.05,2.6)
    W((U0+1,V0),(U1-1,V0),[0.3,0.7],0.95,1.0,2.4)
    s.roof_gable(CU-1.8,CU+1.8,V1,V1+1.9,2.95,3.85,axis='v',over=0.2)
    for t in (0.1,0.9): s.column(CU-1.8+3.6*t,V1+1.65,0.45,3.0,0.1)
    s.chimney(CU-3,CV,4.5,6.1,0.7,mat='trim')
    s.steps(((U0,V1),(U1,V1)),0.5,w=1.9,top=0.45,n=3)

    for i in range(7):
        h=0.72+i*0.4
        s.band(U0,U1,CV-2.8,V1,h,h+0.13,mat='trim',off=0.04)
    s.rail(((CU-1.65,V1+1.65),(CU+1.65,V1+1.65)),0.45,1.3,n=8)
    s.box(CU-1.8,CU+1.8,V1,V1+1.9,0.2,0.47,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.4/ridge 6.2 m one-story gable; Overture height 4.30 m roof mean.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
