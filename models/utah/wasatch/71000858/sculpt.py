#!/usr/bin/env python3
"""Watkins-Coleman House (5 E. Main St., Midway).
Evidence: 1863 Watkins-Coleman House: two stories, partial basement, about 46x47 ft, pot-rock foundation, hand-pressed brick painted red, white sandstone quoins/trim, gables and lean-tos, wood shingles stained green, lacy wood bargeboards on cornice/eaves, east porch enclosed into kitchen, north bathroom addition. Photos p.1 viewed (front, steep cross gables, ivy). Section 7 read.
MATCH: Named top candidate 'Watkins-Coleman House', score 53.2, margin 52.8, 184 m2; name + size convergence. Confident.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="71000858"; NAME='Watkins-Coleman House'; GERS="7e89a8c2-11a0-4793-bad6-61bc4fb10ff4"
ANG=0; EAVE=6.0; TOTAL=9.0
WALL=[0.6, 0.24, 0.2, 1]; ROOF=[0.3, 0.42, 0.34, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="brick"
ANCHOR=(-111.471851, 40.512614925)
FOOTPRINTS=[
 {'gersId': '7e89a8c2-11a0-4793-bad6-61bc4fb10ff4', 'version': 3, 'outline': [[-111.4717665, 40.5126729], [-111.4719286, 40.5126782], [-111.4719355, 40.512557], [-111.4717734, 40.5125516], [-111.4717665, 40.5126729]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004c361e6c31de5bc0d285fd439f41444003c3031434de5bc0a32f73709f4144409294f43034de5bc0fe2ac0779b414440db070f8931de5bc099c1734a9b4144404c361e6c31de5bc0d285fd439f414440",-111.471851,40.512614925)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,0.7,mat='trim')
    s.walls(U0,U1,V0,V1,0.7,6.0)
    s.roof_gable(U0,U1,V0,V1,6.0,9.0,axis='v',over=0.5)
    s.roof_gable(U0,U1,CV-3,CV+3,6.0,8.6,axis='u',over=0.45)
    W((U0,V0),(U1,V0),[0.5],1.15,0.7,3.0,'door')
    W((U0,V0),(U1,V0),[0.2,0.8],1.0,1.2,3.1); W((U0,V0),(U1,V0),[0.2,0.5,0.8],0.95,3.9,5.7)
    W((U0,V1),(U1,V1),[0.25,0.75],1.0,1.2,3.1); W((U0,V1),(U1,V1),[0.25,0.75],0.95,3.9,5.7)
    W((U0,V0),(U0,V1),[0.3,0.7],1.0,1.2,3.1); W((U1,V0),(U1,V1),[0.3,0.7],1.0,1.2,3.1)
    W((U0,V0),(U1,V0),[0.5],0.75,6.6,7.8,'gothic')
    for u in (U0+0.3,U1-0.3):
        for v in (V0+0.3,V1-0.3): s.box(u-0.35,u+0.35,v-0.35,v+0.35,0.7,6.0,mat='trim')
    s.band(U0,U1,V0,V1,5.7,6.05,mat='trim',off=0.1)
    s.roof_shed_v(CU-3.5,CU+3.5,V0-2.5,V0,2.9,3.55,over=0.2)
    for t in (0.06,0.28,0.5,0.72,0.94): s.column(CU-3.5+7.0*t,V0-2.28,0.7,2.95,0.11)
    s.box(CU-3.5,CU+3.5,V0-2.5,V0,0.35,0.72,mat='trim')
    s.rail(((CU-3.3,V0-2.28),(CU+3.3,V0-2.28)),0.72,1.55,n=14)
    s.rail(((CU-3.3,V0-2.28),(CU+3.3,V0-2.28)),2.45,2.88,n=14)
    s.chimney(CU,CV+2,7.4,9.4,0.75,mat='wall'); s.chimney(CU-3,CV-2,7.0,9.0,0.7,mat='wall')
    s.brackets(((U0,V0-0.3),(U1,V0-0.3)),5.75,n=10)

    # stage-5: bargeboards/finials, lean-to, pedimented heads
    for i in range(11):
        t=i/10
        s.box(U0+0.2+(Wd/2-0.2)*t-0.12,U0+0.2+(Wd/2-0.2)*t+0.12,V0-0.62,V0-0.4,5.95+3.05*t,6.22+3.05*t,mat='trim')
        s.box(U1-0.2-(Wd/2-0.2)*t-0.12,U1-0.2-(Wd/2-0.2)*t+0.12,V0-0.62,V0-0.4,5.95+3.05*t,6.22+3.05*t,mat='trim')
    s.cone(CU,V0-0.51,0.17,8.95,9.75,mat='trim',seg=8)
    s.box(CU-0.07,CU+0.07,V0-0.58,V0-0.44,8.25,8.98,mat='trim')
    s.cone(U0+0.2,V0-0.51,0.13,5.75,6.35,mat='trim',seg=8)
    s.cone(U1-0.2,V0-0.51,0.13,5.75,6.35,mat='trim',seg=8)
    s.walls(U0-1.9,U0,CV-3.2,CV+0.8,0.7,3.15)
    s.roof_shed_u(U0-1.9,U0+0.1,CV-3.2,CV+0.8,2.85,3.5,over=0.2)
    W((U0-1.9,CV-3.2),(U0-1.9,CV+0.8),[0.5],0.95,1.1,2.6)
    W((U0-1.9,CV-3.2),(U0,CV-3.2),[0.5],0.9,1.1,2.6)
    for t in (0.2,0.8):
        u=U0+Wd*t; s.box(u-0.68,u+0.68,V0-0.16,V0+0.02,3.12,3.38,mat='trim')
        s.pyramid(u,V0-0.07,0.68,0.12,3.38,3.62)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0/ridge 9.0 m two-story steep-gable proportion; Overture height 4.40 m ML rejected as roof mean.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
