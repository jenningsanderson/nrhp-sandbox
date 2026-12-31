#!/usr/bin/env python3
"""Tooele Carnegie Library (47 E. Vine St., Tooele).
Evidence: 1911 Classical Revival Carnegie Library long rectangular gable end street temple-form, door centered flanked windows, portico spanning south facade four columns, low-pitch gable fishscale shingles gable, cornice returns wide frieze, painted brick, 1973 west wing joins courthouse not modelled. Photos viewed: south portico pediment, side windows.
MATCH: Nearest 6.2m score 33.8 named Tooele Pioneer Museum 648.9m2 merged library+courthouse complex; library sculpted in east strip, identity held. Dup-GERS vs courthouse flagged.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="84000420"; NAME='Tooele Carnegie Library'; GERS="f8949ba0-d8c9-4206-ba4f-e5a19cd10612"
ANG=0; EAVE=5.2; TOTAL=7.8
WALL=[0.9, 0.84, 0.74, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.45, 0.3, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-112.29734685, 40.5308209)
FOOTPRINTS=[
 {'gersId': 'f8949ba0-d8c9-4206-ba4f-e5a19cd10612', 'version': 2, 'outline': [[-112.2971485, 40.5309588], [-112.297544, 40.5309564], [-112.297544, 40.5307442], [-112.2974356, 40.5307418], [-112.2974356, 40.5308291], [-112.2972633, 40.5308291], [-112.2972617, 40.5307551], [-112.2971421, 40.5307527], [-112.2971485, 40.5309588]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000008d63247b04135cc0ffc23c75f6434440bf47fdf50a135cc00bcd1a61f6434440bf47fdf50a135cc056c50a6def434440a2aa532f09135cc062cfe858ef434440a2aa532f09135cc0ef213c35f243444044f3a55c06135cc0ef213c35f24344409ef6ef5506135cc0b5577ac8ef434440f2704c6004135cc0c16158b4ef4344408d63247b04135cc0ffc23c75f6434440",-112.29734685,40.5308209)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-16.7,17.3,-8.7,15.2  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(7.1,17.3,c+7.5,d,0,5.2); s.roof_gable(7.1,17.3,c+7.5,d,5.2,7.8,axis='v',over=0.55)
    # identity: openings/features

    W(((7.1,c+7.5),(17.3,c+7.5)),[.5],1.5,0.4,3.6,'door'); W(((7.1,c+7.5),(17.3,c+7.5)),[.16,.84],1.15,1.4,4.0)
    for seg in [((17.3,c+7.5),(17.3,d)),((7.1,d),(7.1,c+7.5))]: W(seg,[.22,.45,.68,.88],1.0,1.6,4.2)
    W(((7.1,d),(17.3,d)),[.35,.7],1.0,1.6,4.2)
    # materials/refinement

    s.roof_gable(6.7,17.7,c+5.2,c+7.7,5.2,7.4,axis='v',over=0.35)
    for u in (7.8,10.6,13.8,16.6): s.column(u,c+5.9,0.4,5.2,0.24)
    s.box(6.9,17.5,c+5.4,c+7.6,0,0.45,mat='trim')
    s.band(7.1,17.3,c+7.5,d,4.8,5.25,off=0.2)
    s.seg((7.1,c+7.45),(17.3,c+7.45),5.2,7.4,'trim',0.02)
    s.steps(((7.1,c+7.5),(17.3,c+7.5)),0.5,w=2.4,top=0.5,n=3)
    # Stage 5: solid low-pitch pediment/frieze, fishscale gable, centred door, regular side bays
    s.seg((6.85,c+5.35),(17.55,c+5.35),5.15,7.35,'accent',0.06)
    for t in [.15,.3,.45,.6,.75,.9]:
        u=7.1+10.2*t; s.box(u-0.12,u+0.12,c+5.15,c+5.55,5.3,6.7,mat='trim')
    s.box(6.75,17.65,c+5.25,c+7.75,4.75,5.3,mat='trim')
    for u in (7.8,10.6,13.8,16.6): s.column(u,c+5.85,0.45,4.85,0.27)
    W(((7.1,c+7.5),(17.3,c+7.5)),[.5],1.6,0.4,3.7,'door'); W(((7.1,c+7.5),(17.3,c+7.5)),[.16,.84],1.2,1.35,4.05)
    for seg in [((17.3,c+7.5),(17.3,d)),((7.1,d),(7.1,c+7.5))]: W(seg,[.33,.56,.78],0.98,1.6,4.2)
    s.box(6.8,17.6,c+7.3,c+7.85,4.9,5.45,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2m, ridge 7.8 from photos; Overture ML 5.8 approx.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
