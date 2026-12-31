#!/usr/bin/env python3
"""Watt, W. H., Building (83000281), 120 N. Main St., Hailey, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-2).
Two-story brick commercial building, vertical massing, steeply pitched street-facing gable with patterned metal siding in gable, one-story gabled rear section, three-bay front, central entrance flanked by large sash with Queen Anne upper lights and segmental arches, c.1968 two-story porch with turned posts and balcony, Carbonate St side windows/doors, chimney at junction. Photo: view from west.
MATCH: REJECTED top candidate ce57677f merged Main St block (2299m2, Rialto grouping) and 8fd1cbfb annex block; chosen 452e0c7d (7.5m, 26.0x5.6m narrow lot-filling plan matching documented lot + 2-story front/1-story rear) by plan convergence; assumptive flag.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 119deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83000281"; NAME='Watt, W. H., Building'; GERS="452e0c7d-6146-4055-b9c2-69176414402f"
ANG=119; EAVE=7.8; TOTAL=11.2
x0,x1,y0,y1=(-2.8, 2.8, -13, 13)
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.35, 0.32, 0.3, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-114.315734275,43.520568125)
FOOTPRINTS=[
 {'gersId': '452e0c7d-6146-4055-b9c2-69176414402f', 'version': 1, 'outline': [[-114.3156104, 43.5206472], [-114.315892, 43.520533], [-114.3158582, 43.5204891], [-114.3155765, 43.5206032], [-114.3156104, 43.5206472]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c291f6f532945cc082604491a4c245405b44149337945cc090be49d3a0c2454019cb4f0537945cc0553607639fc24540b7b8c66732945cc0b2182b20a3c24540c291f6f532945cc082604491a4c24540",-114.315734275,43.520568125)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,8))
    s.walls(x0,x1,3,13,0,EAVE); s.roof_gable(x0,x1,3,13,EAVE,TOTAL,axis='v',over=0.38,gable='trim')  # patterned gable read
    s.B.c=tuple(T(0,-5)); s.walls(x0,x1,-13,3,0,3.9); s.roof_gable(x0,x1,-13,3,3.9,6.3,axis='v',over=0.35)  # 1-story rear
    s.B.c=tuple(T(0,8))
    F=((-2.8,13),(2.8,13))
    for u in (-2.8,-0.95,0.95,2.8): s.box(u-0.22,u+0.22,12.92,13.24,0,EAVE,mat='trim')  # 3-bay piers
    s.win(F,0.5,1.3,0.15,3.15,'door')
    for t in (0.165,0.835):  # large sash, Queen Anne upper lights, segmental arches
     s.win(F,t,1.25,0.65,3.3,'arch')
     s.box(-2.8+5.6*t-0.62,-2.8+5.6*t+0.62,13.02,13.16,2.55,2.68,mat='trim')
    for t in (0.165,0.5,0.835):
     s.win(F,t,1.05,4.65,7.05,'arch')
     s.box(-2.8+5.6*t-0.52,-2.8+5.6*t+0.52,13.02,13.16,6.25,6.37,mat='trim')
    s.win(F,0.5,0.8,8.35,9.65,'arch')  # gable light seated in gable
    for seg in (((-2.8,13),(-2.8,3)),((2.8,3),(2.8,13))):  # upper side sash only on 2-story front section
     for t in (0.3,0.7): s.win(seg,t,0.95,4.65,6.85,'arch')
     for t in (0.3,0.7): s.win(seg,t,0.95,1.1,3.0,'arch')
    s.B.c=tuple(T(0,-5))
    for seg in (((-2.8,3),(-2.8,-13)),((2.8,-13),(2.8,3))):  # rear windows seated on rear walls, none floating over roof
     for t in (0.22,0.5,0.78): s.win(seg,t,0.95,1.05,2.95,'arch')
    s.win(((2.8,-13),(-2.8,-13)),0.5,1.0,1.05,2.95,'arch')
    s.B.c=tuple(T(0,8))
    # two-story porch/balcony: deck on turned posts, balcony rail + upper posts to shed roof
    s.box(-2.9,2.9,13,14.75,3.55,3.82,mat='roof')
    s.box(-2.9,2.9,13,14.75,0,0.22,mat='trim')
    for u in (-2.6,0,2.6):
     s.column(u,14.5,0.22,3.58,0.11); s.column(u,14.5,3.82,6.55,0.1)
    s.roof_shed_v(-2.95,2.95,12.95,14.9,7.05,6.55,over=0.1)
    s.rail(((-2.85,14.68),(2.85,14.68)),3.85,4.75,n=9)
    s.rail(((-2.85,14.68),(2.85,14.68)),0.25,1.0,n=9)
    s.chimney(0,3,6.0,8.4,0.7)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 11.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
