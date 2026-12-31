#!/usr/bin/env python3
"""Haun, T. S., House (73000759), Main St., Jetmore.
Evidence: 1879 small two-story hand-hewn yellow limestone house, approx 18ft wide x 25ft deep, simple gable roof (wood then asbestos shingles), plain board cornice, rectangular windows stone sills/lintels, east front (photo): 2 upper windows, door+window below, attached one-story stone wing with large opening, round vents, plaque, small chimney on rear slope. One photo viewed.
MATCH: Chosen defd1b93 73.9m2 L-shaped 6.3m deep x 13.3m N-S, dist35.2 score4.8, next candidate 161m away. Depth matches 25ft approx, total width = house+attached wing in photo. identity_held: assumptive, dist>25m; nearest by >125m and form convergence. Wing side modelled per footprint L (south lobe) vs photo right-hand wing - flagged gap.
Frame: u at 0deg, U -3.31..3.02, V -5.16..8.1 from footprint outline; anchor=ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="73000759"; NAME='Haun, T. S., House'; GERS="defd1b93-85fc-49b4-ba89-322a39f327ab"
ANG=0; EAVE=5.6; TOTAL=8.2
U0=-3.31; U1=3.02; V0=-5.16; V1=8.1; W=U1-U0; D=V1-V0
WALL=[0.72, 0.62, 0.42, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.22, 0.2, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-99.89724037777778,38.08328774444445)
FOOTPRINTS=[{'gersId': 'defd1b93-85fc-49b4-ba89-322a39f327ab', 'version': 1, 'outline': [[-99.8972059, 38.083361], [-99.8972781, 38.083361], [-99.8972781, 38.0832857], [-99.8972625, 38.0832857], [-99.8972625, 38.0832411], [-99.897243, 38.0832411], [-99.8972137, 38.0832427], [-99.8972137, 38.0832857], [-99.8972059, 38.0832857], [-99.8972059, 38.083361]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a000000cf914bd26bf958c08461c092ab0a4340b0ba1f016df958c08461c092ab0a4340b0ba1f016df958c0bbdc161ba90a4340575bb1bf6cf958c0bbdc161ba90a4340575bb1bf6cf958c06f17f5a4a70a43402864e76d6cf958c06f17f5a4a70a43407bc102f36bf958c0bc1061b2a70a43407bc102f36bf958c0bbdc161ba90a4340cf914bd26bf958c0bbdc161ba90a4340cf914bd26bf958c08461c092ab0a4340",-99.89724037777778,38.08328774444445)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing
    s.walls(U0,U1,-0.23,8.1,0,EAVE)
    s.roof_gable(U0,U1,-0.23,8.1,EAVE,8.2,axis='v',over=0.3)
    s.walls(-1.94,2.34,-5.16,-0.23,0,3.3)
    s.roof_shed_v(-1.94,2.34,-5.16,-0.23,3.05,3.65,over=0.22)
    # Stage 2 openings
    F=((U1,8.1),(U1,-0.23)); Bk=((U0,-0.23),(U0,8.1))
    s.win(F,0.34,0.95,3.5,5.15); s.win(F,0.62,0.95,3.5,5.15)
    s.win(F,0.34,1.05,0.15,2.45,'door'); s.win(F,0.62,1.15,0.7,2.45)
    for t in (0.25,0.55,0.85):
        s.win(Bk,t,0.9,0.8,2.4); s.win(Bk,t,0.9,3.5,5.1)
    Wf=((2.34,-0.23),(2.34,-5.16))
    s.win(Wf,0.45,2.3,0.1,2.55,'door'); s.win(Wf,0.82,0.95,0.15,2.3,'door')
    s.win(Wf,0.18,0.55,2.45,3.0,'disc'); s.win(Wf,0.72,0.55,2.45,3.0,'disc')
    # Stage 3 refinement
    s.band(U0,U1,-0.23,8.1,5.35,5.62,mat='trim',off=0.1)
    s.chimney(U0+0.8,6.6,6.8,8.7,0.62)
    s.box(U1,U1+0.12,2.9,4.3,1.15,2.15,mat='accent')
    s.steps(F,0.34,w=1.6,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.2m from nomination dimensions/photo proportion; Overture height None not relied on.",photo_credit="NRHP nomination text/photos")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
