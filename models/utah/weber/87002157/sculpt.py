#!/usr/bin/env python3
"""Avelan Apartments (449 Twenty-seventh St., Ogden).
Evidence: 1921 Avelan: unusually long rectangular 3-story brick flat roof, narrow end facing 27th St, central corridor 60 units, iron-oxide/painted brick, flat deep wood cornice, raised brick around flat-arched casements, dark brick wainscot base, leaded glass facade, ornamental metal entrance canopy. Photo p.1: narrow north facade, long east side dense bays, canopy.
MATCH: Shared erroneous NRHP point with La Frantz; top candidates are small commercial traces rejected by size/form. Reassigned to western of twin 24x75 m long narrow-end apartment traces (1512 m2, h8.73, 26 m from point) by address order 449<461 + 60-unit long plan convergence; identity_held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm. Gaps/inference
labelled in README. Panelized walls, dark accent openings."""
import math, sys
from pathlib import Path
REF="87002157"; NAME='Avelan Apartments'; GERS="0aee0ba6-18c1-4816-8ae5-f75035e31e1a"
ANG=0; EAVE=10.8; TOTAL=12.3
WALL=[0.72, 0.52, 0.4, 1]; ROOF=[0.28, 0.25, 0.24, 1]; ACCENT=[0.11,0.13,0.16,1]; TEXTURE="brick"
ANCHOR=(-111.9689853,41.2159538)
FOOTPRINTS=[
 {'gersId': '0aee0ba6-18c1-4816-8ae5-f75035e31e1a', 'version': 4, 'outline': [[-111.9690993, 41.2162865], [-111.9691163, 41.2156247], [-111.9688713, 41.2156211], [-111.9688543, 41.2162829], [-111.9690993, 41.2162865]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e50412b905fe5bc07d08aa46af9b444050a15f0006fe5bc0db5a1597999b44401de2c4fc01fe5bc0ed69e278999b4440b24577b501fe5bc08f177728af9b4440e50412b905fe5bc07d08aa46af9b4440",-111.9689853,41.2159538)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def rows(s,seg,n,w,h0,h1,kind="rect"):
    for i in range(n): s.win(seg,(i+0.5)/n,w,h0,h1,kind)
def block(s,u0,u1,v0,v1,h,mat="wall"):
    s.walls(u0,u1,v0,v1,0,h,mat=mat)
    s.box(u0,u1,v0,v1,h-0.28,h,mat="roof")  # flat roof, flat
def massing(s):
     block(s,U0+0.7,U1-0.7,V0+0.7,V1-0.7,10.8)
def openings(s):
     rows(s,((U0+1.6,V1-0.7),(U1-1.6,V1-0.7)),5,1.6,1.7,3.5999999999999996)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),14,1.15,1.7,3.5)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),13,1.15,1.7,3.5)
     rows(s,((U0+0.7,V1-1.8),(U0+0.7,V0+1.8)),13,1.15,1.7,3.5)
     rows(s,((U0+1.6,V1-0.7),(U1-1.6,V1-0.7)),5,1.6,5.0,6.9)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),14,1.15,5.0,6.8)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),13,1.15,5.0,6.8)
     rows(s,((U0+0.7,V1-1.8),(U0+0.7,V0+1.8)),13,1.15,5.0,6.8)
     rows(s,((U0+1.6,V1-0.7),(U1-1.6,V1-0.7)),5,1.6,8.3,10.200000000000001)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),14,1.15,8.3,10.100000000000001)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),13,1.15,8.3,10.100000000000001)
     rows(s,((U0+0.7,V1-1.8),(U0+0.7,V0+1.8)),13,1.15,8.3,10.100000000000001)
     s.win(((U0+1.6,V1-0.7),(U1-1.6,V1-0.7)),0.5,1.7,0.25,3.1,'door')
     s.box(CU-1.8,CU+1.8,min(V1-0.7,V1-0.7+1*1.7),max(V1-0.7,V1-0.7+1*1.7),3.25,3.5,mat='roof')
def refine(s):
     s.box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,10.8,11.350000000000001,mat='roof')  # deep overhanging cornice, flat roof flat
     s.band(U0+0.6,U1-0.6,V0+0.6,V1-0.6,10.25,10.8,mat='trim',off=0.13)
     s.band(U0+0.6,U1-0.6,V0+0.6,V1-0.6,0.15,1.5,mat='accent',off=0.06)  # dark brick base band
     s.chimney(CU+Wd*0.28,CV+Dp*0.2,10.4,12.3,w=0.75)  # seated on flat roof
def stage5(s):
    # Avelan: narrow north facade expressed - canopy, wainscot, leaded glass
    for i in range(6):
        u=U0+Wd*i/5; s.box(u-0.36,u+0.36,V1-1.05,V1-0.40,0,10.8,mat='wall')  # raised-brick piers between bays
    for i in range(5):
        u=U0+1.6+(Wd-3.2)*(i+0.5)/5
        for b in (1.7,5.0,8.3):
            for du in (-0.45,0,0.45): s.box(u+du-0.06,u+du+0.06,V1-0.84,V1-0.60,b,b+1.9,mat='trim')  # leaded-glass mullions
            s.box(u-0.85,u+0.85,V1-0.84,V1-0.60,b+0.92,b+1.04,mat='trim')
    s.seg((U0+0.9,V1-0.62),(U1-0.9,V1-0.62),0.12,1.55,mat='accent',off=0.09)  # dark-brick wainscot, north
    s.seg((U0+0.9,V1-0.62),(U1-0.9,V1-0.62),1.55,1.82,mat='trim',off=0.10)
    s.roof_shed_v(CU-2.7,CU+2.7,V1-0.7,V1+2.0,4.05,3.45,over=0.2,mat='roof')  # ornamental metal entrance canopy
    for u in (CU-2.35,CU+2.35):
        s.column(u,V1+1.65,0,3.5,r=0.10,mat='accent'); s.box(u-0.14,u+0.14,V1+0.9,V1+1.7,2.75,3.55,mat='accent')
    s.win(((CU-1.05,V1-0.7),(CU+1.05,V1-0.7)),0.5,1.7,0.2,3.3,'door')
    s.steps(((CU-1.4,V1+0.15),(CU+1.4,V1+0.15)),0.5,w=2.6,top=0.5,n=3)
    s.brackets(((U0+1.4,V1-0.25),(U1-1.4,V1-0.25)),10.75,n=12)  # deep wood cornice brackets

def build():
    if not getattr(Builder,'_ut16_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut16_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    massing(s); openings(s); refine(s); stage5(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'3 stories + raised basement eave 10.8, cornice 11.350000000000001, chimney 12.3; flat roof flat.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
