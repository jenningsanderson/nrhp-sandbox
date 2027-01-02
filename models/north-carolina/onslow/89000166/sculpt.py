#!/usr/bin/env python3
"""Mattocks, William Edward, House (89000166), 109 Front St., Swansboro.
Evidence: cache-shared NPS Text/Photos PDFs are identical not-digitized placeholders.
Substitute: NC HPO Swansboro Historic District nomination extract + web summaries of the
individual nomination. 1901-1910s 1.5-story Colonial Revival frame house, board-and-batten
siding, three-bay double-pile center-hall plan on full basement, steeply pitched gable roof
with gabled dormers, decorative two-tier back/engaged porch. Similar c.1931 cafe house next
door is a separate footprint, not modelled. Front taken as SE long facade (v=-5.7, u at 32deg),
porch on NW back (+v); colours/chimney/opening counts beyond three-bay front are inference,
no photos viewed.
MATCH identity check: chosen footprint named 'Pogies Fishing Center' in Overture/OSM.
Pogie's was at 107 Front St (2019 chamber directory) and Mattocks House is 107/109 Front St
with listed location 34.687548,-77.117829, essentially this footprint's centroid; the OSM
name is a former occupant of the same house, not a different building. Score 36.5, dist 3.5m,
area 140.7m2, margin 9.8 over next (26.7, 42.9m2). Anchor = footprint ring vertex-mean.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="89000166"; NAME="Mattocks, William Edward, House"; GERS="4d4261f2-4a4b-4f9b-b283-ee3b51061137"
ANG=32.0; EAVE=4.8; TOTAL=7.8
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.32, 0.34, 0.36, 1]; ACCENT=[0.16, 0.22, 0.24, 1]; TEXTURE="wood"
ANCHOR=(-77.117826225,34.6875494)
FOOTPRINTS=[
 {'gersId': '4d4261f2-4a4b-4f9b-b283-ee3b51061137', 'version': 1, 'outline': [[-77.1178025, 34.6876223], [-77.1179163, 34.6875638], [-77.1178499, 34.6874765], [-77.1177362, 34.687535], [-77.1178025, 34.6876223]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c5387f138a4753c00a40ed0104584140950acff08b4753c0ed743117025841408f954eda8a4753c06022de3aff5741408a236afd884753c07ced992501584140c5387f138a4753c00a40ed0104584140",-77.117826225,34.6875494)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.15,6.15,-5.7,4.2,0,EAVE)  # double-pile main block, porch zone +v
    s.roof_gable(-6.15,6.15,-5.7,4.2,EAVE,TOTAL,axis="u",over=0.35)
    s.box(-5.6,5.6,4.2,5.7,2.55,2.8,mat='trim')  # two-tier back porch, lower deck roof
    s.box(-5.6,5.6,4.2,5.7,4.55,4.8,mat='roof')  # upper porch roof under eave
    s.box(-6.3,6.3,-5.85,5.85,0,0.55,mat='trim')  # full-basement plinth
    F=((-6.15,-5.7),(6.15,-5.7)); Bk=((6.15,4.2),(-6.15,4.2))
    E=((6.15,-5.7),(6.15,4.2)); Wd=((-6.15,4.2),(-6.15,-5.7))
    for t in (0.22,0.78): s.win(F,t,1.05,1.15,3.15)  # three-bay front sash
    s.win(F,0.5,1.15,0.55,2.85,'door')
    for t in (0.22,0.5,0.78): s.win(F,t,0.85,3.55,4.55)
    for seg in (E,Wd):
        for t in (0.3,0.7): s.win(seg,t,0.95,1.15,3.05); s.win(seg,t,0.8,3.55,4.5)
    s.win(Bk,0.5,1.1,0.55,2.7,'door'); s.win(Bk,0.5,1.0,2.95,4.5,'door')
    for t in (0.2,0.8): s.win(Bk,t,0.95,1.15,3.0)
    for u in (-5.4,-1.8,1.8,5.4):
        s.column(u,5.55,0.55,2.55,0.11); s.column(u,5.55,2.8,4.55,0.10)
    s.rail(((-5.6,5.62),(5.6,5.62)),2.8,3.75,n=15)
    s.dormer(-3.1,-4.9,'S',4.45,w=1.15,h=1.35,depth=1.5)  # gabled dormers, front slope
    s.dormer(3.1,-4.9,'S',4.45,w=1.15,h=1.35,depth=1.5)
    s.chimney(3.6,-0.75,6.4,8.35,w=0.75)  # inferred interior stack, not documented
    s.band(-6.15,6.15,-5.7,4.2,4.55,4.8,mat='trim',off=0.09)  # eave cornice
    s.steps(((-6.15,-5.7),(6.15,-5.7)),0.5,w=2.2,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8m, ridge 7.8m inferred from documented 1.5 stories on full basement + steeply pitched gable; Overture height null.",photo_credit="NRHP nomination via NC HPO Swansboro district text extract; NPS PDF not digitized, no photos viewed")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
