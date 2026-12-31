#!/usr/bin/env python3
"""Helms Apartments (2248--2250 Jefferson Ave., Ogden).
Evidence: 1919 Helms: 2.5-story brick, smallest/most interesting, French-doored central entrance with sidelights under bracketed hip-roof canopy, three tall thin Roman-arched windows above (72 panes, brick keystones), Chicago windows flat arches, 3-color brick, deep overhanging wood cornice on paired large brackets, undulating geometric parapet, ornamental attic vents, garages behind (not modelled). Photo p.1: west facade, triple arched windows, canopy, brackets.
MATCH: Nearest 7 m score 33 (<34 assumptive), 181 m2/16x17 m centroid latitude matching 2248-50; ML height 2.11 rejected vs documented 2.5 stories; identity_held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm. Gaps/inference
labelled in README. Panelized walls, dark accent openings."""
import math, sys
from pathlib import Path
REF="87002169"; NAME='Helms Apartments'; GERS="6a556f07-1117-4524-b246-cbdb59dde7f2"
ANG=0; EAVE=8.8; TOTAL=10.3
WALL=[0.72, 0.52, 0.4, 1]; ROOF=[0.28, 0.25, 0.24, 1]; ACCENT=[0.11,0.13,0.16,1]; TEXTURE="brick"
ANCHOR=(-111.96439688,41.22590044)
FOOTPRINTS=[
 {'gersId': '6a556f07-1117-4524-b246-cbdb59dde7f2', 'version': 3, 'outline': [[-111.9643644, 41.2259691], [-111.9644628, 41.2259707], [-111.9644657, 41.2258719], [-111.9644821, 41.2258722], [-111.9644833, 41.2258314], [-111.9643112, 41.2258285], [-111.9643086, 41.2259184], [-111.9643622, 41.2259193], [-111.9643624, 41.2259114], [-111.9643661, 41.2259115], [-111.9643644, 41.2259691]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000004edb7525b8fd5bc00a34338eec9c44405a0d2ec2b9fd5bc0572d9f9bec9c444048e757ceb9fd5bc0eecad35ee99c4440f4442113bafd5bc0ac095861e99c444071c22918bafd5bc077b4160be89c4440a8ca5246b7fd5bc09b00c3f2e79c444019106b3bb7fd5bc046c8e5e4ea9c4440e99f3b1cb8fd5bc0828472ecea9c44407e5f121db8fd5bc094652daaea9c4440c037972cb8fd5bc0292504abea9c44404edb7525b8fd5bc00a34338eec9c4440",-111.96439688,41.22590044)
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
     block(s,U0+0.7,U1-0.7,V0+0.7,V1-0.7,8.8)
def openings(s):
     rows(s,((U0+0.7,V1-1.6),(U0+0.7,V0+1.6)),3,1.9,1.5,3.4)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),4,1.15,1.5,3.3)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),4,1.15,1.5,3.3)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),3,1.15,1.5,3.3)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),4,1.15,4.7,6.5)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),4,1.15,4.7,6.5)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),3,1.15,4.7,6.5)
     s.win(((U0+0.7,V1-1.6),(U0+0.7,V0+1.6)),0.5,1.7,0.25,3.1,'door')
     s.box(min(U0+0.7,U0+0.7+-1*1.7),max(U0+0.7,U0+0.7+-1*1.7),CV-1.8,CV+1.8,3.25,3.5,mat='roof')
     rows(s,((U0+0.7,CV-2.4),(U0+0.7,CV+2.4)),3,0.85,4.4,7.4,'arch')  # triple Roman-arched windows, full scale
def refine(s):
     s.box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,8.8,9.350000000000001,mat='roof')  # deep overhanging cornice, flat roof flat
     s.band(U0+0.6,U1-0.6,V0+0.6,V1-0.6,8.25,8.8,mat='trim',off=0.13)
     s.chimney(CU+Wd*0.28,CV+Dp*0.2,8.4,10.3,w=0.75)  # seated on flat roof
     s.brackets(((U0+0.35,V0+1.5),(U0+0.35,V1-1.5)),8.75,n=6)
     for i in range(4): s.pyramid(U0+0.7,V0+Dp*(i+0.5)/4,0.5,1.0,9.35,9.9,mat='trim')  # undulating parapet
def stage5(s):
    # Helms: hip canopy, paired brackets, attic vents, undulating parapet
    s.roof_hip(U0-1.85,U0+0.7,CV-2.8,CV+2.8,3.55,4.75,1.15,over=0.3)  # bracketed hip-roof canopy
    for v in (CV-2.35,CV+2.35):
        s.box(U0-1.55,U0-1.15,v-0.22,v+0.22,2.75,3.6,mat='trim')  # canopy brackets
        s.win(((U0+0.7,v-0.55),(U0+0.7,v+0.55)),0.5,0.85,0.45,3.15)  # sidelights
    s.win(((U0+0.7,CV-0.95),(U0+0.7,CV+0.95)),0.5,1.65,0.2,3.3,'door')  # French-doored entrance
    for i in range(7):  # paired large cornice brackets, west
        v=V0+1.7+i*(Dp-3.4)/6
        for dv in (-0.30,0.30): s.box(U0+0.18,U0+0.72,v+dv-0.14,v+dv+0.14,7.85,8.8,mat='trim')
    s.box(U0-0.05,U1+0.35,V0-0.05,V1+0.35,8.8,9.42,mat='roof')  # deep overhanging wood cornice
    for v in (CV-4.3,CV,CV+4.3): s.win(((U0+0.62,v-0.5),(U0+0.62,v+0.5)),0.5,0.75,7.55,8.25,'disc')  # ornamental attic vents
    for i in range(9):  # undulating geometric parapet, west
        v=V0+1.2+i*(Dp-2.4)/8; s.box(U0+0.35,U0+0.85,v-0.62,v+0.62,9.42,9.78+(0.34 if i%2 else 0),mat='trim')
    rows(s,((U0+0.7,V1-2),(U0+0.7,V0+2)),5,0.85,0.35,1.15)  # raised-basement windows (2.5-story reading)

def build():
    if not getattr(Builder,'_ut16_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut16_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    massing(s); openings(s); refine(s); stage5(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'3 stories + raised basement eave 8.8, cornice 9.350000000000001, chimney 10.3; flat roof flat.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
