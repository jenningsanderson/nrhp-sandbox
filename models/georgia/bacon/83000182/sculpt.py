#!/usr/bin/env python3
"""Alma Depot (83000182), Dixon and 11th Sts., Alma.
Evidence: 1906 one-story rectangular frame depot, flush novelty siding, low roof broad overhanging eaves little ornament, east roof end hipped/west gable, composition shingles (orig tile), paneled doors, plain window surrounds, some iron burglar bars, angled corner braces, exposed rafters three sides, waiting rooms east/office middle with south observation bay diamond sash/warehouse west ~60x27ft sliding doors each side+end, platform remains south/west. Photo 1 viewed.
MATCH: score59.2 dist5.8m name-sim1.00 'Alma Depot' margin27.3 area290.8m2 31.3x9.3m long rectangle matches. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -9deg, footprint u -15.7..15.7m v -4.7..4.7m.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83000182"; NAME='Alma Depot'; GERS="88430f2e-f255-4cc0-85f6-771804c2a9c4"
ANG=-9; EAVE=3.7; TOTAL=5.6; W=31.4; D=9.4
U0=-15.69; U1=15.69; V0=-4.70; V1=4.70
WALL=[0.62, 0.55, 0.44, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.2, 0.22, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-82.46906405,31.54297875)
FOOTPRINTS=[
 {'gersId': '88430f2e-f255-4cc0-85f6-771804c2a9c4', 'version': 2, 'outline': [[-82.4692349, 31.54296], [-82.4689091, 31.5429146], [-82.4688932, 31.5429975], [-82.469219, 31.5430429], [-82.4692349, 31.54296]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001469d1f1079e54c04209336dff8a3f40ff52509b029e54c05b858373fc8a3f4046d49f58029e54c04c4f58e2018b3f405bea20af079e54c033d307dc048b3f401469d1f1079e54c04209336dff8a3f40",-82.46906405,31.54297875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: long low block, hip-east/gable-west roof, observation bay
    s.walls(-15.5,15.5,-4.5,4.5,0.35,3.7)
    s.roof_hip(-15.5,15.5,-4.5,4.5,3.7,5.6,5.5,over=0.95)
    s.roof_gable(-15.5,-6,-4.5,4.5,3.7,5.6,axis='u',over=0.95)
    s.walls(-2.2,2.2,-6.1,-4.5,0.35,3.3); s.roof_shed_v(-2.2,2.2,-6.1,-4.5,3.0,3.7,over=0.35)
    s.box(-15.5,6,-6.3,-4.5,0,0.35,mat='trim'); s.box(-17,-15.5,-4.5,4.5,0,0.35,mat='trim')
    # Stage 2: warehouse sliding doors west, waiting/office east
    S=((15.5,-4.5),(-15.5,-4.5)); N=((-15.5,4.5),(15.5,4.5)); W=((-15.5,4.5),(-15.5,-4.5)); E=((15.5,-4.5),(15.5,4.5))
    for seg in (S,N):
        for t in (0.72,0.88): s.win(seg,t,3.0,0.35,3.2,'door')
        for t in (0.18,0.32,0.58): s.win(seg,t,1.05,1.15,2.9)
        s.win(seg,0.42,1.1,0.35,2.9,'door')
    s.win(W,0.5,3.0,0.35,3.2,'door'); s.win(E,0.5,1.1,0.35,2.9,'door')
    Ob=((2.2,-6.1),(-2.2,-6.1)); s.win(Ob,0.5,2.4,1.1,3.0)
    # Stage 3: braces/rafters/bars/chimney
    s.brackets(S,3.65,n=18); s.brackets(N,3.65,n=18)
    for u,v in ((-15.2,-4.8),(15.2,-4.8),(-15.2,4.8),(15.2,4.8)): s.box(u-0.12,u+0.12,v-0.12,v+0.12,2.5,3.7,mat='trim')
    s.win(Ob,0.5,0.7,2.15,2.85,'disc')
    pass  # stage 5: stray chimney removed (not in evidence)
    # Stage 5 fix: warehouse sliding doors, observation bay, platform/braces/rafters; chimney removed
    for seg in (S,N):
        for t in ((0.72,0.88) if seg is S else (0.12,0.28)):  # warehouse west end, both sides
            s.win(seg,t,3.7,0.3,3.45,'door')
    s.win(W,0.5,3.7,0.3,3.45,'door')  # end sliding door
    s.box(-14.2,-4.6,-4.78,-4.45,3.42,3.68,mat='trim'); s.box(-14.2,-4.6,4.45,4.78,3.42,3.68,mat='trim')  # sliding-door tracks
    for u in (-13.6,-9.8,-5.9):
        s.box(u-0.14,u+0.14,-4.85,-4.4,0.3,3.45,mat='trim'); s.box(u-0.14,u+0.14,4.4,4.85,0.3,3.45,mat='trim')  # door frames
    s.win(Ob,0.5,2.9,0.95,3.15); s.win(Ob,0.5,1.05,1.95,3.0,'disc')  # observation bay + diamond sash
    for seg in (((-2.2,-4.5),(-2.2,-6.1)),((2.2,-6.1),(2.2,-4.5))): s.win(seg,0.5,1.1,1.05,2.95)
    s.box(-16.8,15.8,-6.6,-4.45,0,0.38,mat='trim'); s.box(-17.2,-15.45,-4.6,4.6,0,0.38,mat='trim')  # platform south+west
    for u in (-15.2,-7.5,0,7.5,15.2):
        s.box(u-0.16,u+0.16,-5.05,-4.35,2.35,3.72,mat='trim'); s.box(u-0.16,u+0.16,4.35,5.05,2.35,3.72,mat='trim')  # angled-brace posts
    s.brackets(S,3.7,n=30); s.brackets(N,3.7,n=30)  # exposed rafter tails
    for seg in (S,N):
        for t in (0.18,0.32,0.58): s.win(seg,t,1.25,1.05,3.0)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 5.6m from nomination form, photo proportion and footprint scale; Overture ML height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
