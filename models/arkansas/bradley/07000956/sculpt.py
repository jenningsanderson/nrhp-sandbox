#!/usr/bin/env python3
"""Hermitage City Hall and Jail (07000956), 112 S. Oak St., Hermitage.
Evidence: NPS nomination Section 7 read; Photos PDF not digitized (placeholder), nomination photos in Text PDF viewed where noted. c.1945 small rectangular Plain-Traditional city hall & jail, large yellow brick, continuous brick foundation, gable roof asphalt shingles with exposed rafter tails and rectangular false front on east front. Front: wood door (3 recessed panels below, 3 vertical panes above), small shed-roof porch on two metal posts, concrete step/sidewalk, rectangular screened attic vent above entrance. Front portion 3/1 double-hung wood windows: two each on south and north sides toward front, wire mesh. Rear jail portion: no side fenestration, rear/west two barred window openings, wood-board gable with rectangular louvered vent. Photo viewed (false front, side windows).
MATCH: nearest 8.3 m, score 31.7, margin 27.0 over next candidate 35.3 m north; 14.0x9.2 m rectangle east front to Oak St fits small hall/jail. Assumptive identity_held, confidence moderate-high. Overture height 2.62 m disregarded (false front/gable taller in photo). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 2 deg, v perpendicular. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="07000956"; NAME="Hermitage City Hall and Jail"; GERS="c613ec6c-5988-4cf2-8c40-61be1a822e31"
ANG=2; EAVE=3.4; TOTAL=5.4
WALL=[0.76, 0.64, 0.38, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE="brick"
ANCHOR=(-92.17338298,33.45097138)
FOOTPRINTS=[
 {'gersId': 'c613ec6c-5988-4cf2-8c40-61be1a822e31', 'version': 4, 'outline': [[-92.1734562, 33.4509278], [-92.1733061, 33.4509323], [-92.1733098, 33.451015], [-92.1734598, 33.4510104], [-92.1734562, 33.4509278]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000769208e8190b57c0baed8c00b8b94040a1ec7772170b57c0e39a4c26b8b94040e2c4fc81170b57c0b28009dcbab94040ed0a22f7190b57c0f41373b5bab94040769208e8190b57c0baed8c00b8b94040",-92.17338298,33.45097138)
T,_th=uv_transform(ANG)
def seg(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: rectangular block + gable roof + false front
    s.walls(-7,7,-4.6,4.6,0,3.4); s.roof_gable(-7,7,-4.6,4.6,3.4,5.2,axis='u',over=0.35)
    s.box(6.7,7.15,-4.6,4.6,3.4,5.4,mat='wall')
    # Stage 2: openings
    F=seg(7,-4.6,7,4.6); S=seg(7,-4.6,-7,-4.6); N=seg(-7,4.6,7,4.6); W=seg(-7,4.6,-7,-4.6)
    s.win(F,0.5,1.1,0.25,2.55,'door'); s.win(F,0.5,0.9,3.9,4.7)
    for t in (0.18,0.38): s.win(S,t,1.1,1.1,2.7); s.win(N,1-t,1.1,1.1,2.7)
    for t in (0.22,0.78): s.win(W,t,1.0,1.3,2.7)
    s.win(W,0.5,0.9,3.9,4.7)
    # Stage 3: entry porch, posts, step, rafter-tail band
    s.box(7,8.5,-1.4,1.4,2.85,3.05,mat='roof')
    for v in (-1.2,1.2): s.column(8.3,v,0.15,2.85,0.07,mat='accent')
    s.steps(F,0.5,w=1.8,top=0.25,n=1)
    s.band(-7,7,-4.6,4.6,3.25,3.45,mat='trim',off=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.4m inferred from nomination form, storeys and photo proportion; Overture height 2.618291139602661 not used directly.",photo_credit="NRHP nomination Text PDF photos (Photos PDF not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
