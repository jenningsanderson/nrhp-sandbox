#!/usr/bin/env python3
"""Arvondor Apartments (823 Twenty-third St., Odgen).
Evidence: 1925 Arvondor: 3-story brick flat roof, narrow side to street (23rd), square facade, deep bracketed overhanging cornice, cantilevered front balconies, flat-arched Chicago windows, shallow pilasters, stucco side/rear, 6 units, 6-bay garage behind (not modelled). Photo p.1: north facade balconies + deep cornice, stucco side.
MATCH: Point-in-footprint score 90, 178 m2/12x20 m narrow-end plan; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm. Gaps/inference
labelled in README. Panelized walls, dark accent openings."""
import math, sys
from pathlib import Path
REF="87002156"; NAME='Arvondor Apartments'; GERS="dca72361-6d89-4eb8-9b82-74214415ed1d"
ANG=0; EAVE=10.6; TOTAL=12.1
WALL=[0.62, 0.36, 0.28, 1]; ROOF=[0.28, 0.25, 0.24, 1]; ACCENT=[0.11,0.13,0.16,1]; TEXTURE="brick"
ANCHOR=(-111.95824796,41.2243827)
FOOTPRINTS=[
 {'gersId': 'dca72361-6d89-4eb8-9b82-74214415ed1d', 'version': 3, 'outline': [[-111.9581847, 41.2244956], [-111.9583059, 41.2244964], [-111.9583076, 41.2243507], [-111.9582916, 41.2243506], [-111.9582919, 41.2243303], [-111.958208, 41.2243297], [-111.9582077, 41.2243542], [-111.9581863, 41.2243541], [-111.9581847, 41.2244956]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000c481ebe552fd5bc0460c9645bc9c4440160445e254fd5bc0ed084c4cbc9c4440876066e954fd5bc0d8aa1386b79c444004824aa654fd5bc043eb3c85b79c444064a18ca754fd5bc03d00f3dab69c4440ffb0a54753fd5bc0c082ead5b69c4440a091634653fd5bc031dc6fa3b79c44406a7ea1ec52fd5bc09c1c99a2b79c4440c481ebe552fd5bc0460c9645bc9c4440",-111.95824796,41.2243827)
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
     block(s,U0+0.7,U1-0.7,V0+0.7,V1-0.7,10.6)
def openings(s):
     rows(s,((U0+1.6,V1-0.7),(U1-1.6,V1-0.7)),3,1.5,1.5,3.4)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),5,1.15,1.5,3.3)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),4,1.15,1.5,3.3)
     rows(s,((U0+0.7,V1-1.8),(U0+0.7,V0+1.8)),4,1.15,1.5,3.3)
     rows(s,((U0+1.6,V1-0.7),(U1-1.6,V1-0.7)),3,1.5,4.8,6.699999999999999)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),5,1.15,4.8,6.6)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),4,1.15,4.8,6.6)
     rows(s,((U0+0.7,V1-1.8),(U0+0.7,V0+1.8)),4,1.15,4.8,6.6)
     rows(s,((U0+1.6,V1-0.7),(U1-1.6,V1-0.7)),3,1.5,8.1,10.0)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),5,1.15,8.1,9.9)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),4,1.15,8.1,9.9)
     rows(s,((U0+0.7,V1-1.8),(U0+0.7,V0+1.8)),4,1.15,8.1,9.9)
     s.win(((U0+1.6,V1-0.7),(U1-1.6,V1-0.7)),0.5,1.7,0.25,3.1,'door')
     for b in (3.6,6.9):
      s.box(CU-2.2,CU+2.2,V1-0.7,V1+0.9,b,b+0.22,mat='trim')
      s.rail(((CU-2.2,V1+0.85),(CU+2.2,V1+0.85)),b+0.22,b+1.15,n=9)
def refine(s):
     s.box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,10.6,11.15,mat='roof')  # deep overhanging cornice, flat roof flat
     s.band(U0+0.6,U1-0.6,V0+0.6,V1-0.6,10.049999999999999,10.6,mat='trim',off=0.13)
     for i in range(2):
      u=U0+Wd*(i+0.5)/2; s.box(u-0.32,u+0.32,V1-0.7-0.28,V1-0.7+0.28,0,10.6,mat='wall')
     s.chimney(CU+Wd*0.28,CV+Dp*0.2,10.2,12.1,w=0.75)  # seated on flat roof
     s.brackets(((U0+1.2,V1-0.35),(U1-1.2,V1-0.35)),10.55,n=7)
def stage5(s):
    # Arvondor: Chicago windows separated, balcony rails, bracketed cornice
    for i in range(4):
        u=U0+Wd*i/3; s.box(u-0.34,u+0.34,V1-1.02,V1-0.38,0,10.6,mat='wall')  # shallow pilasters between bays
        s.box(u-0.46,u+0.46,V1-1.02,V1-0.32,9.95,10.6,mat='trim')
    for i in range(3):
        u=U0+1.6+(Wd-3.2)*(i+0.5)/3
        for b in (1.5,4.8,8.1):
            for du in (-0.42,0.42): s.box(u+du-0.07,u+du+0.07,V1-0.82,V1-0.58,b,b+1.9,mat='trim')  # Chicago-window mullions
    for b in (3.6,6.9):  # cantilevered balconies: side rails + brackets
        s.rail(((CU-2.2,V1+0.85),(CU-2.2,V1-0.55)),b+0.22,b+1.15,n=5)
        s.rail(((CU+2.2,V1-0.55),(CU+2.2,V1+0.85)),b+0.22,b+1.15,n=5)
        for u in (CU-1.8,CU,CU+1.8): s.box(u-0.14,u+0.14,V1-0.35,V1+0.75,b-0.55,b,mat='trim')
    s.box(U0-0.2,U1+0.2,V0-0.2,V1+0.55,10.6,11.25,mat='roof')  # deep overhanging cornice
    for i in range(7):
        u=U0+1.1+i*(Wd-2.2)/6; s.box(u-0.17,u+0.17,V1-0.45,V1+0.35,9.95,10.65,mat='trim')  # cornice brackets, full scale

def build():
    if not getattr(Builder,'_ut16_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut16_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    massing(s); openings(s); refine(s); stage5(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'3 stories + raised basement eave 10.6, cornice 11.15, chimney 12.1; flat roof flat.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
