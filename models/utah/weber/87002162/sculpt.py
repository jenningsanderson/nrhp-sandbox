#!/usr/bin/env python3
"""Farnsworth Apartments (2539 Jefferson Ave., Ogden).
Evidence: 1922 Farnsworth: 3-story brick flat roof raised basement, rectangular block square facade, virtually no ornament, center entrance, flat-arched windows cast concrete lintels/sills, projecting deep flat wood cornice, multi-colored striated brick, 16 units. Photo p.1: west facade, large paired windows flanking small center windows, deep cornice.
MATCH: Tiny traces at shared point rejected; reassigned east-side Jefferson trace 233 m2/20x14 m whose centroid latitude matches 2539 address interpolation between 25th/26th and square-facade 3-story form; identity_held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm. Gaps/inference
labelled in README. Panelized walls, dark accent openings."""
import math, sys
from pathlib import Path
REF="87002162"; NAME='Farnsworth Apartments'; GERS="a1f3051a-fa33-4dac-98c8-854577cb1637"
ANG=0; EAVE=11.2; TOTAL=12.7
WALL=[0.5, 0.3, 0.24, 1]; ROOF=[0.28, 0.25, 0.24, 1]; ACCENT=[0.11,0.13,0.16,1]; TEXTURE="brick"
ANCHOR=(-111.96524194,41.21964914)
FOOTPRINTS=[
 {'gersId': 'a1f3051a-fa33-4dac-98c8-854577cb1637', 'version': 2, 'outline': [[-111.9653962, 41.2197067], [-111.9653994, 41.2195954], [-111.965197, 41.2195914], [-111.965197, 41.219588], [-111.9651784, 41.2195879], [-111.9651766, 41.2197092], [-111.9651954, 41.2197094], [-111.9651955, 41.2197051], [-111.9653962, 41.2197067]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000b1ab240dc9fd5bc0269b61591f9c4440fea4901ac9fd5bc010adbab31b9c4440a14ca3c9c5fd5bc0cebd2c921b9c4440a14ca3c9c5fd5bc00a4ca7751b9c44408fb39f7bc5fd5bc0758cd0741b9c444054f71274c5fd5bc0ae505a6e1f9c4440fa4fedc2c5fd5bc0d8cf07701f9c4440c4af58c3c5fd5bc0d8a1f54b1f9c4440b1ab240dc9fd5bc0269b61591f9c4440",-111.96524194,41.21964914)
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
     block(s,U0+0.7,U1-0.7,V0+0.7,V1-0.7,11.2)
def openings(s):
     rows(s,((U0+0.7,V1-1.6),(U0+0.7,V0+1.6)),3,2.2,1.7,3.5999999999999996)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),5,1.15,1.7,3.5)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),5,1.15,1.7,3.5)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),4,1.15,1.7,3.5)
     rows(s,((U0+0.7,V1-1.6),(U0+0.7,V0+1.6)),3,2.2,5.0,6.9)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),5,1.15,5.0,6.8)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),5,1.15,5.0,6.8)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),4,1.15,5.0,6.8)
     rows(s,((U0+0.7,V1-1.6),(U0+0.7,V0+1.6)),3,2.2,8.3,10.200000000000001)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),5,1.15,8.3,10.100000000000001)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),5,1.15,8.3,10.100000000000001)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),4,1.15,8.3,10.100000000000001)
     s.win(((U0+0.7,V1-1.6),(U0+0.7,V0+1.6)),0.5,1.7,0.25,3.1,'door')
     s.box(min(U0+0.7,U0+0.7+-1*1.7),max(U0+0.7,U0+0.7+-1*1.7),CV-1.8,CV+1.8,3.25,3.5,mat='roof')
def refine(s):
     s.box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,11.2,11.75,mat='roof')  # deep overhanging cornice, flat roof flat
     s.band(U0+0.6,U1-0.6,V0+0.6,V1-0.6,10.649999999999999,11.2,mat='trim',off=0.13)
     s.chimney(CU+Wd*0.28,CV+Dp*0.2,10.799999999999999,12.7,w=0.75)  # seated on flat roof
def stage5(s):
    # Farnsworth: deep cornice + striated multi-colour brick, west facade
    s.box(U0-0.55,U1+0.35,V0-0.15,V1+0.15,11.2,11.85,mat='roof')  # projecting deep flat wood cornice
    s.brackets(((U0-0.25,V0+1.4),(U0-0.25,V1-1.4)),11.15,n=10)
    for h in (3.85,7.15,10.45): s.seg((U0+0.62,V1-1.1),(U0+0.62,V0+1.1),h,h+0.34,mat='accent',off=0.07)  # striated brick bands
    for h in (4.25,7.55): s.seg((U0+0.62,V1-1.1),(U0+0.62,V0+1.1),h,h+0.22,mat='trim',off=0.08)
    for b in (1.7,5.0,8.3):  # cast-concrete lintels/sills, west
        s.seg((U0+0.62,V1-1.3),(U0+0.62,V0+1.3),b-0.24,b,mat='trim',off=0.09)
        s.seg((U0+0.62,V1-1.3),(U0+0.62,V0+1.3),b+1.9,b+2.12,mat='trim',off=0.09)
    for dv in (-1.45,1.45): s.box(U0+0.32,U0+0.85,CV+dv-0.32,CV+dv+0.32,0,3.9,mat='trim')  # centre-entry surround
    s.box(U0-0.75,U0+0.7,CV-1.9,CV+1.9,3.55,3.82,mat='roof')
    s.steps(((U0+0.35,CV-1.3),(U0+0.35,CV+1.3)),0.5,w=2.4,top=0.5,n=3)

def build():
    if not getattr(Builder,'_ut16_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut16_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    massing(s); openings(s); refine(s); stage5(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'3 stories + raised basement eave 11.2, cornice 11.75, chimney 12.7; flat roof flat.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
