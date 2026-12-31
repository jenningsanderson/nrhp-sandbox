#!/usr/bin/env python3
"""Fairview Apartments (579--587 Twenty-seventh St., Ogden).
Evidence: 1916 Fairview, identical to Browning except hillside: 3-story Prairie brick flat roof, horizontal block broad facade, two vestibule entrances, C-shaped rear with frame porches between end wings, projecting front porch wings, wide cornice, leaded glass, two brick colors, flat-arched casements in 3s/4s, 9-car garage behind (not modelled). Photo p.1: broad facade four shafts like Browning.
MATCH: Tiny 8-9 m2 traces at point rejected as sheds; reassigned to 484 m2/17x31 m trace 10 m north, area/dims converging with identical-to-Browning plan (413 m2/18x32) rotated, lon matching point; identity_held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm. Gaps/inference
labelled in README. Panelized walls, dark accent openings."""
import math, sys
from pathlib import Path
REF="87002161"; NAME='Fairview Apartments'; GERS="0455c82c-086d-4202-9ce6-99db205d14a0"
ANG=0; EAVE=11.8; TOTAL=13.3
WALL=[0.62, 0.36, 0.28, 1]; ROOF=[0.28, 0.25, 0.24, 1]; ACCENT=[0.11,0.13,0.16,1]; TEXTURE="brick"
ANCHOR=(-111.97746376,41.21626336)
FOOTPRINTS=[
 {'gersId': '0455c82c-086d-4202-9ce6-99db205d14a0', 'version': 2, 'outline': [[-111.9775365, 41.2163719], [-111.9775417, 41.2160966], [-111.9773547, 41.2160963], [-111.9773495, 41.216375], [-111.9775364, 41.216377], [-111.9775365, 41.2163719]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000060000005d8940f58ffe5bc0fe220d13b29b44407bfe0f0b90fe5bc06ee3aa0da99b4440e245bafa8cfe5bc0afa4260ba99b4440c4d0eae48cfe5bc004560e2db29b44409329d5f48ffe5bc0a54dd53db29b44405d8940f58ffe5bc0fe220d13b29b4440",-111.97746376,41.21626336)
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
     block(s,U0+0.7,U1-0.7,V0+0.7,V1-0.7,11.8)
     for i in range(4):
      v=V0+Dp*(0.125+i/4)
      s.walls(min(U1-0.7,U1-0.7+1*1.5),max(U1-0.7,U1-0.7+1*1.5),v-2.1,v+2.1,0,11.8)
def openings(s):
     rows(s,((U1-0.7,V0+1.6),(U1-0.7,V1-1.6)),8,1.7,1.5,3.4)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),4,1.15,1.5,3.3)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),4,1.15,1.5,3.3)
     rows(s,((U0+0.7,V1-1.8),(U0+0.7,V0+1.8)),3,1.15,1.5,3.3)
     rows(s,((U1-0.7,V0+1.6),(U1-0.7,V1-1.6)),8,1.7,4.8,6.699999999999999)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),4,1.15,4.8,6.6)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),4,1.15,4.8,6.6)
     rows(s,((U0+0.7,V1-1.8),(U0+0.7,V0+1.8)),3,1.15,4.8,6.6)
     rows(s,((U1-0.7,V0+1.6),(U1-0.7,V1-1.6)),8,1.7,8.1,10.0)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),4,1.15,8.1,9.9)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),4,1.15,8.1,9.9)
     rows(s,((U0+0.7,V1-1.8),(U0+0.7,V0+1.8)),3,1.15,8.1,9.9)
     s.win(((U1-0.7,V0+1.6),(U1-0.7,V1-1.6)),0.5,1.7,0.25,3.1,'door')
def refine(s):
     s.box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,11.8,12.350000000000001,mat='roof')  # deep overhanging cornice, flat roof flat
     s.band(U0+0.6,U1-0.6,V0+0.6,V1-0.6,11.25,11.8,mat='trim',off=0.13)
     s.band(U0+0.6,U1-0.6,V0+0.6,V1-0.6,0.15,1.5,mat='accent',off=0.06)  # dark brick base band
     s.chimney(CU+Wd*0.28,CV+Dp*0.2,11.4,13.3,w=0.75)  # seated on flat roof
def stage5(s):
    # Fairview (=Browning): four front shafts east + C-shaped rear wings west
    for i in range(4):
        v=V0+Dp*(0.125+i/4)
        s.walls(U1-0.7,U1+1.65,v-2.7,v+2.7,0,11.8)
        s.box(U1-0.9,U1+1.95,v-3.05,v+3.05,11.8,12.25,mat='trim')
        for dv in (-2.7,2.7): s.box(U1+1.32,U1+1.92,v+dv-0.33,v+dv+0.33,0,11.8,mat='trim')
        for b in (1.5,4.8,8.1):
            s.win(((U1+1.65,v-1.85),(U1+1.65,v+1.85)),0.5,3.2,b,b+1.9)  # leaded-glass shaft windows
            s.box(U1+1.62,U1+1.88,v-0.09,v+0.09,b,b+1.9,mat='trim')
        for h in (3.7,7.0): s.box(U1+1.45,U1+1.85,v-2.35,v+2.35,h,h+0.9,mat='trim')
    s.box(U0+0.15,U1+2.05,V0-0.15,V1+0.15,11.8,12.45,mat='roof')  # wide projecting cornice
    for v in (CV-3.8,CV+3.8):
        s.win(((U1-0.7,v-1.05),(U1-0.7,v+1.05)),0.5,1.6,0.2,3.3,'door')  # two vestibule entrances
        s.steps(((U1-0.35,v-1.3),(U1-0.35,v+1.3)),0.5,w=2.4,top=0.5,n=3)
    for (a,b) in ((V0+0.7,V0+6.2),(V1-6.2,V1-0.7)):  # C-shaped rear end wings
        block(s,U0-1.9,U0+0.7,a,b,11.8)
        rows(s,((U0-1.9,a+1.2),(U0-1.9,b-1.2)),2,1.25,4.8,6.7); rows(s,((U0-1.9,a+1.2),(U0-1.9,b-1.2)),2,1.25,8.1,10.0)
    for h in (3.7,7.0):  # wood frame porches between rear wings
        s.box(U0-1.9,U0+0.7,V0+6.2,V1-6.2,h,h+0.22,mat='trim')
        s.rail(((U0-1.85,V0+6.4),(U0-1.85,V1-6.4)),h+0.22,h+1.15,n=14)
        for v in (V0+7.2,CV,V1-7.2): s.column(U0-1.7,v,h-3.4,h,r=0.13)

def build():
    if not getattr(Builder,'_ut16_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut16_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    massing(s); openings(s); refine(s); stage5(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'3 stories + raised basement eave 11.8, cornice 12.350000000000001, chimney 13.3; flat roof flat.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
