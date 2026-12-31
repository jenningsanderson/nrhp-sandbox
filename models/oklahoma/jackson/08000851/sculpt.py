#!/usr/bin/env python3
"""Wichita Falls & Northwestern Railroad Passenger Depot (08000851), 523 S. Main St., Altus.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok3-5 (see README for text-only flags). 1909-10 one-story brick Prairie School depot, concrete foundation, moderate hipped asbestos-shingle roof (orig ceramic tile) with south cross gable, east outdoor platform under dropped hipped roof, wide boxed eaves with triangular knee supports, brick slope chimneys SW, false half-timbering in south bay gable, flat-arched window headers, round-arched door headers, boarded openings. Photos viewed.
MATCH: REJECTED cand0 2321.9m2 merged polygon 15.1m; chosen cand1 score 16.3 dist 23.7m area 633 L-plan - identity_held, footprint includes platform. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 26.9m, v north depth 26.4m, front generally south (-v) unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="08000851"; NAME="Wichita Falls & Northwestern Railroad Passenger Depot"; GERS="c63e185a-6214-4f73-9a50-dfcd86003d54"
ANG=0; EAVE=4.4; TOTAL=6.6; W=26.9; D=26.4
WALL=[0.58, 0.34, 0.28, 1]; ROOF=[0.55, 0.5, 0.46, 1]; ACCENT=[0.32, 0.28, 0.25, 1]; TEXTURE="brick"
ANCHOR=(-99.33426780,34.63230584)
FOOTPRINTS=[
 {'gersId': 'c63e185a-6214-4f73-9a50-dfcd86003d54', 'version': 4, 'outline': [[-99.3341703, 34.6323151], [-99.3341719, 34.6324188], [-99.3344643, 34.6324157], [-99.3344606, 34.6321796], [-99.3342176, 34.6321821], [-99.3342196, 34.6323145], [-99.3341703, 34.6323151]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000d972d30b63d558c02ca281b3ef504140806f891263d558c013b06719f35041407d8bf3dc67d558c00d7d66fff25041403cb36ecd67d558c06499d942eb504140d96f37d263d558c0ed4ed257eb504140a9eb9ada63d558c0af2479aeef504140d972d30b63d558c02ca281b3ef504140",-99.33426780,34.63230584)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2,-D2),(-W2,-D2)); Bk=((-W2,D2),(W2,D2)); Lf=((-W2,D2),(-W2,-D2)); Rt=((W2,-D2),(W2,D2))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-W2,4,-D2,D2,0,EAVE); s.roof_hip(-W2,4,-D2,D2,EAVE,TOTAL,inset=6,over=0.8)
    s.walls(4,W2,-8,8,0,3.4); s.roof_hip(4,W2,-8,8,3.4,4.7,inset=3.5,over=0.7)
    #STAGE2
    for t in (.15,.32,.5,.68,.85): s.win(F,t,1.2,1.1,3.2); s.win(Bk,t,1.2,1.1,3.2)
    s.win(F,0.5,1.5,0.2,3.1,'door'); s.win(Rt,0.5,1.5,0.2,3.1,'door')
    for t in (.25,.5,.75): s.win(Lf,t,1.2,1.1,3.2)
    #STAGE3
    s.brackets(F,EAVE-0.25,n=13); s.brackets(Bk,EAVE-0.25,n=13); s.brackets(Lf,EAVE-0.25,n=11)
    s.dormer(-5,-D2+3.2,'S',4.9,w=3.2,h=1.5,depth=2.2)
    s.chimney(-8,-5,5.6,7.6,0.85); s.chimney(-8,4,5.6,7.6,0.85)
    s.box(4,W2,-8.4,8.4,0,0.35,mat='trim')

    #STAGE5 fix: half-timbered south gable, boarded openings, platform knee supports
    for du in (-1.2,-0.4,0.4,1.2): s.box(-5+du-0.11,-5+du+0.11,-D2-0.16,-D2,4.55,6.15,mat='accent')  # half-timber studs
    s.box(-6.6,-3.4,-D2-0.16,-D2,5.25,5.48,mat='accent'); s.box(-6.6,-3.4,-D2-0.16,-D2,4.55,4.78,mat='accent')
    for t in (0.32,0.68): s.win(F,t,1.35,1.0,3.3,mat='roof')  # boarded openings
    for v in (-7,-3.5,0,3.5,7): s.column(W2-0.5,v,0.35,3.35,0.16)  # platform roof supports
    for v in (-7,0,7): s.box(W2-1.1,W2-0.15,v-0.14,v+0.14,2.75,3.4,mat='trim')  # knee braces
    s.box(-9,1,-D2-0.22,-D2,3.55,4.05,mat='trim')  # station sign band, lettering not modelled

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 6.6m from nomination form, story count and photo proportion; Overture height noted in README where present.",photo_credit="NRHP nomination Photos PDF / Section 7 (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
