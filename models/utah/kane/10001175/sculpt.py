#!/usr/bin/env python3
"""Kanab Post Office (22 N Main St, Kanab).
Evidence: Kanab Post Office, 22 N Main: 2-story red-orange brick commercial block, rock-face ashlar sandstone foundation and facade corner/entrance accents, symmetrical west storefront with recessed door/transom, full-width wood cornice, cascading brick parapet, segmental-arched upper windows with rowlock courses, rust-red doors/trim, tan stucco; 1-story c.1940 concrete-block annex south (salmon/tan, cascading parapet, storefront window+door west, 3x3 window sets south). Footprints 20x40ft main + 10x40ft annex. Text Section 7 viewed; Photos PDF returned placeholder PNG (not digitized).
MATCH: Nearest candidate 4a37528b (7.4 m, score 32.6, 111 m2, 12.8x8.8 m): area/dims exactly match 20x40 + 10x40 ft combined footprint (111 m2); margin over merged neighbours. Nearest <=25 m with size convergence.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF='10001175'; NAME='Kanab Post Office'; GERS='4a37528b-ac30-4d42-affe-faeb4bdc16a1'
ANG=0; EAVE=7.2; TOTAL=8.4
WALL=[0.68, 0.42, 0.34, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.3, 0.18, 0.15, 1]; TEXTURE='brick'
ANCHOR=(-112.52831355000001, 37.04858735)
FOOTPRINTS=[
 {'gersId': '4a37528b-ac30-4d42-affe-faeb4bdc16a1', 'version': 1, 'outline': [[-112.5282433, 37.0486273], [-112.528385, 37.048627], [-112.5283845, 37.0485475], [-112.5282414, 37.0485476], [-112.5282433, 37.0486273]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
# Panelised walls: single-quad walls overpaint openings in painter renders and read as blank.
install_panelization(Builder,[True,1.6])
PTS=footprint_from_wkb('010300000001000000050000003175fcbcce215cc0ad985b6b398642409bac510fd1215cc0ef59d76839864240a7cd380dd1215cc0ba66f2cd368642402b5904b5ce215cc04f26c9ce368642403175fcbcce215cc0ad985b6b39864240',-112.52831355000001,37.04858735)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)

    s.box(-6.6,6.7,-4.7,4.7,0,0.6,mat='trim')
    s.walls(-6.3,6.4,-1.4,4.4,0.6,7.2)
    s.box(-6.5,6.6,-1.6,4.6,7.2,7.45,mat='roof')
    s.walls(-6.3,6.4,-4.4,-1.4,0.6,3.8)
    s.box(-6.5,6.6,-4.6,-1.2,3.8,4.05,mat='roof')
 
    W((-6.3,-1.4),(-6.3,4.4),[0.25,0.75],1.6,0.9,3.2)
    W((-6.3,-1.4),(-6.3,4.4),[0.5],1.2,0.6,3.3,'door')
    W((-6.3,-1.4),(-6.3,4.4),[0.25,0.75],1.05,4.4,6.5,'arch')
    W((-6.3,-4.4),(-6.3,-1.4),[0.35],1.4,0.9,3.0)
    W((-6.3,-4.4),(6.4,-4.4),[0.25,0.55,0.85],1.5,1.1,3.1)
    W((6.4,-4.4),(6.4,4.4),[0.3,0.7],1.0,4.4,6.4)
    W((-6.3,4.4),(6.4,4.4),[0.4],1.0,4.4,6.4)
 
    s.band(-6.3,6.4,-1.4,4.4,7.2,8.1,mat='wall',off=0.12)
    s.band(-6.3,6.4,-4.4,-1.4,3.8,4.45,mat='trim',off=0.1)
    for v in (-1.1,4.1): s.box(-6.55,-6.15,v-0.45,v+0.45,0.6,3.8,mat='accent')
    s.box(-6.55,-6.2,-1.6,4.6,3.45,3.8,mat='trim')
    s.steps(((-6.3,-1.4),(-6.3,4.4)),0.5,w=1.8,top=0.6,n=3)

    # stage-5: symmetrical west storefront - recessed entrance, transom, cornice, corner accents
    for v in (-1.15,4.15): s.box(-6.62,-6.22,v-0.32,v+0.32,0.6,7.2,mat='trim')
    s.box(-6.6,-6.28,0.72,2.28,0.6,3.85,mat='trim'); W((-6.3,-1.4),(-6.3,4.4),[0.5],1.15,3.42,3.95)
    s.box(-6.62,-6.2,-1.6,4.6,3.82,4.18,mat='trim')
    for v in (0.05,2.95): s.box(-6.55,-6.25,v-0.72,v+0.72,6.52,6.78,mat='trim')
    W((-6.3,-1.4),(-6.3,4.4),[0.5],1.0,4.4,6.5,'arch')
    # solid cascading parapets (main + annex), rock-face foundation band
    s.box(-6.55,-6.15,-1.6,4.6,7.2,7.85,mat='wall'); s.box(-6.55,-6.15,-0.4,3.4,7.85,8.3,mat='wall')
    s.box(-6.55,-6.15,0.6,2.4,8.3,8.65,mat='wall'); s.box(-6.62,-6.1,-1.65,4.65,7.8,7.98,mat='trim')
    s.box(-6.55,-6.15,-4.6,-1.2,3.8,4.35,mat='trim'); s.box(-6.55,-6.15,-4.1,-1.7,4.35,4.7,mat='trim')
    s.band(-6.3,6.4,-4.4,4.4,0.6,1.05,mat='trim',off=0.08)
    # annex: west storefront door+window, 3x3 south window grid, salmon/tan band
    W((-6.3,-4.4),(-6.3,-1.4),[0.72],1.0,0.6,3.0,'door')
    s.band(-6.3,6.4,-4.4,-1.4,3.3,3.62,mat='trim',off=0.09)
    for u in (-3.12,0.68,4.48):
        s.box(u-0.85,u+0.85,-4.58,-4.38,2.05,2.2,mat='trim'); s.box(u-0.07,u+0.07,-4.58,-4.38,1.1,3.1,mat='trim')
    W((-6.3,4.4),(6.4,4.4),[0.18,0.68],1.0,4.4,6.5,'arch'); W((6.4,-1.4),(6.4,4.4),[0.5],1.0,1.0,3.2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two-story parapet eave 7.2/total 8.4, annex 3.8 m from Section 7/photos in text (Photos PDF not digitized - PNG placeholder); no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
