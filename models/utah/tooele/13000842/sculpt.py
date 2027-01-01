#!/usr/bin/env python3
"""Lawrence Brothers and Company Store (31 W. Main St., Ophir).
Evidence: 1874 1.5-story rectangular granite stone store 26x60ft narrow end to Main Street, facade one story / rear two levels on slope, iron shutters facade+rear, simple gable roof replaced 1987, rock-faced rubble side/rear, squared masonry facade, historic signboard false front later stepped cornice, square window north gable. NPS Text Sec.7 viewed; Photos not digitized.
MATCH: REASSIGNED: all candidates >114m from NRHP point (point north of Main St cluster); chosen ad0b3de7 (114.5m, 123.5m2 20x11m) size convergence 26x60ft=7.9x18.3m/145m2 and Main St Ophir alignment west of Reddick/Town Hall records. Identity held, distance flagged.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="13000842"; NAME='Lawrence Brothers and Company Store'; GERS="ad0b3de7-0637-4b5a-a0fe-1a09f145ce41"
ANG=0; EAVE=5.2; TOTAL=7.8
WALL=[0.66, 0.56, 0.44, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.32, 0.3, 0.28, 1]; TEXTURE="ashlar"
ANCHOR=(-112.25783675, 40.3702432)
FOOTPRINTS=[
 {'gersId': 'ad0b3de7-0637-4b5a-a0fe-1a09f145ce41', 'version': 1, 'outline': [[-112.2577438, 40.3702949], [-112.2579518, 40.37025], [-112.2579297, 40.3701909], [-112.2577217, 40.370237], [-112.2577438, 40.3702949]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000cbefd9df7e105cc013b0c2d2652f4440703c444882105cc008ac1c5a642f4440b28a92eb81105cc06e63586a622f44400d3e28837e105cc074620fed632f4440cbefd9df7e105cc013b0c2d2652f4440",-112.25783675,40.3702432)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-9.8,9.8,-5.8,5.7  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(a+2,b-2,c,d,0,5.2); s.roof_gable(a+2,b-2,c,d,5.2,7.8,axis='v',over=0.4)
    # identity: openings/features

    W(((a+2,d),(b-2,d)),[.32],1.3,0.2,3.2,'door'); W(((a+2,d),(b-2,d)),[.68],1.4,0.9,3.4); W(((a+2,d),(b-2,d)),[.5],0.9,5.7,6.8)
    for seg in [((b-2,c),(b-2,d)),((a+2,d),(a+2,c))]: W(seg,[.22,.5,.78],1.0,1.3,3.8)
    W(((a+2,c),(b-2,c)),[.35,.7],1.1,0.2,3.2,'door'); W(((a+2,c),(b-2,c)),[.5],1.0,4.0,5.8)
    # materials/refinement

    s.box(a+1.8,b-1.8,d-0.25,d+0.25,5.2,6.3,mat='trim')
    for u in (a+2.6,b-2.6): s.box(u-0.35,u+0.35,d-0.3,d+0.3,5.2,6.6,mat='trim')
    s.band(a+2,b-2,c,d,4.85,5.2,off=0.14)
    for t in (.18,.82):
        u=a+2+(b-a-4)*t; s.box(u-0.85,u-0.55,d-0.05,d+0.12,0.9,3.4,mat='accent'); s.box(u+0.55,u+0.85,d-0.05,d+0.12,0.9,3.4,mat='accent')
    s.steps(((a+2,d),(b-2,d)),0.32,w=1.8,top=0.4,n=3)
    # Stage 5: squared granite false-front, signboard/stepped cornice, iron shutters, rear level
    s.walls(a+1.75,b-1.75,d-0.55,d+0.3,0,6.15); s.box(a+1.45,b-1.45,d-0.65,d+0.45,6.15,6.75,mat='trim')
    s.box(a+3.2,b-3.2,d-0.65,d+0.45,6.75,7.25,mat='trim')
    W(((a+1.75,d+0.3),(b-1.75,d+0.3)),[.32],1.35,0.2,3.25,'door'); W(((a+1.75,d+0.3),(b-1.75,d+0.3)),[.68],1.45,0.9,3.45)
    W(((a+1.75,d+0.3),(b-1.75,d+0.3)),[.5],0.95,5.0,6.0)
    for t in (.18,.82):
        u=a+2+(b-a-4)*t; s.box(u-1.0,u-0.62,d+0.28,d+0.48,0.85,3.5,mat='accent'); s.box(u+0.62,u+1.0,d+0.28,d+0.48,0.85,3.5,mat='accent')
    for seg in [((b-2,c),(b-2,d)),((a+2,d),(a+2,c))]: W(seg,[.36,.64],0.98,1.3,3.8)
    s.box(a+2,b-2,c-0.9,c+0.3,0,2.4,mat='trim'); W(((a+2,c-0.9),(b-2,c-0.9)),[.3,.7],1.05,0.5,2.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2m, ridge 7.8 from Sec.7 proportions; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
