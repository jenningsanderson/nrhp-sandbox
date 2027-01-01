#!/usr/bin/env python3
"""Watkins, John and Margaret, House (22 W. Hundred S, Midway).
Evidence: 1867 John and Margaret Watkins House: one-story three-room house, gable roof, stuccoed masonry walls, three one-room apartments for three wives, indented front porch centered on facade with separate exterior front door per apartment, rear doors per apartment, three massive chimneys on ridge over large open fireplaces. Photos p.1 viewed (southeast corner, three chimneys). Section 7 read.
MATCH: Top candidate score 33.9 (<34), margin 19.2, 126 m2, 6.1 m; <=25 m rule size convergence. Identity held (score just below bar).
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="86001364"; NAME='Watkins, John and Margaret, House'; GERS="709ed2c1-f829-4141-bf74-dba10b358b53"
ANG=0; EAVE=3.5; TOTAL=5.9
WALL=[0.84, 0.8, 0.72, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.32, 0.3, 0.28, 1]; TEXTURE="stucco"
ANCHOR=(-111.47296493333333, 40.510728050000004)
FOOTPRINTS=[
 {'gersId': '709ed2c1-f829-4141-bf74-dba10b358b53', 'version': 5, 'outline': [[-111.4730526, 40.5106751], [-111.4728916, 40.510675], [-111.4728916, 40.5107381], [-111.4729506, 40.510738], [-111.4729506, 40.5107711], [-111.4730526, 40.510771], [-111.4730526, 40.5106751]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000006b92697e46de5bc0d6b03acd5d414440662321db43de5bc041f163cc5d414440662321db43de5bc01c29b6dd5f414440e9e797d244de5bc08869dfdc5f414440e9e797d244de5bc0f81e89f2604144406b92697e46de5bc0635fb2f1604144406b92697e46de5bc0d6b03acd5d414440",-111.47296493333333,40.510728050000004)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,0.45,mat='trim')
    s.walls(U0,U1,V0,V1,0.45,3.5)
    s.roof_gable(U0,U1,V0,V1,3.5,5.9,axis='u',over=0.5)
    W((U0,V0),(U1,V0),[0.18,0.5,0.82],1.05,0.45,2.6,'door')
    W((U0,V0),(U1,V0),[0.34,0.66],0.95,1.05,2.55)
    W((U0,V1),(U1,V1),[0.18,0.5,0.82],1.0,0.45,2.6,'door')
    W((U0,V1),(U1,V1),[0.34,0.66],0.95,1.05,2.55)
    W((U0,V0),(U0,V1),[0.5],0.95,1.05,2.55); W((U1,V0),(U1,V1),[0.5],0.95,1.05,2.55)
    # stage-5: centred recessed porch bay for the three apartments
    s.roof_shed_v(CU-4.7,CU+4.7,V0-1.9,V0,2.95,3.45,over=0.2)
    s.box(CU-4.7,CU+4.7,V0-1.95,V0-1.65,2.78,3.08,mat='trim')
    for u in (CU-4.7,CU+4.7): s.walls(u-0.14,u+0.14,V0-1.9,V0,0.45,2.95,mat='wall')
    for t in (0.05,0.37,0.63,0.95):
        u=CU-4.7+9.4*t; s.column(u,V0-1.65,0.45,2.82,0.13)
        s.box(u-0.2,u+0.2,V0-1.85,V0-1.45,2.58,2.82,mat='trim')
    s.box(CU-4.7,CU+4.7,V0-1.9,V0,0.2,0.47,mat='trim')
    for t in (0.18,0.5,0.82): s.chimney(U0+Wd*t,CV,4.9,7.05,1.28,mat='trim')
    s.steps(((U0,V0),(U1,V0)),0.5,w=4.6,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.5/ridge 5.9 m one-story gable; Overture height 3.33 m corroborates eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
