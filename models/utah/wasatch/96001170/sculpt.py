#!/usr/bin/env python3
"""Clyde, James William, House (312 S. Main St., Heber City).
Evidence: c.1884 James William Clyde House: one-story red brick modified cross-wing, Victorian Eclectic, raised coursed ashlar red sandstone foundation with belt course, rear wooden additions c.1920s, east facade dominated by bay window on gable end with three bowed sashes, bracketed wooden cornice across gable and around brick portion, two windows on south wing, arched hood moldings, covered porch across north wing on two Doric + two engaged columns, sandstone steps, two entryways from porch with transoms. Photos p.1 viewed (east front). Section 7 read.
MATCH: Point-in-footprint top candidate score 90.0, 194 m2, occupant name 'Northland Professional USA'; margin 58. Confident.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="96001170"; NAME='Clyde, James William, House'; GERS="0d548ee1-3c85-4a8f-91b4-be86b173c666"
ANG=0; EAVE=4.3; TOTAL=7.2
WALL=[0.62, 0.3, 0.24, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.9, 0.87, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-111.413938125, 40.503303200000005)
FOOTPRINTS=[
 {'gersId': '0d548ee1-3c85-4a8f-91b4-be86b173c666', 'version': 2, 'outline': [[-111.4138452, 40.5032475], [-111.413843, 40.5033576], [-111.4140315, 40.5033589], [-111.4140328, 40.5032488], [-111.4138452, 40.5032475]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d2e693707cda5bc09a25016a6a4044406dab59677cda5bc0b61897056e404440e200fa7d7fda5bc045d37e106e4044402ade6d837fda5bc029e0e8746a404440d2e693707cda5bc09a25016a6a404440",-111.413938125,40.503303200000005)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,0.65,mat='trim')
    s.walls(U0+2.5,U1,V0,V1,0.65,4.3)
    s.walls(U0,U0+2.5,V0+1.5,V1-1.5,0.65,3.7)
    s.roof_gable(U0+2.5,U1,V0,CV+1,4.3,7.2,axis='u',over=0.5)
    s.roof_gable(U0+2.5,U1,CV+1,V1,4.3,6.8,axis='u',over=0.5)
    s.roof_shed_u(U0,U0+2.7,V0+1.5,V1-1.5,3.55,4.25,over=0.35)
    W((U1,V0),(U1,CV+1),[0.5],1.9,1.1,3.5,'arch')
    W((U1,CV+1),(U1,V1),[0.35],1.1,0.65,3.0,'door'); W((U1,CV+1),(U1,V1),[0.72],1.0,1.15,3.2,'arch')
    W((U0+2.5,V0),(U1,V0),[0.25,0.6,0.88],1.0,1.15,3.2,'arch')
    W((U0+2.5,V1),(U1,V1),[0.3,0.7],1.0,1.15,3.2)
    W((U0,V0+1.5),(U0,V1-1.5),[0.3,0.7],0.95,1.1,3.0)
    s.cyl(U1-0.3,V0+2.8,1.65,0.65,4.3,seg=8); s.cone(U1-0.3,V0+2.8,1.95,4.3,5.7,seg=8)
    s.roof_hip(U1-0.2,U1+2.0,CV+0.8,V1-0.3,3.25,4.05,0.9,over=0.25)
    for t in (0.08,0.5,0.92): s.column(U1+1.7,CV+1.1+(V1-CV-1.7)*t,0.65,3.3,0.13)
    s.box(U1-0.2,U1+2.0,CV+0.8,V1-0.3,0.3,0.67,mat='trim')
    s.band(U0+2.5,U1,V0,V1,4.02,4.35,mat='trim',off=0.1)
    s.brackets(((U1+0.25,V0),(U1+0.25,CV+1)),4.05,n=7)
    s.chimney(CU+2,CV,6.0,8.0,0.75,mat='wall')
    s.steps(((U1,CV+1),(U1,V1)),0.35,w=2.0,top=0.65,n=4)

    # stage-5: bowed bay sashes, cornice, Doric/engaged columns, ashlar
    for (p,q) in [((U1+1.28,V0+2.05),(U1+1.28,V0+3.55)),
                  ((U1+0.95,V0+1.35),(U1+1.3,V0+2.1)),
                  ((U1+1.3,V0+3.5),(U1+0.95,V0+4.25))]:
        W(p,q,[0.5],0.95,1.15,3.45,'arch')
    s.cyl(U1-0.3,V0+2.8,1.78,3.52,3.76,mat='trim',seg=12)
    s.brackets(((U1+0.3,V0),(U1+0.3,V1)),4.05,n=10)
    s.brackets(((U0+2.5,V0-0.3),(U1,V0-0.3)),4.05,n=10)
    s.brackets(((U0+2.5,V1+0.3),(U1,V1+0.3)),4.05,n=10)
    for t in (0.08,0.5,0.92):
        v=CV+1.1+(V1-CV-1.7)*t
        s.cyl(U1+1.7,v,0.2,0.67,1.25,mat='trim',seg=10)
        s.box(U1+1.48,U1+1.92,v-0.22,v+0.22,3.02,3.3,mat='trim')
        s.column(U1+0.12,v,0.67,3.3,0.13)
    s.band(U0+2.5,U1,V0,V1,0.65,1.18,mat='trim',off=0.13)
    s.band(U0+2.5,U1,V0,V1,2.92,3.14,mat='trim',off=0.1)
    for i in range(4):
        h=0.72+i*0.13
        s.band(U0+2.5,U1,V0,V1,h,h+0.05,mat='accent',off=0.15)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.3/ridge 7.2 m one-story cross-wing; Overture height 4.83 m corroborates.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
