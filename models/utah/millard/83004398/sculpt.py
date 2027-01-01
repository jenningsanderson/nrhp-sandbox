#!/usr/bin/env python3
"""Thuesen-Petersen House (260 W. Center St., Scipio).
Evidence: Type IV pair house indented facade porch, locally fired yellow brick common bond, originally one story straight gable, distinctive second story added 1887 as gabled room over each of three bays, paired stove chimneys ridge, Greek Revival/Victorian mix. NPS Text Sec.7 + Photos viewed.
MATCH: Point-in-footprint score 90, 198.3m2; strong match.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="83004398"; NAME='Thuesen-Petersen House'; GERS="9689af32-890c-483c-8bab-6b7b68fa0c6d"
ANG=0; EAVE=6.2; TOTAL=8.8
WALL=[0.84, 0.64, 0.34, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.45, 0.3, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-112.104319975, 39.2415095)
FOOTPRINTS=[
 {'gersId': '9689af32-890c-483c-8bab-6b7b68fa0c6d', 'version': 2, 'outline': [[-112.1044084, 39.2414499], [-112.1042262, 39.241455], [-112.1042316, 39.2415691], [-112.1044137, 39.241564], [-112.1044084, 39.2414499]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005fdb91a0ae065cc0ad0f90d4e79e4340ba185ea4ab065cc0543a58ffe79e43406d4d04bbab065cc0b11c7cbceb9e434047b0ccb6ae065cc00af2b391eb9e43405fdb91a0ae065cc0ad0f90d4e79e4340",-112.104319975,39.2415095)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-8.1,8.1,-6.6,6.6  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(a,b,c,d,0,3.6); s.walls(a,b,c+2,d,3.6,6.2)
    for u0,u1 in [(a,a+5.2),(a+5.2,b-5.2),(b-5.2,b)]:
        s.roof_gable(u0,u1,c+2,d,6.2,8.8,axis='v',over=0.4)
    # identity: openings/features

    W(((a,c),(b,c)),[.18,.5,.82],1.1,1.1,3.4); W(((a,c),(b,c)),[.5],1.15,0,2.9,'door')
    W(((a,c+2),(b,c+2)),[.18,.5,.82],1.05,4.3,6.0)
    for seg in [((b,c),(b,d)),((a,d),(a,c)),((b,d),(a,d))]:
        W(seg,[.3,.7],1.0,1.1,3.4); W(seg,[.3,.7],1.0,4.3,6.0)
    # materials/refinement

    s.roof_hip(a+4.5,b-4.5,c-0.3,c+2.2,3.4,4.3,1.0,over=0.3)
    for u in (a+5.2,0,b-5.2): s.column(u,c+0.2,0,3.4,0.13)
    s.band(a,b,c,d,3.45,3.75,off=0.12)
    s.chimney(a+4,0,7.8,9.2,0.75,mat='accent'); s.chimney(b-4,0,7.8,9.2,0.75,mat='accent')
    s.steps(((a,c),(b,c)),0.5,w=1.8,top=0.5,n=3)
    # Stage 5: two-story indented porch columns + balcony, paired chimneys seated, tall sash
    for u in (a+5.2,0,b-5.2):
        s.column(u,c+0.25,3.55,6.05,0.13)
    s.box(a+4.4,b-4.4,c-0.1,c+2.15,3.45,3.7,mat='trim')
    s.rail(((a+4.7,c+0.25),(b-4.7,c+0.25)),3.7,4.6,n=13)
    W(((a,c),(b,c)),[.34,.66],1.0,1.1,3.4); W(((a,c+2),(b,c+2)),[.34,.66],0.95,4.3,6.0)
    for seg in [((b,c),(b,d)),((a,d),(a,c))]: W(seg,[.5],0.95,1.1,3.4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m two stories, gable ridges 8.8 from photos; Overture ML 5.5 approx.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
