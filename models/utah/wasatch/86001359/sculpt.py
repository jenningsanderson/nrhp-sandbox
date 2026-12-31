#!/usr/bin/env python3
"""Bonner, George, Sr., House (103 E. Main, Midway).
Evidence: c.1876 George Bonner Sr. House, John Watkins: 1.5-story brick Gothic Revival cross-wing variant with bedroom/kitchen wings either side of central parlor, rear kitchen ell, white sandstone quoins against deep red brick, scroll-cut bargeboards/finials on principal gables, wall dormers and balconied porches on front of both side wings, ridge cresting, diagonally placed chimney pots, pedimented window heads, bay window on principal wing. Photos p.1 viewed (south facade, three gables). Section 7 read.
MATCH: Top candidate score 23.0 (<34), margin 12.3, 156 m2, 17.0 m; <=25 m rule size convergence. Identity held (score below bar).
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="86001359"; NAME='Bonner, George, Sr., House'; GERS="24c64194-641c-469a-8c8a-c367b7776a79"
ANG=0; EAVE=4.6; TOTAL=8.2
WALL=[0.6, 0.26, 0.2, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="brick"
ANCHOR=(-111.469851675, 40.512506075)
FOOTPRINTS=[
 {'gersId': '24c64194-641c-469a-8c8a-c367b7776a79', 'version': 2, 'outline': [[-111.4697687, 40.5125563], [-111.4699358, 40.5125553], [-111.4699347, 40.5124558], [-111.4697675, 40.5124569], [-111.4697687, 40.5125563]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000cecbbcb010de5bc0ecede0719b4144400e0e9b6d13de5bc01c727d699b4144405bf0fd6813de5bc0a0d2d22698414440514eb4ab10de5bc0050e0d3098414440cecbbcb010de5bc0ecede0719b414440",-111.469851675,40.512506075)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,0.55,mat='trim')
    # stage-5: three-gable front
    s.walls(CU-2.6,CU+2.6,V0,CV+1.5,0.55,4.6)
    s.walls(U0,CU-2.6,V0+0.7,CV+1.5,0.55,4.6)
    s.walls(CU+2.6,U1,V0+0.7,CV+1.5,0.55,4.6)
    s.walls(U0,U1,CV+1.5,V1,0.55,4.6)
    s.roof_gable(CU-2.6,CU+2.6,V0,CV+2.5,4.6,8.2,axis='v',over=0.5)
    s.roof_gable(U0,CU-2.6,V0+0.7,CV+2.2,4.6,7.55,axis='v',over=0.45)
    s.roof_gable(CU+2.6,U1,V0+0.7,CV+2.2,4.6,7.55,axis='v',over=0.45)
    s.roof_gable(U0,U1,CV+1.5,V1,4.6,7.8,axis='u',over=0.5)
    W((CU-2.6,V0),(CU+2.6,V0),[0.5],1.1,0.55,2.9,'door')
    W((CU-2.6,V0),(CU+2.6,V0),[0.18,0.82],0.95,1.05,2.95,'arch'); W((CU-2.6,V0),(CU+2.6,V0),[0.5],0.9,3.8,5.6,'arch')
    W((U0,V0+0.7),(CU-2.6,V0+0.7),[0.5],1.0,1.05,2.95,'arch'); W((CU+2.6,V0+0.7),(U1,V0+0.7),[0.5],1.0,1.05,2.95,'arch')
    W((U0,CV+1.5),(U0,V1),[0.5],0.95,1.05,2.95); W((U1,CV+1.5),(U1,V1),[0.5],0.95,1.05,2.95)
    W((U0,V1),(U1,V1),[0.3,0.7],0.95,1.05,2.95)
    s.dormer(CU-4.2,CV+3.2,'S',4.3,w=1.4,h=1.7,depth=1.5)
    for u,v in [(CU-2.35,V0+0.3),(CU+2.35,V0+0.3),(U0+0.3,V1-0.3),(U1-0.3,V1-0.3)]:
        s.box(u-0.3,u+0.3,v-0.3,v+0.3,0.55,4.6,mat='trim')
    s.roof_shed_v(CU-2.9,CU+2.9,V0-1.9,V0,2.95,3.45,over=0.2)
    for t in (0.08,0.5,0.92): s.column(CU-2.9+5.8*t,V0-1.65,0.55,3.0,0.1)
    s.chimney(CU+3.4,CV+3,6.4,8.6,0.72,mat='wall'); s.chimney(CU-3.4,CV+3,6.4,8.6,0.72,mat='wall')
    s.brackets(((CU-2.6,V0-0.25),(CU+2.6,V0-0.25)),4.45,n=7)
    # balconied wall dormers on both side wings
    for wc in ((U0+CU-2.6)/2,(CU+2.6+U1)/2):
        s.dormer(wc,V0+1.55,'S',4.35,w=1.55,h=1.75,depth=1.6)
        s.box(wc-1.25,wc+1.25,V0-0.15,V0+0.95,3.32,3.54,mat='trim')
        s.rail(((wc-1.15,V0-0.05),(wc+1.15,V0-0.05)),3.54,4.34,n=8)
        for u in (wc-1.1,wc+1.1): s.column(u,V0-0.05,0.55,3.34,0.1)
        s.cone(wc,V0+0.95,0.14,6.95,7.65,mat='trim',seg=8)
    # bay on east wing, clear of central porch
    s.box(U1,U1+1.1,CV+2.2,V1-0.8,0.9,3.4,mat='wall')
    W((U1+1.1,CV+2.2),(U1+1.1,V1-0.8),[0.25,0.5,0.75],0.78,1.15,3.0,'arch')
    s.roof_hip(U1-0.15,U1+1.4,CV+1.95,V1-0.55,3.4,4.2,0.72,over=0.2)
    s.brackets(((U1+0.95,CV+2.2),(U1+0.95,V1-0.8)),0.95,n=5)
    for i in range(9):
        s.box(CU-0.07,CU+0.07,V0+0.5+i*0.62,V0+0.72+i*0.62,8.18,8.52,mat='trim')
    s.cone(CU,V0-0.5,0.16,8.15,8.9,mat='trim',seg=8)

    for cx in (CU+3.4,CU-3.4):
        for du,dv in ((-0.22,-0.22),(0.22,0.22)):
            s.cyl(cx+du,CV+3+dv,0.13,8.55,9.15,mat='trim',seg=8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6/ridge 8.2 m 1.5-story cross-wing Gothic Revival photo proportion.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
