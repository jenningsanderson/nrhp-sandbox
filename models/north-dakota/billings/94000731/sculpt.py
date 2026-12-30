#!/usr/bin/env python3
"""Peaceful Valley Ranch (94000731), N of Medora near Little Missouri R., Theodore Roosevelt National Park, Medora.
Evidence: Peaceful Valley Ranch: 1.5-story frame/log ranch house ca.1885, 58ft N-S by 22ft E-W, clapboard except northern log addition, enclosed porch south extending 10ft, porch east; log barn and bunkhouse are separate resources, excluded. Section 7 + Photos read/viewed 2026-12-30. Principal house only.
Match: certain: point-in-footprint score 90.0, 129.1m2, 18.1x7.1m vs house 58x22ft; complex principal building only. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='94000731'; NAME='Peaceful Valley Ranch'; GERS='e52fd38a-ecea-4303-a17d-40b22856df66'
ANG=-87; EAVE=3.6; TOTAL=6.1
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.5, 0.36, 0.24, 1]; TEXTURE='clapboard'
ANCHOR=(-103.50394222, 46.95877206)
FOOTPRINTS=[
 {"gersId": 'e52fd38a-ecea-4303-a17d-40b22856df66', "version": 3, "outline": [[-103.50391, 46.9588389], [-103.5040026, 46.9588357], [-103.5039906, 46.9586718], [-103.5038979, 46.958675], [-103.50391, 46.9588389]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000002788ba0f40e059c0fad0aa3bbb7a474056061f9441e059c05fded220bb7a4740731fca6141e059c0794ceec1b57a47407a41fadc3fe059c0143fc6dcb57a47402788ba0f40e059c0fad0aa3bbb7a4740',-103.50394222,46.95877206)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
SEG_S=((U0,V0),(U1,V0)); SEG_N=((U1,V1),(U0,V1))
SEG_E=((U1,V0),(U1,V1)); SEG_W=((U0,V1),(U0,V0))
def make():
    return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(U0+2.8,U1,V0,V1,0,EAVE)
    s.roof_gable(U0+2.8,U1,V0,V1,EAVE,TOTAL,axis="u")
    s.walls(U0,U0+2.8,V0+0.4,V1-0.4,0,2.7)
    s.roof_shed_u(U0,U0+2.8,V0+0.4,V1-0.4,2.7,3.3)

def identity(s):
    for t in (0.18,0.4,0.62,0.84): s.win(((U0+2.8,V1),(U1,V1)),t,0.95,1.0,2.6)
    s.win(((U0+2.8,V1),(U1,V1)),0.5,1.2,0.25,2.45,"door")
    for t in (0.3,0.7): s.win(((U0,V0+0.4),(U0,V1-0.4)),t,1.1,0.9,2.3)

def finish(s):
    s.box(CU-4,CU+4,V1+0.05,V1+1.7,2.55,2.78,mat="roof")  # east porch
    for du in (-3.7,0,3.7): s.column(CU+du,V1+1.5,0,2.55,r=0.09)
    s.chimney(CU+3.5,CV,5.2,6.9,0.85,mat="accent")
    s.dormer(CU,V1-1.5,"E",3.9,w=1.1,h=1.1,depth=1.4)
    # stage-5 fix: log north addition courses, enclosed south porch, fuller regular fenestration
    for i in range(7): s.band(U0,U0+2.8,V0+0.4,V1-0.4,0.35+i*0.34,0.5+i*0.34,mat="accent",off=0.07)  # log courses
    s.walls(CU-3.6,CU+3.6,V0-1.55,V0+0.1,0,2.65)  # enclosed south porch
    s.roof_shed_v(CU-3.6,CU+3.6,V0-1.55,V0+0.1,2.65,3.15)
    for t in (0.16,0.38,0.62,0.84): s.win(((CU-3.6,V0-1.55),(CU+3.6,V0-1.55)),t,1.15,0.85,2.35)
    for t in (0.18,0.4,0.62,0.84): s.win(((U0+2.8,V0),(U1,V0)),t,0.95,1.0,2.6)
    for t in (0.3,0.7): s.win(SEG_E,t,0.95,1.0,2.6)
    s.rail(((CU-3.9,V1+1.5),(CU-0.8,V1+1.5)),0.1,0.95,n=8)
    s.rail(((CU+0.8,V1+1.5),(CU+3.9,V1+1.5)),0.1,0.95,n=8)
    s.steps(((CU-4,CU+4) and ((CU-4,V1+1.7),(CU+4,V1+1.7))),0.5,w=1.8,top=0.28,n=2)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6m 1.5 stories; gable ridge total 6.1m.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
