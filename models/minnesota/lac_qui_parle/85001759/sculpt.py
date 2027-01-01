#!/usr/bin/env python3
"""Lac qui Parle County Courthouse (85001759), 600 6th St., Madison, Minnesota.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README for text-only/not-digitized labels). 1899 Victorian Romanesque courthouse, symmetrical nine-bay facade, hipped asphalt-shingle roof, central clock/bell tower with steep pyramidal spire and arched belfry, projecting gables at outer bays, small gabled dormers above 3rd/7th bays, round-arched second-story windows, rectangular first-story windows, stone sills/beltcourses, recessed double-door entrance in large brick arch with Court House banner, stone basement. Front south.
MATCH: score 39.3 dist 0.7m, margin 31.1 over west jail candidate; 39.7x17.4m fits nine-bay courthouse. Identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 39.7m, v north depth 17.4m, rooted in Overture footprint bbox 39.7x17.4m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001759"; NAME='Lac qui Parle County Courthouse'; GERS="a98a55f7-0058-4156-be8d-d50d730a3276"
ANG=0.0; EAVE=10.5; TOTAL=13.0; W=39.68; D=17.44
U0=-19.49; U1=20.18; V0=-5.95; V1=11.49
WALL=[0.48, 0.26, 0.2, 1]; ROOF=[0.35, 0.36, 0.38, 1]; ACCENT=[0.18, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-96.19314418,45.01507125)
FOOTPRINTS=[
 {'gersId': 'a98a55f7-0058-4156-be8d-d50d730a3276', 'version': 4, 'outline': [[-96.1931533, 45.0150174], [-96.193153, 45.015026], [-96.192893, 45.0150212], [-96.1928877, 45.015166], [-96.1933862, 45.0151752], [-96.1933919, 45.0150217], [-96.1931533, 45.0150174]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000054a7a89f5c0c58c07bef1417ec814640f487669e5c0c58c07b4b395fec81464026a8e15b580c58c0935ff536ec8146403ed3a645580c58c06d01a1f5f0814640db1f8370600c58c0eadacd42f1814640ec736b88600c58c07b1d273bec81464054a7a89f5c0c58c07bef1417ec814640",-96.19314418,45.01507125)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,7.0,over=0.4)
    s.box(-2.6,2.6,V0-0.4,V0+4.6,0,14.2,mat='wall'); s.pyramid(0,V0+2.1,3.1,2.9,14.2,19.5)
    # STAGE2 openings/features
    Sf=((U0,V0),(U1,V0)); Nf=((U1,V1),(U0,V1)); Ef=((U1,V0),(U1,V1)); Wf=((U0,V1),(U0,V0))
    ts=[(i+0.5)/9 for i in range(9)]
    for t in ts:
     if abs(t-0.5)>0.01: s.win(Sf,t,1.15,1.4,4.2); s.win(Sf,t,1.25,5.6,8.8,'arch')
    for t in ts: s.win(Nf,t,1.15,1.4,4.2); s.win(Nf,t,1.25,5.6,8.8,'arch')
    for f in (Ef,Wf):
     for t in (0.25,0.5,0.75): s.win(f,t,1.15,1.4,4.2); s.win(f,t,1.25,5.6,8.8,'arch')
    s.win(Sf,0.5,2.6,0.2,4.6,'arch')
    for u in (-1.2,0,1.2): s.win(((u-0.5,V0-0.42),(u+0.5,V0-0.42)),0.5,0.75,11.2,13.8,'arch')
    # STAGE3 materials/refinement
    s.dormer(U0+W*2.5/9,V0+0.8,'S',10.7,w=2.2,h=1.8,depth=1.8); s.dormer(U0+W*6.5/9,V0+0.8,'S',10.7,w=2.2,h=1.8,depth=1.8)
    s.band(U0,U1,V0,V1,5.0,5.35,mat='trim',off=0.08); s.band(U0,U1,V0,V1,9.9,10.3,mat='trim',off=0.1)
    s.box(U0,U1,V0,V1,0,1.1,mat='accent')
    s.win((( -0.6,V0-0.45),(0.6,V0-0.45)),0.5,1.0,15.0,16.0,'disc')
    s.column(0,V0+2.1,19.5,21.2,0.05,mat='trim')
    s.chimney(U0+1.0,(V0+V1)/2,11.5,14.0,0.9)
    s.steps(((U0,V0),(U1,V0)),0.5,w=3.2,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5m/total 13.0m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
