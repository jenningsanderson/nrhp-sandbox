#!/usr/bin/env python3
"""Dixon, Maynard, and Edith Hamlin House and Studio (UT 89, Mt. Carmel).
Evidence: Dixon House and Studio complex 1939-c.1948, Mt Carmel: house 1939-40 is 1.5-story log, steeply pitched gable roof, stone foundation, board-and-batten gable ends, entrance in north gable dominated by tall narrow stone chimney and enclosed stone projecting vestibule with flatter gable, saddle-notched chinked logs, rectangular footprint with c.6ft east extension at back, exterior rear stair, multi-pane double-hung windows. Studio/garage/bunkhouse/cool house/outhouse are separate contributing buildings NOT modelled. Text Section 7 + Photos pp.1-12 viewed.
MATCH: Complex: nearest candidate c8e8f189 (21.1 m, score 18.9, 87 m2, height 6.2) taken as house (steep-gable height convergence); larger NE candidate 112 m2 rejected as studio/other complex building. Matched building only modelled; identity held (complex).
Frame u at 66 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF='01001450'; NAME='Dixon, Maynard, and Edith Hamlin House and Studio'; GERS='c8e8f189-5e20-4fc9-aea0-898cc6060a73'
ANG=66; EAVE=3.4; TOTAL=8.0
WALL=[0.45, 0.34, 0.24, 1]; ROOF=[0.36, 0.3, 0.26, 1]; ACCENT=[0.34, 0.31, 0.28, 1]; TEXTURE='clapboard'
ANCHOR=(-112.661087575, 37.253412600000004)
FOOTPRINTS=[
 {'gersId': 'c8e8f189-5e20-4fc9-aea0-898cc6060a73', 'version': 1, 'outline': [[-112.6610202, 37.2534403], [-112.6611062, 37.2534711], [-112.6611549, 37.2533849], [-112.661069, 37.2533541], [-112.6610202, 37.2534403]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
# Panelised walls: single-quad walls overpaint openings in painter renders and read as blank.
install_panelization(Builder,[True,1.6])
PTS=footprint_from_wkb('01030000000100000005000000b43fab274e2a5cc085fe53bb70a04240b40b61904f2a5cc0967db2bd71a04240c545a45c502a5cc06e6699ea6ea0424090d959f44e2a5cc05de73ae86da04240b43fab274e2a5cc085fe53bb70a04240',-112.661087575,37.253412600000004)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)

    s.box(-5.5,5.5,-4.5,4.5,0,0.5,mat='trim')
    s.walls(-5.2,5.2,-4.2,4.2,0.5,3.4)
    s.roof_gable(-5.2,5.2,-4.2,4.2,3.4,7.0,axis='u',over=0.5)
    s.box(5.2,6.6,-1.4,1.4,0.5,2.9,mat='accent')
    s.roof_gable(5.2,6.6,-1.4,1.4,2.9,4.1,axis='u',over=0.3)
 
    W((5.2,-4.2),(5.2,4.2),[0.22,0.78],0.95,1.0,2.8)
    W((6.6,-1.4),(6.6,1.4),[0.5],1.05,0.5,2.7,'door')
    W((-5.2,-4.2),(5.2,-4.2),[0.25,0.55,0.85],1.0,1.0,2.8)
    W((-5.2,4.2),(5.2,4.2),[0.3,0.65],1.0,1.0,2.8)
    W((-5.2,-4.2),(-5.2,4.2),[0.5],1.0,2.2,4.6)
    for i in range(6): s.box(-6.4+i*0.28,-6.15+i*0.28,2.6,3.5,0.25+i*0.42,0.45+i*0.42,mat='trim')
 
    s.chimney(5.6,0,2.5,8.0,1.35,mat='accent')
    s.band(-5.2,5.2,-4.2,4.2,0.5,0.85,mat='accent',off=0.07)

    # stage-5: horizontal log courses with cream chinking on all walls
    for h in (1.05,1.6,2.15,2.7,3.2): s.band(-5.2,5.2,-4.2,4.2,h,h+0.1,mat='trim',off=0.055)
    for u in (-5.2,5.2):
        for v in (-4.2,4.2): s.box(u-0.22,u+0.22,v-0.22,v+0.22,0.5,3.4,mat='wall')
    # board-and-batten gable ends, battens seated inside the gable triangle
    for v,h1 in ((-2.4,5.05),(-1.2,6.05),(0,6.85),(1.2,6.05),(2.4,5.05)):
        s.box(-5.36,-5.18,v-0.09,v+0.09,3.4,h1,mat='trim')
    for v,h1 in ((-2.4,5.05),(-1.2,6.05),(1.2,6.05),(2.4,5.05)):
        s.box(5.18,5.36,v-0.09,v+0.09,3.4,h1,mat='trim')
    # projecting stone vestibule dominates north gable with tall stone chimney
    s.box(5.2,7.05,-1.75,1.75,0.5,3.1,mat='accent'); s.roof_gable(5.2,7.05,-1.75,1.75,3.1,4.05,axis='u',over=0.25)
    W((7.05,-1.75),(7.05,1.75),[0.5],1.1,0.5,2.75,'door')
    W((5.2,-1.75),(7.05,-1.75),[0.5],0.8,1.1,2.6); W((5.2,1.75),(7.05,1.75),[0.5],0.8,1.1,2.6)
    s.band(5.2,7.05,-1.75,1.75,0.5,0.95,mat='trim',off=0.06)
    # regular multi-pane double-hung rhythm + rear exterior stair with rail
    W((-5.2,-4.2),(5.2,-4.2),[0.1,0.7],0.95,1.0,2.8); W((-5.2,4.2),(5.2,4.2),[0.12,0.88],0.95,1.0,2.8)
    W((-5.2,-4.2),(-5.2,4.2),[0.22,0.78],0.9,1.0,2.8)
    s.box(-6.55,-5.2,2.5,3.6,2.55,2.75,mat='trim')
    for i in range(6): s.column(-6.35+i*0.28,3.55,0.45+i*0.42,1.35+i*0.42,0.05)
    s.steps(((7.05,-1.75),(7.05,1.75)),0.5,w=1.7,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.4/steep ridge 7.0 m from photos (1.5 story log, full-height vault); Overture height 6.2 m supports ridge scale.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
