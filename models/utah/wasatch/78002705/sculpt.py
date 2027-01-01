#!/usr/bin/env python3
"""Crook, John, House (188 W. 3rd North, Heber City).
Evidence: 1866/1870 John Crook House: Gothic Revival brick cottage, three steeply-raked dormer gables with bargeboard like end gables, pendants at gable peaks, center gable pointed-arch door, Gothic hood moulds over door/windows, upper 6/6 and lower 2/2 windows, smooth ashlar quoins at four corners of original house, stone addition without quoins. Photos p.1 viewed (east side facing west). Section 7 read.
MATCH: Top candidate score 39.7, margin 11.8, 134 m2, 0.3 m; size convergence. Confident.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="78002705"; NAME='Crook, John, House'; GERS="87e4263e-971f-4377-815e-f42c47b6bea4"
ANG=0; EAVE=5.4; TOTAL=8.6
WALL=[0.62, 0.3, 0.24, 1]; ROOF=[0.36, 0.32, 0.3, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="brick"
ANCHOR=(-111.41663034999999, 40.51190176666667)
FOOTPRINTS=[
 {'gersId': '87e4263e-971f-4377-815e-f42c47b6bea4', 'version': 2, 'outline': [[-111.4165502, 40.5118421], [-111.4165471, 40.5119583], [-111.4166528, 40.5119599], [-111.4166543, 40.5119028], [-111.4166881, 40.5119033], [-111.4166896, 40.5118442], [-111.4165502, 40.5118421]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000001b892bc2a8da5bc0a51bbc0a8441444098ef2ab5a8da5bc038b57dd9874144405b728170aada5bc085aee9e687414440380fcc76aada5bc08c5dec078641444079889004abda5bc0741b1e0c864144405525db0aabda5bc0dad2591c844144401b892bc2a8da5bc0a51bbc0a84414440",-111.41663034999999,40.51190176666667)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,0.5,mat='trim')
    s.walls(U0,U1,V0,V1,0.5,5.4)
    s.roof_gable(U0,U1,V0,V1,5.4,8.6,axis='u',over=0.45)
    W((U1,V0),(U1,V1),[0.5],1.1,0.5,2.9,'gothic')
    W((U1,V0),(U1,V1),[0.18,0.82],0.95,1.1,3.0,'gothic'); W((U1,V0),(U1,V1),[0.18,0.82],0.9,3.8,5.2,'gothic')
    W((U0,V0),(U1,V0),[0.25,0.55,0.85],0.95,1.1,3.0,'gothic'); W((U0,V0),(U1,V0),[0.25,0.55,0.85],0.9,3.8,5.2)
    W((U0,V1),(U1,V1),[0.3,0.7],0.95,1.1,3.0); W((U0,V0),(U0,V1),[0.35,0.7],0.95,1.1,3.0)
    for u in (U0+2.2,CU,U1-2.2): s.dormer(u,V0+1.8,'S',5.0,w=1.5,h=2.2,depth=1.7)
    for u in (U0+0.3,U1-0.3):
        for v in (V0+0.3,V1-0.3): s.box(u-0.32,u+0.32,v-0.32,v+0.32,0.5,5.4,mat='trim')
    s.box(U1-0.12,U1+0.12,CV-0.12,CV+0.12,8.2,9.0,mat='trim')
    s.chimney(CU,CV,7.2,9.2,0.75,mat='wall')
    s.steps(((U1,V0),(U1,V1)),0.5,w=2.0,top=0.5,n=3)

    # stage-5: steep front gable, pendants, hood moulds, stone addition
    s.walls(U1-3.6,U1,CV-3.1,CV+3.1,0.5,5.4)
    s.roof_gable(U1-3.6,U1+0.55,CV-3.1,CV+3.1,5.4,9.35,axis='u',over=0.35)
    for i in range(9):
        t=i/8
        s.box(U1+0.42,U1+0.66,CV-3.35+3.35*t-0.11,CV-3.35+3.35*t+0.11,5.35+4.0*t,5.62+4.0*t,mat='trim')
        s.box(U1+0.42,U1+0.66,CV+3.35-3.35*t-0.11,CV+3.35-3.35*t+0.11,5.35+4.0*t,5.62+4.0*t,mat='trim')
    s.cone(U1+0.54,CV,0.16,9.3,10.05,mat='trim',seg=8)
    s.cone(U1+0.54,CV,0.13,8.35,8.95,mat='trim',seg=8)
    for v in (CV-3.35,CV+3.35): s.cone(U1+0.54,v,0.12,4.85,5.4,mat='trim',seg=8)
    W((U1,CV-3.1),(U1,CV+3.1),[0.5],0.85,6.15,7.85,'gothic')
    for t in (0.18,0.82):
        v=V0+Dp*t; s.box(U1-0.02,U1+0.2,v-0.68,v+0.68,3.02,3.3,mat='trim')
    for t in (0.25,0.55,0.85):
        u=U0+Wd*t; s.box(u-0.68,u+0.68,V0-0.2,V0+0.02,3.02,3.3,mat='trim')
    s.walls(U0-2.3,U0,CV-2.6,CV+2.6,0.5,3.6,mat='trim')
    s.roof_gable(U0-2.3,U0+0.2,CV-2.6,CV+2.6,3.6,5.15,axis='u',over=0.3)
    W((U0-2.3,CV-2.6),(U0-2.3,CV+2.6),[0.5],0.95,1.1,2.9,'gothic')
    W((U0-2.3,CV-2.6),(U0,CV-2.6),[0.5],0.9,1.1,2.9)
    for u in (U0+2.2,CU,U1-2.2): s.cone(u,V0+0.95,0.12,7.15,7.7,mat='trim',seg=8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.4/ridge 8.6 m steep Gothic cottage; Overture height 5.75 m corroborates wall height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
