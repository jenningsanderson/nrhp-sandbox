#!/usr/bin/env python3
"""Geffas Apartments (2675 Grant Ave., Ogden).
Evidence: 1922 Geffas: 3-story brick flat roof, three colors striated brick, cast concrete trim, projecting 1-story entry vestibule, square front with vertical feeling from six brick pilasters, flat-arched casements ganged 2s/3s/4s, 12 units. Photo p.1: east facade pilasters, entry canopy/vestibule right.
MATCH: Nearest 9 m score 31 (<34 assumptive), 266 m2/19x16 m h6.46 converging square-front 3-story form; identity_held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm. Gaps/inference
labelled in README. Panelized walls, dark accent openings."""
import math, sys
from pathlib import Path
REF="87002168"; NAME='Geffas Apartments'; GERS="b04d30c0-e11b-48e7-b6db-0eafa18a62d6"
ANG=0; EAVE=11.0; TOTAL=12.5
WALL=[0.62, 0.36, 0.28, 1]; ROOF=[0.28, 0.25, 0.24, 1]; ACCENT=[0.11,0.13,0.16,1]; TEXTURE="brick"
ANCHOR=(-111.97382947,41.21693748)
FOOTPRINTS=[
 {'gersId': 'b04d30c0-e11b-48e7-b6db-0eafa18a62d6', 'version': 3, 'outline': [[-111.9736555, 41.2168697], [-111.9736539, 41.2170022], [-111.9738509, 41.2170035], [-111.9738508, 41.2170105], [-111.9738817, 41.2170107], [-111.9738822, 41.2169704], [-111.9738533, 41.2169702], [-111.9738541, 41.2169055], [-111.9738836, 41.2169058], [-111.9738841, 41.2168653], [-111.9738518, 41.216865], [-111.9738517, 41.216871], [-111.9736555, 41.2168697]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000008484285f50fe5bc0257fe662c29b4440dd87725850fe5bc07d1464bac69b444088abb99253fe5bc00bcf4bc5c69b4440bd4b4e9253fe5bc0be310400c79b444011ebe81354fe5bc0e8b0b101c79b444005ca011654fe5bc09b19a2afc59b444082a6ca9c53fe5bc0719af4adc59b4440d5a425a053fe5bc04969368fc39b44401607e11b54fe5bc007a8ba91c39b44400be6f91d54fe5bc09191fd3dc29b4440a609809653fe5bc0d252793bc29b4440dba9149653fe5bc0b439ce6dc29b44408484285f50fe5bc0257fe662c29b4440",-111.97382947,41.21693748)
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
     block(s,U0+0.7,U1-0.7,V0+0.7,V1-0.7,11.0)
def openings(s):
     rows(s,((U1-0.7,V0+1.6),(U1-0.7,V1-1.6)),6,1.5,1.5,3.4)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),5,1.15,1.5,3.3)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),5,1.15,1.5,3.3)
     rows(s,((U0+0.7,V1-1.8),(U0+0.7,V0+1.8)),4,1.15,1.5,3.3)
     rows(s,((U1-0.7,V0+1.6),(U1-0.7,V1-1.6)),6,1.5,4.8,6.699999999999999)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),5,1.15,4.8,6.6)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),5,1.15,4.8,6.6)
     rows(s,((U0+0.7,V1-1.8),(U0+0.7,V0+1.8)),4,1.15,4.8,6.6)
     rows(s,((U1-0.7,V0+1.6),(U1-0.7,V1-1.6)),6,1.5,8.1,10.0)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),5,1.15,8.1,9.9)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),5,1.15,8.1,9.9)
     rows(s,((U0+0.7,V1-1.8),(U0+0.7,V0+1.8)),4,1.15,8.1,9.9)
     s.win(((U1-0.7,V0+1.6),(U1-0.7,V1-1.6)),0.5,1.7,0.25,3.1,'door')
     s.box(min(U1-0.7,U1-0.7+1*1.7),max(U1-0.7,U1-0.7+1*1.7),CV-1.8,CV+1.8,3.25,3.5,mat='roof')
def refine(s):
     s.box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,11.0,11.55,mat='roof')  # deep overhanging cornice, flat roof flat
     s.band(U0+0.6,U1-0.6,V0+0.6,V1-0.6,10.45,11.0,mat='trim',off=0.13)
     for i in range(6):
      v=V0+Dp*(i+0.5)/6; s.box(U1-0.7-0.28,U1-0.7+0.28,v-0.32,v+0.32,0,11.0,mat='wall')
     s.chimney(CU+Wd*0.28,CV+Dp*0.2,10.6,12.5,w=0.75)  # seated on flat roof
def stage5(s):
    # Geffas: projecting 1-story entry vestibule + six-pilaster rhythm, east
    s.walls(U1-0.7,U1+1.65,CV-2.3,CV+2.3,0,3.7)
    s.box(U1-0.85,U1+1.95,CV-2.65,CV+2.65,3.7,4.05,mat='roof')
    s.win(((U1+1.65,CV-1.05),(U1+1.65,CV+1.05)),0.5,1.6,0.2,3.25,'door')
    for v in (CV-2.3,CV+2.3): s.win(((U1+0.1,v),(U1+1.5,v)),0.5,1.0,1.2,2.9)
    s.steps(((U1+1.9,CV-1.3),(U1+1.9,CV+1.3)),0.5,w=2.4,top=0.45,n=3)
    for i in range(6):
        v=V0+Dp*(i+0.5)/6
        s.box(U1-0.72,U1+0.08,v-0.42,v+0.42,0,11.0,mat='wall')  # pilasters, deeper
        s.box(U1-0.72,U1+0.14,v-0.55,v+0.55,10.35,10.85,mat='trim')  # cast-concrete capitals
        s.box(U1-0.72,U1+0.14,v-0.55,v+0.55,0,0.65,mat='trim')
    for b in (1.5,4.8,8.1):  # ganged-casement sill/lintel bands, east
        s.seg((U1-0.62,V0+1.3),(U1-0.62,V1-1.3),b-0.24,b,mat='trim',off=0.09)
        s.seg((U1-0.62,V0+1.3),(U1-0.62,V1-1.3),b+1.9,b+2.12,mat='trim',off=0.09)
    for h in (3.85,7.15): s.seg((U1-0.62,V0+1.0),(U1-0.62,V1-1.0),h,h+0.30,mat='accent',off=0.07)  # striated brick

def build():
    if not getattr(Builder,'_ut16_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut16_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    massing(s); openings(s); refine(s); stage5(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'3 stories + raised basement eave 11.0, cornice 11.55, chimney 12.5; flat roof flat.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
