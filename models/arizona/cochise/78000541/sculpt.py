#!/usr/bin/env python3
"""Pearce General Store (78000541), Ghost Town and Pearce Rd., Pearce.
Evidence read/viewed: Rectangular single-story adobe store, documented 180x45ft, gabled roof, boomtown facade on east end in pressed metal with finials, shed-roof porch across facade, double-door entry flanked by large arched windows and pressed-metal pilasters, brick chimney on side (photos), 20-22in adobe walls. Photos 1,2,5 viewed.
MATCH: Only candidate within 370m, 29.0m away, 43.2x9.7m long-thin shape convergent with documented 180x45ft proportions (footprint shorter, possibly partial). Score 11.0, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 43.2m at 0.7deg, v depth 9.7m, modelled block offset (-4.3,-1.0) within footprint; openings sit on modelled walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78000541"; NAME='Pearce General Store'; GERS="e450cbd2-7780-4394-95e9-f7d5164fc955"
ANG=0.7; EAVE=3.9; TOTAL=5.6; W=43.2; D=9.7; OX=-4.3; OY=-1.0
WALL=[0.8, 0.7, 0.56, 1]; ROOF=[0.6, 0.58, 0.55, 1]; ACCENT=[0.45, 0.38, 0.3, 1]; TEXTURE="adobe"
ANCHOR=(-109.82148476,31.90495624)
FOOTPRINTS=[
 {'gersId': 'e450cbd2-7780-4394-95e9-f7d5164fc955', 'version': 1, 'outline': [[-109.8213025, 31.9049932], [-109.8217594, 31.9049885], [-109.8217582, 31.9049008], [-109.8213012, 31.9049055], [-109.8213025, 31.9049932]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e0675c3890745bc0361a65a2ade73f408f0bbdb497745bc090c18a53ade73f40128eb4af97745bc0ce1f2e94a7e73f40988ae83290745bc0757808e3a7e73f40e0675c3890745bc0361a65a2ade73f40",-109.82148476,31.90495624)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+OX,D2+OY),(W2+OX,D2+OY)); Bk=((W2+OX,-D2+OY),(-W2+OX,-D2+OY))
Lf=((-W2+OX,-D2+OY),(-W2+OX,D2+OY)); Rt=((W2+OX,D2+OY),(W2+OX,-D2+OY))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # stage 5: documented 180x45ft (54.9x13.7m) centred on footprint anchor; footprint too-small
    s.walls(OX-27.45,OX+27.45,OY-6.85,OY+6.85,0,EAVE)
    s.roof_gable(OX-27.45,OX+27.45,OY-6.85,OY+6.85,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features on modelled walls
    EF=((OX+27.45,OY-6.85),(OX+27.45,OY+6.85)); F=((OX-27.45,OY+6.85),(OX+27.45,OY+6.85)); Bk=((OX+27.45,OY-6.85),(OX-27.45,OY-6.85)); Lf=((OX-27.45,OY-6.85),(OX-27.45,OY+6.85))
    s.win(EF,0.5,1.7,0.2,2.9,'door')
    s.win(EF,0.18,1.5,0.7,2.9,'arch'); s.win(EF,0.82,1.5,0.7,2.9,'arch')
    for t in (0.08,0.2,0.32,0.44,0.56,0.68,0.8,0.92):  # narrow arched side windows, regular rhythm
        s.win(F,t,0.9,1.0,2.9,'arch'); s.win(Bk,t,0.9,1.0,2.9,'arch')
    s.win(Lf,0.5,1.05,0.2,2.5,'door')
    # Stage 3: materials/refinement (porches attached, documented features only)
    # boomtown false front at east end + attached shed porch across east facade
    s.box(OX+27.23,OX+27.51,OY-6.85,OY+6.85,EAVE,TOTAL+1.15,mat='accent')  # boomtown facade
    for v in (OY-6.6,OY+6.6): s.column(OX+27.4,v,TOTAL+1.1,TOTAL+1.75,0.11,mat='accent')
    for v in (OY-4.6,OY-1.55,OY+1.55,OY+4.6):  # pressed-metal pilasters on east facade
        s.box(OX+27.45,OX+27.72,v-0.28,v+0.28,0,EAVE,mat='accent')
    s.box(OX+27.45,OX+29.55,OY-6.45,OY+6.45,0,0.25,mat='trim')
    for v in (-5.5,-2.75,0,2.75,5.5): s.column(OX+29.3,OY+v,0.25,3.05,0.12)
    s.roof_shed_u(OX+27.45,OX+29.7,OY-6.55,OY+6.55,3.55,3.05,over=0.12)
    s.chimney(OX-9,OY+7.1,0,TOTAL+0.7,0.95,mat='accent')  # side brick chimney in photos
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 5.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
