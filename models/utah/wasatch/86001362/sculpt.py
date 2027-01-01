#!/usr/bin/env python3
"""Coleman, William, House (180 N. Center, Midway).
Evidence: c.1879 William Coleman House, John Watkins: 1.5-story brick cross-wing L-plan, forward projecting gable intersected by side wing, central hall, rear kitchen ell, scroll-cut bargeboards and small dormer on north front of side wing, pedimented heads over all openings, brick painted dark red, cut sandstone quoins, 1920s brick bungalow front porch; pot-rock granary NOT modelled. Photos p.1 viewed (northwest corner). Section 7 read. Front modelled south; orientation inference labelled.
MATCH: Point-in-footprint top candidate score 90.0, 106 m2, margin 60.8. Confident.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="86001362"; NAME='Coleman, William, House'; GERS="d2b36d82-31f4-4856-a8c7-5f01e4f51b2e"
ANG=0; EAVE=4.6; TOTAL=8.2
WALL=[0.6, 0.26, 0.2, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="brick"
ANCHOR=(-111.4719093, 40.5156975)
FOOTPRINTS=[
 {'gersId': 'd2b36d82-31f4-4856-a8c7-5f01e4f51b2e', 'version': 2, 'outline': [[-111.4718382, 40.5156568], [-111.4718355, 40.5157353], [-111.4719804, 40.5157382], [-111.4719831, 40.5156597], [-111.4718382, 40.5156568]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003980d99832de5bc0e2fac10a01424440e065868d32de5bc04672439d03424440989647ed34de5bc0222697b503424440f1b09af834de5bc0beae1523014244403980d99832de5bc0e2fac10a01424440",-111.4719093,40.5156975)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,0.55,mat='trim')
    s.walls(CU-2.6,CU+2.6,V0,CV+1.5,0.55,4.6)
    s.walls(U0,U1,CV+1.5,V1,0.55,4.6)
    s.roof_gable(CU-2.6,CU+2.6,V0,CV+2.5,4.6,8.2,axis='v',over=0.5)
    s.roof_gable(U0,U1,CV+1.5,V1,4.6,7.8,axis='u',over=0.5)
    W((CU-2.6,V0),(CU+2.6,V0),[0.5],1.1,0.55,2.9,'door')
    W((CU-2.6,V0),(CU+2.6,V0),[0.18,0.82],0.95,1.05,2.95,'arch'); W((CU-2.6,V0),(CU+2.6,V0),[0.5],0.9,3.8,5.6,'arch')
    W((U0,CV+1.5),(U1,CV+1.5),[0.14,0.86],1.0,1.05,2.95,'arch'); W((U0,CV+1.5),(U1,CV+1.5),[0.14,0.86],0.9,3.6,4.9)
    W((U0,CV+1.5),(U0,V1),[0.5],0.95,1.05,2.95); W((U1,CV+1.5),(U1,V1),[0.5],0.95,1.05,2.95)
    W((U0,V1),(U1,V1),[0.3,0.7],0.95,1.05,2.95)
    s.dormer(CU-4.2,CV+3.2,'S',4.3,w=1.4,h=1.7,depth=1.5)
    for u,v in [(CU-2.35,V0+0.3),(CU+2.35,V0+0.3),(U0+0.3,V1-0.3),(U1-0.3,V1-0.3)]:
        s.box(u-0.3,u+0.3,v-0.3,v+0.3,0.55,4.6,mat='trim')
    s.roof_shed_v(CU-2.9,CU+2.9,V0-1.9,V0,2.95,3.45,over=0.2)
    for t in (0.08,0.5,0.92): s.column(CU-2.9+5.8*t,V0-1.65,0.55,3.0,0.1)
    s.chimney(CU+3.4,CV+3,6.4,8.6,0.72,mat='wall'); s.chimney(CU-3.4,CV+3,6.4,8.6,0.72,mat='wall')
    s.brackets(((CU-2.6,V0-0.25),(CU+2.6,V0-0.25)),4.45,n=7)
    s.box(CU-3.0,CU+3.0,V0-1.9,V0,0,0.55,mat='trim')
    for u in (CU-2.85,CU+2.85):
        s.box(u-0.32,u+0.32,V0-1.95,V0-1.35,0.55,1.25,mat='trim')
        s.column(u,V0-1.65,1.25,2.98,0.12)
        s.box(u-0.19,u+0.19,V0-1.84,V0-1.46,2.74,2.98,mat='trim')
    s.rail(((CU-2.85,V0-1.65),(CU+2.85,V0-1.65)),0.55,1.42,n=14)

    for i in range(9):
        t=i/8
        s.box(CU-2.85+2.85*t-0.11,CU-2.85+2.85*t+0.11,V0-0.62,V0-0.42,4.55+3.65*t,4.8+3.65*t,mat='trim')
        s.box(CU+2.85-2.85*t-0.11,CU+2.85-2.85*t+0.11,V0-0.62,V0-0.42,4.55+3.65*t,4.8+3.65*t,mat='trim')
    s.cone(CU,V0-0.52,0.16,8.15,8.85,mat='trim',seg=8)
    s.box(CU-0.07,CU+0.07,V0-0.59,V0-0.45,7.55,8.2,mat='trim')

    s.dormer(CU+4.2,CV+3.2,'S',4.3,w=1.4,h=1.7,depth=1.5)
    for t in (0.18,0.82):
        u=CU-2.6+5.2*t; s.box(u-0.66,u+0.66,V0-0.16,V0+0.02,2.97,3.24,mat='trim')
        s.pyramid(u,V0-0.07,0.66,0.12,3.24,3.48)
    s.box(CU-0.72,CU+0.72,V0-0.16,V0+0.02,2.92,3.18,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6/ridge 8.2 m 1.5-story cross-wing Gothic Revival photo proportion.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
