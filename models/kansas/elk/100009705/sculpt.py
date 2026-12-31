#!/usr/bin/env python3
"""Elk Falls High School Gymnasium (100009705), 1014 Montgomery, Elk Falls.
Evidence: 1935 WPA poured-concrete Art Deco gym 94x62ft, arched catenary roof asphalt/tar, 12ft walls, pilasters ~6ft S/E/W, 22 metal-casement single-pane windows, E/W 9 high windows +1 small N + double doors 15ft from N, S centred 16x9ft ticket/vestibule jut, paired single doors, metal awning, HIGH SCHOOL GYMNASIUM relief above, semicircular S/N roofline, N 2 windows. KSHS nomination text+aerial viewed; photo pages not in PDF.
MATCH: score90 point-in-footprint margin76.9 area489.7m2 vs 94x62ft=541m2, 16.0x30.4m bbox long N-S matches S short facade. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u east width 16.0m, v north depth 30.4m (footprint bbox axes).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100009705"; NAME="Elk Falls High School Gymnasium"; GERS="29ebc425-ea8a-4532-a678-b14dba120ee5"
ANG=0.0; EAVE=3.7; TOTAL=7.6; W=16.0; D=30.4
WALL=[0.78, 0.75, 0.7, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.3, 0.32, 0.34, 1]; TEXTURE="stucco"
ANCHOR=(-96.1942841, 37.3738638)
FOOTPRINTS=[{'gersId': '29ebc425-ea8a-4532-a678-b14dba120ee5', 'version': 2, 'outline': [[-96.1943565, 37.3739738], [-96.1943565, 37.3736988], [-96.1941755, 37.3736988], [-96.1941755, 37.3739738], [-96.1943565, 37.3739738]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000f6d03e56700c58c0ca479c5fdeaf4240f6d03e56700c58c0f846be5cd5af4240ce8b135f6d0c58c0f846be5cd5af4240ce8b135f6d0c58c0ca479c5fdeaf4240f6d03e56700c58c0ca479c5fdeaf4240",-96.1942841,37.3738638)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing - concrete box, arched (segmented barrel) roof axis v, S vestibule jut
    s.walls(-8.0,8.0,-15.2,15.2,0,EAVE)
    import math as _m
    for i in range(9):
        a0=-8.3+16.6*i/9; a1=-8.3+16.6*(i+1)/9
        h0=EAVE+(TOTAL-EAVE)*_m.cos(a0/8.3*_m.pi/2)**0.8; h1=EAVE+(TOTAL-EAVE)*_m.cos(a1/8.3*_m.pi/2)**0.8
        s.roof_shed_u(a0,a1,-15.2,15.2,h0,h1,over=0.15)
    for v in (-15.2,15.2):  # semicircular end walls closing the arched roof
        for i in range(9):
            a0=-8.0+16.0*i/9; a1=-8.0+16.0*(i+1)/9
            hh=lambda a: EAVE+(TOTAL-EAVE)*math.cos(a/8.3*math.pi/2)**0.8
            s.B.g.triangle('wall',P(s.T(0,v),EAVE),P(s.T(a0,v),hh(a0)),P(s.T(a1,v),hh(a1)))
    s.walls(-2.45,2.45,-16.6,-15.2,0,3.1); s.box(-2.6,2.6,-16.75,-15.05,3.1,3.35,mat='roof')
    # Stage 2: openings - 9 high windows/side, side double doors near N, S doors, N 2 windows
    E=((8.0,-15.2),(8.0,15.2)); Wd=((-8.0,15.2),(-8.0,-15.2)); S=((8.0,-15.2),(-8.0,-15.2)); N=((-8.0,15.2),(8.0,15.2))
    for seg in (E,Wd):
        for i in range(9): s.win(seg,0.09+0.082*i,1.15,2.35,3.45)
        s.win(seg,0.90,1.9,0.15,2.5,'door')  # clear of ninth window
    s.win(((-2.45,-16.6),(2.45,-16.6)),0.22,1.05,0.35,2.6,'door'); s.win(((-2.45,-16.6),(2.45,-16.6)),0.78,1.05,0.35,2.6,'door')
    s.win(((-2.45,-16.6),(2.45,-16.6)),0.5,1.5,1.1,2.5)
    for t in (0.3,0.7): s.win(N,t,1.1,1.6,2.8)  # no inferred south main-wall windows
    # Stage 3: Deco pilasters, awning, relief sign band, steps
    for i in range(11):
        v=-15.2+3.04*i; s.box(7.95,8.28,v-0.28,v+0.28,0,EAVE+0.25,mat='trim'); s.box(-8.28,-7.95,v-0.28,v+0.28,0,EAVE+0.25,mat='trim')
    for u in (-6.4,-4.0,4.0,6.4): s.box(u-0.28,u+0.28,-15.48,-15.15,0,EAVE+0.25,mat='trim')
    s.box(-3.1,3.1,-17.15,-16.55,2.75,2.9,mat='accent')  # metal awning
    s.box(-5.2,5.2,-15.52,-15.18,3.12,3.68,mat='trim')  # HIGH SCHOOL GYMNASIUM relief band above vestibule, lettering not modelled
    s.steps(((-2.45,-16.6),(2.45,-16.6)),0.5,w=4.2,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 7.6m from nomination dimensions + photo proportion.",photo_credit="NRHP nomination")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
