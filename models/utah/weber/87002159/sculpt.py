#!/usr/bin/env python3
"""Barnhart Apartments (336 Twenty-seventh St., Ogden).
Evidence: 1921-22 Barnhart: 3-story Prairie + raised basement, brick flat roof, narrow side to 27th, two tall porch-like shafts with living-room bays projecting from front, deep flat overhanging metal cornice, triple-ganged casements, vertical facade emphasis, cast concrete lintels/sills, 22 units. Photo p.1: corner, long east side, front shafts left.
MATCH: Point-in-footprint score 90, 336 m2/16x27 m; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm. Gaps/inference
labelled in README. Panelized walls, dark accent openings."""
import math, sys
from pathlib import Path
REF="87002159"; NAME='Barnhart Apartments'; GERS="5b0eb001-a4c8-4643-9051-3130b4d9c5d1"
ANG=0; EAVE=11.0; TOTAL=12.5
WALL=[0.62, 0.36, 0.28, 1]; ROOF=[0.28, 0.25, 0.24, 1]; ACCENT=[0.11,0.13,0.16,1]; TEXTURE="brick"
ANCHOR=(-111.97223101,41.21670812)
FOOTPRINTS=[
 {'gersId': '5b0eb001-a4c8-4643-9051-3130b4d9c5d1', 'version': 2, 'outline': [[-111.9722018, 41.2166393], [-111.9722021, 41.2166263], [-111.9721452, 41.2166257], [-111.972145, 41.2166393], [-111.9721361, 41.2166392], [-111.9721357, 41.2166585], [-111.9721466, 41.2166586], [-111.9721429, 41.216862], [-111.9722528, 41.2168632], [-111.9722527, 41.2168674], [-111.9722653, 41.2168676], [-111.9722654, 41.2168623], [-111.9722968, 41.2168626], [-111.9723005, 41.2166576], [-111.9723126, 41.2166577], [-111.9723129, 41.2166404], [-111.9723046, 41.2166404], [-111.9723048, 41.2166275], [-111.9722483, 41.2166269], [-111.9722481, 41.2166398], [-111.9722018, 41.2166393]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000150000003007e68d38fe5bc0a0432ad6ba9b44409026288f38fe5bc00cfa1c69ba9b4440a83d80a037fe5bc08f7c1464ba9b4440137ea99f37fe5bc0a0432ad6ba9b4440b430557a37fe5bc00c8453d5ba9b44408ab1a77837fe5bc041f33977bb9b4440ba7a5fa637fe5bc0d6b21078bb9b444078a2da9637fe5bc061df4e22c29b444072dcce6339fe5bc05bda5f2cc29b4440a77c636339fe5bc0c6489b4fc29b444048a23c9839fe5bc0f0c74851c29b44401202a89839fe5bc0201ed324c29b444059805b1c3afe5bc0de5c5727c29b44409b58e02b3afe5bc00537ad6fbb9b4440479fa05e3afe5bc09af68370bb9b4440a7bee25f3afe5bc0067f64dfba9b444006b0123d3afe5bc0067f64dfba9b44409b6fe93d3afe5bc006f52d73ba9b4440dd05ef5039fe5bc08977256eba9b44404846185039fe5bc089015cdaba9b44403007e68d38fe5bc0a0432ad6ba9b4440",-111.97223101,41.21670812)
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
     for i in range(2):
      u=U0+Wd*(0.25+i/2)
      s.walls(u-2.1,u+2.1,min(V0+0.7,V0+0.7+-1*1.5),max(V0+0.7,V0+0.7+-1*1.5),0,11.0)
def openings(s):
     rows(s,((U1-1.6,V0+0.7),(U0+1.6,V0+0.7)),4,1.8,1.5,3.4)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),7,1.15,1.5,3.3)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),6,1.15,1.5,3.3)
     rows(s,((U0+0.7,V1-1.8),(U0+0.7,V0+1.8)),6,1.15,1.5,3.3)
     rows(s,((U1-1.6,V0+0.7),(U0+1.6,V0+0.7)),4,1.8,4.8,6.699999999999999)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),7,1.15,4.8,6.6)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),6,1.15,4.8,6.6)
     rows(s,((U0+0.7,V1-1.8),(U0+0.7,V0+1.8)),6,1.15,4.8,6.6)
     rows(s,((U1-1.6,V0+0.7),(U0+1.6,V0+0.7)),4,1.8,8.1,10.0)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),7,1.15,8.1,9.9)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),6,1.15,8.1,9.9)
     rows(s,((U0+0.7,V1-1.8),(U0+0.7,V0+1.8)),6,1.15,8.1,9.9)
     s.win(((U1-1.6,V0+0.7),(U0+1.6,V0+0.7)),0.5,1.7,0.25,3.1,'door')
def refine(s):
     s.box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,11.0,11.55,mat='roof')  # deep overhanging cornice, flat roof flat
     s.band(U0+0.6,U1-0.6,V0+0.6,V1-0.6,10.45,11.0,mat='trim',off=0.13)
     s.chimney(CU+Wd*0.28,CV+Dp*0.2,10.6,12.5,w=0.75)  # seated on flat roof
def stage5(s):
    # Barnhart: two tall front porch shafts, south narrow front
    for i in range(2):
        u=U0+Wd*(0.25+i/2)
        s.walls(u-2.6,u+2.6,V0-1.8,V0+0.7,0,11.0)
        s.box(u-3.0,u+3.0,V0-2.15,V0+0.7,11.0,11.5,mat='roof')
        for du in (-2.6,2.6): s.box(u+du-0.34,u+du+0.34,V0-2.05,V0-1.45,0,11.0,mat='trim')
        for b in (1.5,4.8,8.1):
            s.win(((u-1.9,V0-1.8),(u+1.9,V0-1.8)),0.5,3.5,b,b+1.9)  # triple-ganged casements
            for du in (-0.62,0.62): s.box(u+du-0.08,u+du+0.08,V0-1.95,V0-1.68,b,b+1.9,mat='trim')
            s.box(u-2.0,u+2.0,V0-1.92,V0-1.66,b+1.9,b+2.12,mat='trim')  # cast lintel
            s.box(u-2.0,u+2.0,V0-1.92,V0-1.66,b-0.24,b,mat='trim')  # cast sill
    s.box(U0-0.35,U1+0.35,V0-0.35,V1+0.35,11.0,11.62,mat='roof')  # deep metal cornice
    s.brackets(((U0+1.2,V0-0.2),(U1-1.2,V0-0.2)),10.95,n=9)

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
