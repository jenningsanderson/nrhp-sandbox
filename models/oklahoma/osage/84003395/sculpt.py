#!/usr/bin/env python3
"""Osage County Courthouse (84003395), 6th and Grandview Sts., Pawhuska.
Evidence read/viewed: Section 7 + photo: Osage County Courthouse Neo-Classical Revival concrete slabs like faced stone, steep hill long concrete stairs with post lamps, pedimented portico two pairs fluted Corinthian columns modillions, pilasters flanking doorway, large paired window with sidelights/toplight above front door, attic story above metal frieze/projecting cornice, flat roof, 1/1 wood sash, stepped facades.
MATCH: score 47.5 dist 17.5m area 645.2m2 name-sim 1.00 'Osage County Courthouse' extents 28.5x22.7m, margin 32.7. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 28.5m at 166.3deg, v depth 22.7m, front facade at -v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="84003395"; NAME='Osage County Courthouse'; GERS="1445c393-7f0c-43f4-9339-614d0f380df3"
ANG=166.3; EAVE=12.0; TOTAL=13.2; W=28.5; D=22.7
WALL=[0.78, 0.74, 0.66, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.2, 0.2, 0.22, 1]; TEXTURE="ashlar"
ANCHOR=(-96.34107846,36.66479218)
FOOTPRINTS=[
 {'gersId': '1445c393-7f0c-43f4-9339-614d0f380df3', 'version': 2, 'outline': [[-96.3409305, 36.6648477], [-96.3412394, 36.6649085], [-96.3413004, 36.6647089], [-96.3409915, 36.6646481], [-96.3409305, 36.6648477]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005fed28ced11558c01129bcba19554240d4c6c7ddd61558c08d2ac3b81b5542402607a2ddd71558c0196e652e15554240b22d03ced21558c09d6c5e30135542405fed28ced11558c01129bcba19554240",-96.34107846,36.66479218)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE-0.3,EAVE,mat='roof')  # flat roof
    s.band(-W2,W2,-D2,D2,EAVE-0.15,TOTAL,mat='wall',off=0.1)  # parapet
    # Stage 2: openings/features (bay rhythm from evidence)
    F=((-W2,-D2),(W2,-D2)); Bk=((W2,D2),(-W2,D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
    for t in (0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875): s.win(F,t,1.05,0.95,3.05,'rect')
    for t in (0.167, 0.333, 0.5, 0.667, 0.833): s.win(Lf,t,0.95,0.95,3.05,'rect'); s.win(Rt,t,0.95,0.95,3.05,'rect')
    for t in (0.167, 0.333, 0.5, 0.667, 0.833): s.win(Bk,t,0.95,0.95,3.05,'rect')
    for t in (0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875): s.win(F,t,1.05,4.95,7.05,'rect')
    for t in (0.167, 0.333, 0.5, 0.667, 0.833): s.win(Lf,t,0.95,4.95,7.05,'rect'); s.win(Rt,t,0.95,4.95,7.05,'rect')
    for t in (0.167, 0.333, 0.5, 0.667, 0.833): s.win(Bk,t,0.95,4.95,7.05,'rect')
    for t in (0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875): s.win(F,t,1.05,8.95,11.05,'rect')
    for t in (0.167, 0.333, 0.5, 0.667, 0.833): s.win(Lf,t,0.95,8.95,11.05,'rect'); s.win(Rt,t,0.95,8.95,11.05,'rect')
    for t in (0.167, 0.333, 0.5, 0.667, 0.833): s.win(Bk,t,0.95,8.95,11.05,'rect')
    s.win(F,0.5,1.7,0.2,3.0,'door')  # principal entry
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE-0.12,mat='trim',off=0.08)  # cornice/eave band
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,0,0.45,mat='trim')  # foundation plinth
    for u in (-4.6,-3.4,3.4,4.6): s.column(u,-D2-2.6,1.0,10.6,0.42)  # two pairs Corinthian columns
    s.box(-6.2,6.2,-D2-3.2,-D2,10.6,11.3,mat='trim')  # portico entablature
    s.prism([(-6.2,-D2-3.2),(6.2,-D2-3.2),(0,-D2-3.2)],11.3,11.31,mat='trim')
    s.box(-6.2,6.2,-D2-3.2,-D2,0,1.0,mat='trim'); s.steps(F,0.5,w=7.0,top=1.0,n=6)  # long entrance stairs (simplified)
    s.band(-W2,W2,-D2,D2,10.9,11.7,mat='trim',off=0.16)  # frieze/cornice below attic
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12.0m/total 13.2m from nomination stories/dimensions + photo proportion; Overture height 6.236876010894775 noted, not used as total.",photo_credit="NRHP nomination Photos PDF / cited sources in docstring")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
