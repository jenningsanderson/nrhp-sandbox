#!/usr/bin/env python3
"""Huntsman, Peter and Jessie, House (155 W. Center, Fillmore).
Evidence: c.1871 two-story central-passage red brick (now painted green) Federal/Classical, sandstone foundation, symmetrical north facade full-width two-story porch rebuilt c.1960, central doors flanked paired 6/6 windows lintels, side gables low roof, brick chimney each gable end, one-story rear addition c.1937. NPS Text Sec.7 + Photos viewed.
MATCH: Nearest 13.8m score 26.2, 194m2; <=25m convergence address/size, identity held.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="94001625"; NAME='Huntsman, Peter and Jessie, House'; GERS="af8594a6-267e-429a-823c-7d7b677af6ef"
ANG=0; EAVE=6.4; TOTAL=8.8
WALL=[0.22, 0.42, 0.28, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-112.3280665, 38.968621999999996)
FOOTPRINTS=[
 {'gersId': 'af8594a6-267e-429a-823c-7d7b677af6ef', 'version': 2, 'outline': [[-112.328135, 38.968548], [-112.327998, 38.968548], [-112.327998, 38.968696], [-112.328135, 38.968696], [-112.328135, 38.968548]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000126bf12900155cc0984d8061f97b4340d1c952ebfd145cc0984d8061f97b4340d1c952ebfd145cc00de2033bfe7b4340126bf12900155cc00de2033bfe7b4340126bf12900155cc0984d8061f97b4340",-112.3280665,38.968621999999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-5.9,5.9,-8.2,8.2  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(a,b,c+2.5,d,0,6.4); s.roof_gable(a,b,c+2.5,d,6.4,8.8,axis='u',over=0.45)
    s.walls(a+1,b-1,c,c+2.5,0,3.4); s.roof_gable(a+1,b-1,c,c+2.5,3.4,5.2,axis='u',over=0.35)
    # identity: openings/features

    W(((a,d),(b,d)),[.5],1.25,0.3,3.2,'door'); W(((a,d),(b,d)),[.5],1.15,3.9,6.2,'door')
    W(((a,d),(b,d)),[.16,.32,.68,.84],1.0,1.2,3.5); W(((a,d),(b,d)),[.16,.32,.68,.84],1.0,4.2,6.2)
    for seg in [((b,c+2.5),(b,d)),((a,d),(a,c+2.5))]:
        W(seg,[.3,.7],1.0,1.2,3.5); W(seg,[.3,.7],1.0,4.2,6.2)
    W(((a+1,c),(b-1,c)),[.3,.7],1.0,1.1,3.0)
    # materials/refinement

    s.box(a,b,d,d+2.4,3.35,3.6,mat='trim'); s.box(a,b,d,d+2.4,6.15,6.4,mat='trim')
    for u in (a+0.4,-2.5,2.5,b-0.4):
        s.column(u,d+2.0,0.3,3.35,0.14); s.column(u,d+2.0,3.6,6.15,0.13)
    s.rail(((a+0.4,d+2.0),(b-0.4,d+2.0)),3.6,4.5,n=14)
    s.chimney(a+0.7,(c+d)/2+1,6.2,9.4,0.85,mat='accent'); s.chimney(b-0.7,(c+d)/2+1,6.2,9.4,0.85,mat='accent')
    s.steps(((a,d),(b,d)),0.5,w=2.0,top=0.5,n=3)
    # Stage 5: saturated green painted brick (above), full-width 2-story porch, paired 6/6 lintels
    s.box(a-0.25,b+0.25,d-0.1,d+2.65,0,0.35,mat='trim')
    for u in (a+0.35,-2.5,0,2.5,b-0.35):
        s.column(u,d+2.25,0.35,3.35,0.15); s.column(u,d+2.25,3.6,6.15,0.14)
    s.rail(((a+0.35,d+2.25),(b-0.35,d+2.25)),0.35,1.25,n=15)
    s.seg((a,d+0.08),(b,d+0.08),3.52,3.78,'trim',0.1); s.seg((a,d+0.08),(b,d+0.08),6.22,6.48,'trim',0.1)
    W(((a,d),(b,d)),[.24,.76],0.95,1.2,3.5); W(((a,d),(b,d)),[.24,.76],0.95,4.2,6.2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m, ridge 8.8 from photos; Overture ML 4.4 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
