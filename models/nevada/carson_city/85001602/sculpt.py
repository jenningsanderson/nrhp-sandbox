#!/usr/bin/env python3
"""Spence, William, House (308 S. Thompson St., Carson City).
Evidence: William Spence House, 308 S Thompson (1875). NPS Text Section 7 + Photos viewed. 2.5-story brick-veneer Greek Revival side-hall/Italianate, E-W longitudinal axis fronting Thompson (E gable-end entrance), granite foundation, gable roof ridge brick chimney corbelled cap, projecting eaves moulded cornice, two-bay-by-two-bay double pile, sandstone water table/lintels/sills consoles, 2/2 sash, blinds upper, E door three-panel arched light + flat door hood full cornice on elaborate consoles/turned finials, single-bay porch sawn balustrade, S bay of E elevation projecting wood bay four 1/1 sash. Rear barn separate, NOT modelled.
MATCH: Assumptive flagged: top score 33.1, dist 6.9 m (<=25 m), margin 13.0. Footprint 192 m2, 19.2x9.9 m E-W. Accepted.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001602"; NAME="Spence, William, House"; GERS="dbd605d3-8df5-4f09-97e0-181aba7c86ac"
ANG=0; EAVE=6.4; TOTAL=9.2
WALL=[0.68, 0.44, 0.36, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.8, 0.72, 0.58, 1]; TEXTURE="brick"
ANCHOR=(-119.77172999999999,39.162447)
FOOTPRINTS=[
 {'gersId': 'dbd605d3-8df5-4f09-97e0-181aba7c86ac', 'version': 2, 'outline': [[-119.771619, 39.162402], [-119.771619, 39.162492], [-119.771841, 39.162492], [-119.771841, 39.162402], [-119.771619, 39.162402]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000397ea83462f15dc00a67b796c9944340397ea83462f15dc04aeeb089cc944340902dcbd765f15dc04aeeb089cc944340902dcbd765f15dc00a67b796c9944340397ea83462f15dc00a67b796c9944340",-119.77172999999999,39.162447)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    def lintelE(x,y,h,w=1.25):
        s.box(x-0.02,x+0.18,y-w/2,y+w/2,h,h+0.18,mat='accent')
        s.box(x-0.02,x+0.18,y-w/2,y+w/2,h-2.62,h-2.45,mat='accent')
        for dy in (-w/2+0.12,w/2-0.12): s.box(x-0.02,x+0.2,y+dy-0.11,y+dy+0.11,h-0.34,h,mat='accent')
    def shuttersE(x,y,h0,h1):
        for dy in (-0.82,0.82): s.box(x-0.01,x+0.09,y+dy-0.26,y+dy+0.26,h0,h1,mat='accent')
    # Stage 5: water table/lintels/sills/consoles, blinds, hood finials, balustrade
    s.box(-9.8,9.8,-5.2,5.2,0,0.6,mat='trim')
    s.walls(-9.5,7.5,-4.9,4.9,0.6,6.4)
    s.roof_gable(-9.5,7.5,-4.9,4.9,6.4,9.2,axis='u',over=0.55)
    s.walls(7.5,9.3,-4.9,-1.2,0.6,5.8,sides='NES')
    s.roof_hip(7.5,9.3,-4.9,-1.2,5.8,6.6,0.9,over=0.3)
    s.band(-9.5,7.5,-4.9,4.9,0.6,1.02,mat='accent',off=0.15)
    s.band(-9.5,7.5,-4.9,4.9,5.95,6.4,mat='trim',off=0.16)
    s.brackets(((-9.5,-5.25),(7.5,-5.25)),5.98,n=18); s.brackets(((7.5,5.25),(-9.5,5.25)),5.98,n=18)
    W((7.5,-4.9),(7.5,4.9),[0.72],1.2,0.7,3.5,'door'); lintelE(7.5,2.16,3.55,1.5)
    W((7.5,-4.9),(7.5,4.9),[0.72],1.0,4.35,5.95); lintelE(7.5,2.16,6.0); shuttersE(7.5,2.16,4.35,5.95)
    s.box(7.5,9.15,1.45,4.55,3.78,4.02,mat='trim'); s.box(7.5,9.3,1.35,4.65,4.02,4.2,mat='accent')
    for v in (1.65,4.35):
        s.box(7.55,8.85,v-0.14,v+0.14,3.28,3.78,mat='accent')
        s.cyl(9.05,v,0.11,4.2,4.75,mat='trim',seg=8); s.cone(9.05,v,0.2,4.75,5.2,seg=8)
    for v in (1.75,4.25): s.column(8.95,v,0.6,3.78,0.14)
    s.box(7.5,9.15,1.45,4.55,0.35,0.62,mat='trim')
    s.rail(((8.95,1.75),(8.95,4.25)),0.62,1.6,n=9); s.rail(((8.95,4.25),(7.6,4.25)),0.62,1.6,n=4)
    s.steps(((9.15,1.45),(9.15,4.55)),0.5,w=1.9,top=0.62,n=3)
    W((9.3,-4.9),(9.3,-1.2),[0.17,0.39,0.61,0.83],0.66,1.25,4.45)
    for y in (-4.27,-3.46,-2.64,-1.83): lintelE(9.3,y,4.5,0.9)
    for sgn in (-1,1):
        seg=((-9,sgn*4.9),(7,sgn*4.9)) if sgn<0 else ((7,sgn*4.9),(-9,sgn*4.9))
        W(seg[0],seg[1],[0.16,0.4,0.64,0.86],1.05,1.35,3.85)
        W(seg[0],seg[1],[0.16,0.4,0.64,0.86],1.05,4.35,5.95)
    W((-9.5,4.9),(-9.5,-4.9),[0.3,0.7],1.0,1.35,3.85); W((-9.5,4.9),(-9.5,-4.9),[0.5],0.9,4.6,6.05)
    s.win(((7.5,-4.9),(7.5,4.9)),0.5,0.85,6.7,8.1,'arch')
    s.chimney(-1,0,8.3,10.05,0.85,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4 m / ridge 9.2 m 2.5-story photo proportion; Overture 4.93 m ML rejected.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
