#!/usr/bin/env python3
"""Utah School for the Deaf and Blind Boys' Dormitory (846 20th St., Ogden).
Evidence: 1934-35 Boys' Dormitory, PWA Moderne: 2-story brick, flat roof, long rectangular plan, slightly projecting center block flanked by side wings, large low-relief corner piers defining three sections, horizontal window bands both floors, entrances on side wings recessed with brick pilasters + light-brick geometric tops, dark red brick with two contrasting belt courses (yellow tile squares above 1st floor; white/black dentil-like above 2nd). Photo p.1: long south front, belt courses, corner piers.
MATCH: Nearest 3.9 m, score 36.1, margin 34.8, 952 m2/62x19 m long block converging with documented plan; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm. Gaps/inference
labelled in README. Panelized walls, dark accent openings."""
import math, sys
from pathlib import Path
REF="85000824"; NAME="Utah School for the Deaf and Blind Boys' Dormitory"; GERS="c3ccdd51-1be9-4b3f-a2f8-102c050ea1a8"
ANG=0; EAVE=8.6; TOTAL=9.1
WALL=[0.5, 0.3, 0.24, 1]; ROOF=[0.28, 0.25, 0.24, 1]; ACCENT=[0.11,0.13,0.16,1]; TEXTURE="brick"
ANCHOR=(-111.95760324,41.23124852)
FOOTPRINTS=[
 {'gersId': 'c3ccdd51-1be9-4b3f-a2f8-102c050ea1a8', 'version': 1, 'outline': [[-111.9579332, 41.2311706], [-111.9572294, 41.2311513], [-111.9572208, 41.2312997], [-111.9576996, 41.2313084], [-111.9579332, 41.2313126], [-111.9579332, 41.2311706]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000060000002b700dc74efd5bc0fa658bff969d444043f1193f43fd5bc0c5f6a45d969d444043c3071b43fd5bc08d89833a9b9d44401b5943f34afd5bc022a57e839b9d44402b700dc74efd5bc08d13baa69b9d44402b700dc74efd5bc0fa658bff969d4440",-111.95760324,41.23124852)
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
     block(s,U0+0.6,U1-0.6,V0+1,V1-1,8.6)
     block(s,CU-9,CU+9,V0+0.2,V1-0.2,9.1)  # projecting center block
     for u in (U0+0.6,U1-0.6,CU-9,CU+9):
      for v in (V0+0.7,V1-0.7): s.box(u-0.7,u+0.7,v-0.7,v+0.7,0,9.3,mat='wall')  # corner/section piers

def openings(s):
     for b in (1.5,5.2):
      rows(s,((U0+2,V0+1),(U1-2,V0+1)),16,1.5,b,b+1.9)
      rows(s,((U0+2,V1-1),(U1-2,V1-1)),16,1.5,b,b+1.9)
      rows(s,((U1-0.6,V0+2.5),(U1-0.6,V1-2.5)),4,1.3,b,b+1.9)
      rows(s,((U0+0.6,V1-2.5),(U0+0.6,V0+2.5)),4,1.3,b,b+1.9)
     for u in (U0+10,U1-10):
      s.win(((u-1.2,V0+1),(u+1.2,V0+1)),0.5,1.7,0.2,3.4,'door')  # side-wing entrances
      s.box(u-1.5,u-1.1,V0+0.55,V0+1,0,4.6,mat='wall'); s.box(u+1.1,u+1.5,V0+0.55,V0+1,0,4.6,mat='wall')

def refine(s):
     s.band(U0+0.5,U1-0.5,V0+0.9,V1-0.9,3.7,4.05,mat='trim',off=0.1)  # yellow-tile belt course
     s.band(U0+0.5,U1-0.5,V0+0.9,V1-0.9,7.5,7.95,mat='trim',off=0.12)  # dentil-like upper belt
     s.band(U0+0.5,U1-0.5,V0+0.9,V1-0.9,8.35,8.65,mat='trim',off=0.1)

def stage5(s):
    # Dormitory: centre block windowed in horizontal bands, piers, belt courses
    for b in (1.5,5.2):
        rows(s,((CU-8.2,V0+0.2),(CU+8.2,V0+0.2)),7,1.55,b,b+1.9)  # centre-block band, south
        rows(s,((CU+8.2,V1-0.2),(CU-8.2,V1-0.2)),7,1.55,b,b+1.9)  # centre-block band, north
        s.seg((CU-8.6,V0+0.28),(CU+8.6,V0+0.28),b-0.28,b-0.02,mat='trim',off=0.10)
        s.seg((CU-8.6,V0+0.28),(CU+8.6,V0+0.28),b+1.92,b+2.18,mat='trim',off=0.10)
    for u in (U0+0.6,U1-0.6,CU-9,CU+9):
        for v in (V0+0.7,V1-0.7):
            s.box(u-0.85,u+0.85,v-0.85,v+0.85,0,9.75,mat='wall')  # low-relief corner piers, raised
            s.box(u-1.0,u+1.0,v-1.0,v+1.0,9.35,9.8,mat='trim')
    for i in range(28):  # yellow-tile squares, south belt course
        u=U0+2.2+i*(Wd-4.4)/27; s.box(u-0.30,u+0.30,V0+0.78,V0+1.08,3.72,4.08,mat='trim')
    for i in range(40):  # dentil-like upper belt, south + north
        u=U0+1.8+i*(Wd-3.6)/39
        s.box(u-0.20,u+0.20,V0+0.80,V0+1.06,7.52,7.95,mat='trim')
        s.box(u-0.20,u+0.20,V1-1.06,V1-0.80,7.52,7.95,mat='accent')
    s.band(CU-9.15,CU+9.15,V0+0.05,V1-0.05,8.62,9.12,mat='trim',off=0.13)  # centre-block coping
    for u in (U0+10,U1-10):
        s.pyramid(u,V0+0.75,1.7,0.55,4.6,5.45,mat='trim')  # light-brick geometric entrance tops
        s.steps(((u-1.4,V0+0.55),(u+1.4,V0+0.55)),0.5,w=2.5,top=0.5,n=3)

def build():
    if not getattr(Builder,'_ut16_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut16_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    massing(s); openings(s); refine(s); stage5(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2 stories + raised basement: eave 8.6, center block 9.1, piers 9.3; flat roof flat.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
