#!/usr/bin/env python3
"""Nettleton House (77000164), 26--30 Central St., Newport.
Evidence: Late-Federal/Greek Revival two-storey brick core 26x40ft on stone/brick foundation, clapboarded brick-nogged gable ends, straight pitched roof wide protruding cornice returning at gables, two end chimneys below ridge, 2/2 sash lowered first-storey sills, rear ell. Photo: brick long facade 4-5 bays, small columned entry porch right-of-center, tall end chimneys, gable end left with 2 windows/floor.
MATCH: assumptive identity_held: nearest 17.9m score22.1, footprint named 'Newport Historical Society Museum' (Nettleton House museum use) 115.7m2 12.9x9.2m vs nomination 12.2x7.9m converge; Opera House rejected by name. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 53.1deg from east; explicit individual dimensions, no generator."""
import sys
from pathlib import Path
REF="77000164"; NAME="Nettleton House"; GERS="3cd59209-6fa5-4055-9ad8-070e5393731b"
ANG=53.1; EAVE=6.4; TOTAL=9.2
WALL=[0.58, 0.32, 0.26, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="brick"
ANCHOR=(-72.171603525,43.364465275)
FOOTPRINTS=[{'gersId': '3cd59209-6fa5-4055-9ad8-070e5393731b', 'version': 2, 'outline': [[-72.1715111, 43.3644877], [-72.1716015, 43.3645361], [-72.171696, 43.3644429], [-72.1716055, 43.3643944], [-72.1715111, 43.3644877]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000aa59b109fa0a52c0aaa56f88a7ae4540739cdb84fb0a52c00fdb711ea9ae4540a8363811fd0a52c03461a010a6ae45401494a295fb0a52c03b6cc779a4ae4540aa59b109fa0a52c0aaa56f88a7ae4540",-72.171603525,43.364465275)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.1,6.1,-4,4,0,EAVE)
    s.roof_gable(-6.1,6.1,-4,4,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(6.1,8.6,-3,2,0,3.6)
    s.roof_shed_u(6.1,8.6,-3,2,4.6,3.6,over=0.25)
    s.band(-6.1,6.1,-4,4,0,0.7,mat='accent',off=0.08)
    F=((-6.1,4),(6.1,4)); Bk=((6.1,-4),(-6.1,-4))
    s.win(F,0.66,1.2,0.3,3.0,'door')
    for t in (0.12,0.32,0.5,0.85):
        s.win(F,t,1.0,1.1,3.3); s.win(F,t,1.0,3.9,5.9)
    s.win(F,0.66,1.0,3.9,5.9)
    for t in (0.2,0.45,0.7,0.9):
        s.win(Bk,t,1.0,1.1,3.3); s.win(Bk,t,1.0,3.9,5.9)
    for seg in (((-6.1,-4),(-6.1,4)),((6.1,4),(6.1,-4))):
        for t in (0.3,0.7): s.win(seg,t,0.95,1.1,3.3); s.win(seg,t,0.95,3.9,5.9)
    s.chimney(-5.2,0,8.2,10.3,0.9); s.chimney(5.2,0,8.2,10.3,0.9)
    s.box(0.6,3.4,4,5.9,3.25,3.5,mat='roof')
    s.column(0.9,5.6,0.3,3.25,0.1); s.column(3.1,5.6,0.3,3.25,0.1)
    s.rail(((0.9,5.6),(3.1,5.6)),0.3,1.15,n=7)
    s.band(-6.1,6.1,-4,4,6.0,6.4,mat='trim',off=0.12)
    s.steps(F,0.66,w=2.0,top=0.3,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.2m from nomination form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF / substitute noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
