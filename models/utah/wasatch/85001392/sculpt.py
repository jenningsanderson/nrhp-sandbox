#!/usr/bin/env python3
"""Blackley, George, House (421 E. 200 North, Heber City).
Evidence: 1877-78 George Blackley House: 1.5-story frame central-passage Carpenter Gothic, gable roof, rectangular with 1.5-story rear T extension, drop siding, west facade symmetrical with central entrance between pairs of French doors, round-arch openings in pair of projecting second-floor gables over French doors, transom/sidelights, stained-glass-edged French doors, jigsaw bargeboards, south gable three-part projecting bay with second-story door above, decorative hood, porch spanning south side of rear extension. Photos p.1 viewed (southwest corner). Section 7 read.
MATCH: Top candidate score 33.4 (<34), margin 7.0, 181 m2, 6.6 m; <=25 m rule size convergence. Identity held (score below bar).
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="85001392"; NAME='Blackley, George, House'; GERS="292e964f-60dd-41c4-9ca6-4166d0c85734"
ANG=0; EAVE=4.8; TOTAL=8.0
WALL=[0.86, 0.82, 0.74, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.35, 0.4, 0.36, 1]; TEXTURE="clapboard"
ANCHOR=(-111.40607723333333, 40.51052456666667)
FOOTPRINTS=[
 {'gersId': '292e964f-60dd-41c4-9ca6-4166d0c85734', 'version': 2, 'outline': [[-111.4060573, 40.5105345], [-111.406056, 40.5105977], [-111.4061552, 40.510599], [-111.4061586, 40.510442], [-111.4060192, 40.5104402], [-111.4060171, 40.510534], [-111.4060573, 40.5105345]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000055f3c1d7fcd95bc0677dca31594144400e164ed2fcd95bc0d774f3435b4144406c466172fed95bc0662fdb4e5b4144404effa380fed95bc09e40d829564144401463f437fcd95bc027c8be1a564144407987252ffcd95bc07fbf982d5941444055f3c1d7fcd95bc0677dca3159414440",-111.40607723333333,40.51052456666667)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,0.55,mat='trim')
    s.walls(U0,U1,CV-1,V1,0.55,4.8)
    s.walls(CU-3.2,CU+3.2,V0,CV-1,0.55,4.4)
    s.roof_gable(U0,U1,CV-1,V1,4.8,8.0,axis='u',over=0.5)
    s.roof_gable(CU-3.2,CU+3.2,V0,CV+1,4.4,7.2,axis='v',over=0.45)
    W((U0,CV-1),(U0,V1),[0.5],1.2,0.55,2.95,'door')
    W((U0,CV-1),(U0,V1),[0.18,0.82],1.35,0.7,3.0,'door'); W((U0,CV-1),(U0,V1),[0.18,0.82],0.95,3.7,5.2,'arch')
    W((U0,V0),(U1,V0),[0.3,0.7],1.0,1.1,2.95)
    W((U0,V1),(U1,V1),[0.25,0.6,0.88],1.0,1.1,2.95); W((U1,CV-1),(U1,V1),[0.35,0.7],1.0,1.1,2.95)
    for v in (CV+1.2,V1-1.6): s.dormer(U0+1.9,v,'W',4.4,w=1.6,h=1.9,depth=1.7)
    s.box(CU-2.2,CU+2.2,V0-0.7,V0+0.6,0.55,3.5,mat='wall')
    W((CU-2.2,V0-0.7),(CU+2.2,V0-0.7),[0.18,0.5,0.82],0.95,1.0,3.0)
    s.roof_hip(CU-2.5,CU+2.5,V0-0.9,V0+0.8,3.5,4.15,0.8,over=0.2)
    W((CU-3.2,V0),(CU+3.2,V0),[0.5],1.05,3.9,5.9,'door')
    s.roof_shed_v(CU+3.2,U1-0.4,V0+1,CV-1,2.9,3.4,over=0.2)
    for t in (0.1,0.5,0.9): s.column(CU+3.6+(U1-CU-4.0)*t,V0+1.3,0.55,2.95,0.1)
    s.chimney(CU,CV+2,6.6,8.6,0.72,mat='wall')
    s.brackets(((U0-0.25,CV-1),(U0-0.25,V1)),4.6,n=8)

    # stage-5: paired projecting gables, south bay/balcony, rear porch
    for vc in (CV+1.2,V1-1.6):
        s.walls(U0-1.25,U0+1.6,vc-1.35,vc+1.35,0.55,4.55)
        s.roof_gable(U0-1.25,U0+1.9,vc-1.35,vc+1.35,4.55,6.55,axis='u',over=0.3)
        W((U0-1.25,vc-1.35),(U0-1.25,vc+1.35),[0.5],0.95,1.05,3.05,'arch')
        W((U0-1.25,vc-1.35),(U0-1.25,vc+1.35),[0.5],0.8,3.85,5.45,'arch')
        for i in range(7):
            t=i/6
            s.box(U0-1.62,U0-1.4,vc-1.5+1.5*t-0.1,vc-1.5+1.5*t+0.1,4.5+2.05*t,4.74+2.05*t,mat='trim')
            s.box(U0-1.62,U0-1.4,vc+1.5-1.5*t-0.1,vc+1.5-1.5*t+0.1,4.5+2.05*t,4.74+2.05*t,mat='trim')
        s.cone(U0-1.51,vc,0.14,6.5,7.2,mat='trim',seg=8)
    s.rail(((CU-1.7,V0-0.55),(CU+1.7,V0-0.55)),3.62,4.42,n=10)
    s.box(CU-1.9,CU+1.9,V0-0.75,V0+0.3,3.42,3.64,mat='trim')
    for u in (CU-1.7,CU+1.7): s.column(u,V0-0.55,3.64,5.15,0.09)
    s.roof_shed_v(CU+3.2,U1-0.4,CV-2.6,CV-1,2.9,3.4,over=0.2)
    for t in (0.1,0.5,0.9): s.column(CU+3.6+(U1-CU-4.0)*t,CV-2.35,0.55,2.95,0.1)
    s.rail(((CU+3.5,CV-2.35),(U1-0.7,CV-2.35)),0.55,1.42,n=8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.8/ridge 8.0 m 1.5-story Carpenter Gothic; Overture height 4.63 m corroborates eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
