#!/usr/bin/env python3
"""Bowman-Chamberlain House (14 E. 100 South, Kanab).
Evidence: Bowman-Chamberlain House 1892-94, 14 E 100 South, Kanab: Queen Anne, orange-red brick, rusticated sandstone foundation with dressed belt course, hip+gable wood-shingle roof, front (northwest) porch with spindlework/lathe posts/ball newels/pedimented fan entrance, similar northeast porch, square spire tower with steep hip roof and ornate metal finial, square window bays with stone lintels/sills, double-hung + fixed colored-glass transoms, tower paired windows, gable quarter-round windows flanking chimneys. Text Section 7 + Photo p.1 (front looking west to east) viewed.
MATCH: Nearest candidate 5413c446 (14.1 m, score 25.9, 134 m2, 11.5x12.0 m) SW of NRHP point, size/orientation converge with tower house; next candidate 41.7 m. Nearest <=25 m rule.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF='75001811'; NAME='Bowman-Chamberlain House'; GERS='5413c446-f439-4701-85be-7b66dc5ad41c'
ANG=0; EAVE=5.4; TOTAL=11.5
WALL=[0.66, 0.38, 0.3, 1]; ROOF=[0.36, 0.32, 0.3, 1]; ACCENT=[0.18, 0.21, 0.24, 1]; TEXTURE='brick'
ANCHOR=(-112.52767775000001, 37.0461544)
FOOTPRINTS=[
 {'gersId': '5413c446-f439-4701-85be-7b66dc5ad41c', 'version': 4, 'outline': [[-112.5276149, 37.0461001], [-112.5276128, 37.0462071], [-112.5277406, 37.0462087], [-112.5277427, 37.0461017], [-112.5276149, 37.0461001]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
# Panelised walls: single-quad walls overpaint openings in painter renders and read as blank.
install_panelization(Builder,[True,1.6])
PTS=footprint_from_wkb('0103000000010000000500000078184971c4215cc0d1ebaa9be6854240dd3c7a68c4215cc0e7ab3f1dea8542405f718280c6215cc035a5ab2aea854240fa4c5189c6215cc01fe516a9e685424078184971c4215cc0d1ebaa9be6854240',-112.52767775000001,37.0461544)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)

    s.box(-6.1,6.1,-6.3,6.3,0,0.65,mat='trim')
    s.walls(-5.8,5.8,-6.0,6.0,0.65,5.4)
    s.roof_hip(-5.8,5.8,-6.0,6.0,5.4,8.2,3.2,over=0.5)
    s.roof_gable(-5.8,1.0,-6.0,6.0,5.4,8.0,axis='v',over=0.45)
    s.walls(-5.8,-2.2,-6.0,-2.4,0.65,7.6)
    s.pyramid(-4.0,-4.2,2.15,2.15,7.6,10.9)
 
    W((-5.8,-6.0),(-5.8,6.0),[0.3,0.62,0.88],1.05,1.1,3.5)
    W((-5.8,-6.0),(-5.8,6.0),[0.3,0.62,0.88],1.0,3.9,5.15)
    W((-5.8,6.0),(5.8,6.0),[0.3,0.65],1.05,1.1,3.5)
    W((-5.8,-6.0),(5.8,-6.0),[0.55,0.85],1.05,1.1,3.5)
    W((5.8,-6.0),(5.8,6.0),[0.35,0.7],1.0,1.1,3.4)
    W((-5.8,-6.0),(-5.8,-2.4),[0.5],1.1,5.9,7.2)
    W((-5.8,-6.0),( -2.2,-6.0),[0.5],1.1,5.9,7.2)
    s.roof_hip(-7.6,-5.8,-6.0,1.0,3.5,4.2,0.7,over=0.25)
    for v in (-5.5,-3.0,-0.5,0.7): s.column(-7.35,v,0.65,3.5,0.13)
    s.pyramid(-6.7,-2.5,1.0,1.3,4.1,5.0)
    s.rail(((-7.35,-5.8),(-7.35,0.8)),0.65,1.55,n=12)
    s.roof_hip(-5.8,2.0,6.0,7.7,3.5,4.15,0.65,over=0.25)
    for u in (-5.3,-2.0,1.5): s.column(u,7.45,0.65,3.5,0.13)
 
    s.band(-5.8,5.8,-6.0,6.0,0.65,1.05,mat='trim',off=0.09)
    s.band(-5.8,5.8,-6.0,6.0,5.05,5.42,mat='trim',off=0.09)
    s.chimney(2.5,-2.0,7.0,8.9,0.75,mat='trim'); s.chimney(2.5,2.5,7.0,8.9,0.75,mat='trim')
    s.cone(-4.0,-4.2,0.24,10.85,11.6,mat='roof',seg=8)
    s.brackets(((-7.5,-6.0),(-7.5,1.0)),3.45,n=9)
    s.steps(((-5.8,-6.0),(-5.8,6.0)),0.62,w=1.8,top=0.65,n=3)

    # stage-5: both porches - decks, entablatures, spindle rails, ball-newel posts, fan entrance
    s.box(-7.6,-5.8,-6.0,1.0,0.4,0.67,mat='trim'); s.box(-7.65,-7.35,-6.0,1.0,3.18,3.52,mat='trim')
    s.box(-5.8,2.0,6.0,7.7,0.4,0.67,mat='trim'); s.box(-5.8,2.0,7.38,7.68,3.18,3.52,mat='trim')
    s.rail(((-5.5,7.5),(1.7,7.5)),0.67,1.55,n=16)
    for v in (-5.5,-3.0,-0.5,0.7): s.cone(-7.35,v,0.17,1.5,1.82,mat='trim',seg=8)
    for u in (-5.3,-2.0,1.5): s.cone(u,7.45,0.17,1.5,1.82,mat='trim',seg=8)
    W((-5.8,-6.0),(-5.8,6.0),[0.62],1.15,0.65,3.2,'door')
    s.win(((-5.8,-6.0),(-5.8,6.0)),0.62,0.85,3.35,4.0,'disc')
    # square window bays with stone lintels/sills on west, north and east
    for (u0,u1,v0,v1) in ((-6.7,-5.8,-1.6,1.6),(-1.6,1.6,6.0,6.9),(5.8,6.7,-1.6,1.6)):
        s.box(u0,u1,v0,v1,0.65,3.6,mat='wall'); s.roof_hip(u0,u1,v0,v1,3.6,4.25,0.55,over=0.18)
        s.band(u0,u1,v0,v1,3.35,3.62,mat='trim',off=0.07); s.band(u0,u1,v0,v1,0.65,0.95,mat='trim',off=0.07)
    W((-6.7,-1.6),(-6.7,1.6),[0.5],1.5,1.1,3.3); W((-1.6,6.9),(1.6,6.9),[0.5],1.5,1.1,3.3)
    W((6.7,-1.6),(6.7,1.6),[0.5],1.5,1.1,3.3)
    # paired tower windows, coloured-glass transoms, quarter-round gable windows, upper regular sash
    W((-5.8,-6.0),(-5.8,-2.4),[0.32,0.68],0.8,5.9,7.2); W((-5.8,-6.0),(-2.2,-6.0),[0.32,0.68],0.8,5.9,7.2)
    W((-5.8,-6.0),(-5.8,6.0),[0.3,0.88],1.0,3.58,3.92); W((-5.8,6.0),(5.8,6.0),[0.3,0.65],1.0,3.58,3.92)
    s.win(((-5.8,6.0),(1.0,6.0)),0.5,0.8,5.6,6.4,'disc'); s.win(((-5.8,-6.0),(1.0,-6.0)),0.5,0.8,5.6,6.4,'disc')
    W((5.8,-6.0),(5.8,6.0),[0.35,0.7],1.0,3.9,5.15); W((-5.8,-6.0),(5.8,-6.0),[0.55,0.85],1.0,3.9,5.15)
    s.band(-5.8,-2.2,-6.0,-2.4,7.25,7.62,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.4, tower spire total 11.5 m from photo proportion (2 story + square tower); no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
