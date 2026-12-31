#!/usr/bin/env python3
"""Stewart Ranch Foreman's House (Off UT 35, Woodland).
Evidence: 1919 Stewart Ranch Foreman's House: log house with rear crosswing, dormer with aluminum siding on sides, asphalt shingle roof, aluminum siding in gable ends of house/porch, shed-roof porch canopy over east doorway, exterior stairway on west to gable-end doorway, south facade with central gable/dormer and porch. Photos p.1 viewed (south facade). Section 7 read (description page rotated in scan; continuation + photo used).
MATCH: Top candidate score 37.3, margin 23.5, 189 m2, 2.7 m. Confident.
Frame u at -21 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="85001135"; NAME="Stewart Ranch Foreman's House"; GERS="5c06ce1f-01cc-46ae-a4b9-b4bd7dd1d9ee"
ANG=-21; EAVE=4.6; TOTAL=7.2
WALL=[0.5, 0.38, 0.28, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="stucco"
ANCHOR=(-111.13584056666667, 40.557881216666665)
FOOTPRINTS=[
 {'gersId': '5c06ce1f-01cc-46ae-a4b9-b4bd7dd1d9ee', 'version': 5, 'outline': [[-111.1358455, 40.5578881], [-111.1359036, 40.557905], [-111.1359476, 40.557819], [-111.1358106, 40.5577781], [-111.1357286, 40.557937], [-111.1358075, 40.5579601], [-111.1358455, 40.5578881]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000c3f352b1b1c85bc0ee2994e068474440285a03a5b2c85bc02fa3586e694744400ffe8f5db3c85bc0310bed9c66474440cf5cf11eb1c85bc067f6d44565474440708802c7afc85bc03b1dc87a6a4744404cc3f011b1c85bc088fc8e3c6b474440c3f352b1b1c85bc0ee2994e068474440",-111.13584056666667,40.557881216666665)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,0.5,mat='trim')
    s.walls(U0,U1,V0,V1,0.5,4.6)
    s.roof_gable(U0,U1,V0,V1,4.6,7.2,axis='v',over=0.5)
    s.roof_gable(U0,U1,CV+1,V1,4.6,6.8,axis='u',over=0.45)
    W((U0,V0),(U1,V0),[0.5],1.1,0.5,2.85,'door')
    W((U0,V0),(U1,V0),[0.18,0.82],1.0,1.05,2.9); W((U0,V0),(U1,V0),[0.5],0.9,3.7,5.0)
    W((U1,V0),(U1,V1),[0.35],1.05,0.5,2.8,'door'); W((U1,V0),(U1,V1),[0.65,0.88],0.95,1.05,2.9)
    W((U0,V0),(U0,V1),[0.4,0.75],0.95,1.05,2.9); W((U0,V0),(U0,V1),[0.5],0.85,3.8,5.0)
    W((U0,V1),(U1,V1),[0.3,0.7],0.95,1.05,2.9)
    s.dormer(CU,V0+1.9,'S',4.3,w=1.7,h=1.7,depth=1.8)
    s.roof_shed_u(U1,U1+1.7,CV-2.2,CV+0.6,3.15,2.8,over=0.2)
    for t in (0.1,0.9): s.column(U1+1.5,CV-2.2+2.8*t,0.5,2.85,0.1)
    for i in range(5): s.steps(((U0-1.8,CV-1),(U0-1.8,CV+3)),0.15+i*0.17,w=1.1,top=0.6+i*0.55,n=1)
    s.chimney(CU+2,CV+2,6.0,8.0,0.75,mat='trim')
    for i in range(6): s.band(U0,U1,V0,V1,0.8+i*0.6,0.92+i*0.6,mat='accent',off=0.025)

    # stage-5: south gable/porch, aluminium gable siding, east canopy
    s.walls(CU-2.7,CU+2.7,V0,CV-0.5,0.5,4.6)
    s.roof_gable(CU-2.7,CU+2.7,V0-0.4,CV+0.5,4.6,7.65,axis='v',over=0.4)
    W((CU-2.7,V0),(CU+2.7,V0),[0.5],0.9,4.95,6.35,'arch')
    for i in range(8):
        t=i/7
        s.box(CU-3.0+3.0*t-0.11,CU-3.0+3.0*t+0.11,V0-0.88,V0-0.66,4.55+3.1*t,4.8+3.1*t,mat='trim')
        s.box(CU+3.0-3.0*t-0.11,CU+3.0-3.0*t+0.11,V0-0.88,V0-0.66,4.55+3.1*t,4.8+3.1*t,mat='trim')
    s.cone(CU,V0-0.77,0.15,7.6,8.3,mat='trim',seg=8)
    for i in range(4):
        h=4.85+i*0.55; wdt=2.45-i*0.55
        s.box(CU-wdt,CU+wdt,V0-0.1,V0+0.04,h,h+0.16,mat='accent')
    s.roof_shed_v(CU-3.1,CU+3.1,V0-2.1,V0,2.9,3.45,over=0.2)
    for t in (0.07,0.5,0.93): s.column(CU-3.1+6.2*t,V0-1.88,0.5,2.95,0.11)
    s.box(CU-3.1,CU+3.1,V0-2.1,V0,0.25,0.52,mat='trim')
    s.rail(((CU-2.9,V0-1.88),(CU+2.9,V0-1.88)),0.52,1.4,n=12)
    s.brackets(((U1+1.55,CV-2.2),(U1+1.55,CV+0.6)),2.78,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6/ridge 7.2 m 1.5-story log house; Overture height 3.25 m ML rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
