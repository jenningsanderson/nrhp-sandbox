#!/usr/bin/env python3
"""Page, Daniel R. and Sophia G., House (Richie Flat at W. edge of Harmony Mountains, Page Ranch).
Evidence: Page Ranch House 1900: 2-story red brick double cross-wing, central hip section flanked by two gable crosswings forming H, indented front/rear porches (front enclosed, rear frame shed addition), symmetrical facade pairs of double-hung sash each floor in gable ends with arched lintels/raised brick relieving arches, 2 decorative chimneys at crosswing/central intersections, common-bond brick on stone foundation, shutters added, scroll-sawn gable/porch woodwork removed. Text Section 7 + Photos pp.1-4 (SW/NE corners) viewed.
MATCH: REASSIGNED by name: candidate 7c6de67d named 'Daniel R. and Sophia G. Page House' (name-sim 0.84, 148 m2, 13.8x11 m rotated rectangle) despite 441.7 m from NRHP point (rural point error); exact-name + H-house size convergence. Identity held (distance).
Frame u at 23 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF='85000961'; NAME='Page, Daniel R. and Sophia G., House'; GERS='7c6de67d-2ec2-46fc-a8e4-4d8bd2b4859e'
ANG=23; EAVE=6.2; TOTAL=9.2
WALL=[0.62, 0.34, 0.28, 1]; ROOF=[0.42, 0.37, 0.33, 1]; ACCENT=[0.17, 0.2, 0.23, 1]; TEXTURE='brick'
ANCHOR=(-113.42337995, 37.56761195)
FOOTPRINTS=[
 {'gersId': '7c6de67d-2ec2-46fc-a8e4-4d8bd2b4859e', 'version': 1, 'outline': [[-113.4232844, 37.5675909], [-113.4233334, 37.5676813], [-113.4234755, 37.567633], [-113.4234265, 37.5675426], [-113.4232844, 37.5675909]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
# Panelised walls: single-quad walls overpaint openings in painter renders and read as blank.
install_panelization(Builder,[True,1.6])
PTS=footprint_from_wkb('010300000001000000050000000cba7317175b5cc0ec8090d1a6c842407d13f9e4175b5cc07f06e5c7a9c8424010cafb381a5b5cc0b090b932a8c84240a070766b195b5cc01d0b653ca5c842400cba7317175b5cc0ec8090d1a6c84240',-113.42337995,37.56761195)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)

    s.box(-7.2,7.2,-5.8,5.8,0,0.6,mat='trim')
    s.walls(-6.9,-2.0,-5.5,5.5,0.6,6.2)
    s.walls(2.0,6.9,-5.5,5.5,0.6,6.2)
    s.walls(-2.0,2.0,-3.6,3.6,0.6,6.2)
    s.roof_gable(-6.9,-2.0,-5.5,5.5,6.2,9.2,axis='v',over=0.45)
    s.roof_gable(2.0,6.9,-5.5,5.5,6.2,9.2,axis='v',over=0.45)
    s.roof_hip(-2.4,2.4,-4.0,4.0,6.2,9.35,1.5,over=0.4)
    s.walls(-2.0,2.0,3.6,5.5,0.6,3.4)
    s.roof_shed_v(-2.0,2.0,3.6,5.5,4.1,3.5,over=0.25)
 
    W((-6.9,-5.5),(-2.0,-5.5),[0.32,0.68],1.05,1.0,3.4,'arch')
    W((2.0,-5.5),(6.9,-5.5),[0.32,0.68],1.05,1.0,3.4,'arch')
    W((-6.9,-5.5),(-2.0,-5.5),[0.32,0.68],1.0,4.1,5.8)
    W((2.0,-5.5),(6.9,-5.5),[0.32,0.68],1.0,4.1,5.8)
    W((-2.0,-3.6),(2.0,-3.6),[0.5],1.2,0.6,3.3,'door')
    W((-6.9,-5.5),(-6.9,5.5),[0.3,0.65],0.95,1.1,3.3)
    W((6.9,-5.5),(6.9,5.5),[0.3,0.65],0.95,1.1,3.3)
    W((-6.9,5.5),(-2.0,5.5),[0.4,0.7],1.0,4.1,5.8)
    s.rail(((-1.8,-5.45),(1.8,-5.45)),3.55,4.35,n=8)
    s.box(-2.0,2.0,-5.5,-3.6,3.4,3.58,mat='trim')
 
    s.band(-6.9,6.9,-5.5,5.5,5.85,6.22,mat='trim',off=0.09)
    s.chimney(-2.2,0,7.6,9.7,0.8,mat='wall'); s.chimney(2.2,0,7.6,9.7,0.8,mat='wall')
    for u in (-5.3,-3.6,3.6,5.3): s.box(u-0.65,u+0.65,-5.68,-5.48,3.45,3.8,mat='trim')
    s.steps(((-2.0,-3.6),(2.0,-3.6)),0.5,w=1.8,top=0.6,n=3)

    # stage-5: raised central hip read + central sash; arched lintels/relieving arches, shutters
    W((-2.0,-3.6),(2.0,-3.6),[0.5],1.0,4.1,5.8); W((-2.0,3.6),(2.0,3.6),[0.5],1.0,4.1,5.8)
    for u in (-5.3,-3.6,3.6,5.3):
        s.box(u-0.72,u+0.72,-5.68,-5.46,5.82,6.08,mat='trim')
        for du in (-0.82,0.82): s.box(u+du-0.19,u+du+0.19,-5.66,-5.48,1.0,3.4,mat='accent')
    s.band(-6.9,6.9,-5.5,5.5,0.6,1.0,mat='trim',off=0.08)
    for u,v in ((-6.9,-5.5),(6.9,-5.5),(-6.9,5.5),(6.9,5.5)):
        s.box(u-0.25,u+0.25,v-0.25,v+0.25,0.6,6.2,mat='trim')
    # enclosed front porch in the H indent; rear frame shed addition distinct
    s.box(-2.0,2.0,-5.5,-3.6,0.6,3.4,mat='wall'); s.roof_hip(-2.0,2.0,-5.5,-3.6,3.4,4.15,0.7,over=0.2)
    W((-2.0,-5.5),(2.0,-5.5),[0.28,0.72],0.95,1.05,2.95); W((-2.0,-5.5),(2.0,-5.5),[0.5],1.05,0.6,3.05,'door')
    W((-2.0,-5.5),(-2.0,-3.6),[0.5],0.8,1.05,2.95); W((2.0,-5.5),(2.0,-3.6),[0.5],0.8,1.05,2.95)
    W((-2.0,5.5),(2.0,5.5),[0.3,0.7],0.9,1.0,2.9); s.band(-2.0,2.0,3.6,5.5,3.05,3.38,mat='trim',off=0.08)
    # regular upper side sash; decorative chimney corbel bands
    W((-6.9,-5.5),(-6.9,5.5),[0.3,0.65],0.95,4.1,5.8); W((6.9,-5.5),(6.9,5.5),[0.3,0.65],0.95,4.1,5.8)
    W((2.0,5.5),(6.9,5.5),[0.4,0.7],1.0,4.1,5.8)
    for u in (-2.2,2.2): s.box(u-0.58,u+0.58,-0.58,0.58,9.05,9.38,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2/ridge 9.2 m from photos (2 story double cross-wing); no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
