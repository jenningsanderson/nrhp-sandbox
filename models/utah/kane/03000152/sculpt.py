#!/usr/bin/env python3
"""Kanab Hotel and Cafe (19 W. Center St., Kanab).
Evidence: Kanab Hotel and Cafe 1929, 19 W Center: two-part commercial block, 2-story dark red tap brick on concrete, flat built-up roof behind cascading parapet, colossal brick pilasters with concrete caps flanking north facade, storefront plate glass/transom band/wood cornice, western wood awning on posts, sign plate above 2nd-story 1/1 windows, 1-story east concrete-block addition 1958 (angled facade, stucco/rock, vigas) and rear 1-story addition. Text Section 7 + Photos pp.1-12 viewed.
MATCH: Point-in-footprint top candidate 12c17521 (score 90, 424 m2, 13.1x33.1 m) = original block + rear addition; east addition is separate candidate east, modelled as attached volume within/adjacent to footprint edge. Margin over next large.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF='03000152'; NAME='Kanab Hotel and Cafe'; GERS='12c17521-8cb2-462a-9931-627dad3953cc'
ANG=0; EAVE=7.4; TOTAL=9.0
WALL=[0.43, 0.23, 0.2, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.17, 0.2, 0.23, 1]; TEXTURE='brick'
ANCHOR=(-112.52901773333333, 37.04783796666667)
FOOTPRINTS=[
 {'gersId': '12c17521-8cb2-462a-9931-627dad3953cc', 'version': 1, 'outline': [[-112.5289686, 37.047728], [-112.5289706, 37.0478582], [-112.5289706, 37.0480102], [-112.5291155, 37.0480102], [-112.5291128, 37.0477105], [-112.5289683, 37.0477107], [-112.5289686, 37.047728]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
# Panelised walls: single-quad walls overpaint openings in painter renders and read as blank.
install_panelization(Builder,[True,1.6])
PTS=footprint_from_wkb('0103000000010000000700000019671d9fda215cc03f8d7bf31b864240e9e280a7da215cc037ecad3720864240e9e280a7da215cc0ed6fbf3225864240a1134207dd215cc0ed6fbf322586424047f9eefbdc215cc08196ae601b864240ba47db9dda215cc0ab155c621b86424019671d9fda215cc03f8d7bf31b864240',-112.52901773333333,37.04783796666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)

    s.box(-9.0,4.7,-14.4,19.3,0,0.45,mat='trim')
    s.walls(-8.7,4.4,2.0,19.0,0.45,7.4)
    s.box(-8.9,4.6,1.8,19.2,7.4,7.65,mat='roof')
    s.walls(-8.4,4.4,-14.1,2.0,0.45,3.6)
    s.box(-8.6,4.6,-14.3,2.2,3.6,3.85,mat='roof')
    s.walls(4.4,10.5,4.0,17.0,0.45,3.6)
    s.box(4.2,10.7,3.8,17.2,3.6,3.85,mat='roof')
 
    W((-8.7,19.0),(4.4,19.0),[0.18,0.38,0.62,0.82],1.05,4.3,6.5)
    W((-8.7,19.0),(4.4,19.0),[0.25,0.75],2.2,0.9,3.1)
    W((-8.7,19.0),(4.4,19.0),[0.5],1.3,0.45,3.2,'door')
    W((4.4,2.0),(4.4,19.0),[0.3,0.6,0.85],1.0,4.3,6.5)
    W((-8.7,2.0),(-8.7,19.0),[0.35,0.7],1.0,4.3,6.5)
    W((10.5,4.0),(10.5,17.0),[0.3,0.65],1.8,0.9,3.0)
    W((-8.4,-14.1),(4.4,-14.1),[0.35,0.7],1.1,1.0,2.9)
    s.roof_shed_v(-8.7,4.4,19.0,20.6,3.75,3.35,over=0.15)
    for u in (-8.0,-4.5,-1.0,2.5,4.0): s.column(u,20.35,0.45,3.35,0.12)
 
    for u in (-8.55,4.25): s.box(u-0.35,u+0.35,18.85,19.25,0.45,7.9,mat='wall')
    s.band(-8.7,4.4,2.0,19.0,7.4,8.25,mat='wall',off=0.12)
    s.box(-6.5,2.2,19.02,19.22,6.65,7.35,mat='trim')
    s.band(-8.7,4.4,19.0,19.0,3.35,3.65,mat='trim',off=0.1)
    s.chimney(-7.8,3.2,7.4,8.8,0.8,mat='wall')
    for v in (6.0,10.0,14.0): s.box(10.45,10.75,v-0.12,v+0.12,3.15,3.55,mat='trim')

    # stage-5: north storefront identity - pilaster caps, transom band, wood cornice, cascading parapet
    for u in (-8.55,4.25):
        s.box(u-0.48,u+0.48,18.8,19.32,7.55,7.95,mat='trim'); s.box(u-0.48,u+0.48,18.8,19.32,0.45,0.95,mat='trim')
    W((-8.7,19.0),(4.4,19.0),[0.18,0.38,0.62,0.82],1.9,3.18,3.58)
    s.box(-8.85,4.55,18.95,19.3,3.6,3.95,mat='trim')
    s.box(-8.7,4.4,19.0,19.28,7.4,8.0,mat='wall'); s.box(-6.2,1.9,19.0,19.28,8.0,8.55,mat='wall')
    s.box(-4.2,-0.1,19.0,19.28,8.55,9.0,mat='wall'); s.box(-8.85,4.55,18.95,19.32,7.95,8.12,mat='trim')
    s.box(-6.7,2.4,19.2,19.34,6.6,7.42,mat='accent')
    W((-8.7,19.0),(4.4,19.0),[0.5],1.05,4.3,6.5)
    # awning posts seated on a deck strip; regular side upper windows
    s.box(-8.7,4.4,19.0,20.7,0.3,0.47,mat='trim'); s.box(-8.7,4.4,20.42,20.68,3.05,3.38,mat='trim')
    W((4.4,2.0),(4.4,19.0),[0.12,0.45,0.72],1.0,4.3,6.5); W((-8.7,2.0),(-8.7,19.0),[0.15,0.5,0.85],1.0,4.3,6.5)
    W((-8.4,-14.1),(4.4,-14.1),[0.18,0.52,0.85],1.1,1.0,2.9)
    # 1958 east addition: angled stucco facade, flat roof, vigas, own storefront rhythm
    s.prism([(10.5,4.0),(11.4,10.5),(10.5,17.0),(10.1,17.0),(10.1,4.0)],0.45,3.6,mat='trim',cap='roof')
    W((10.5,4.0),(11.4,10.5),[0.5],1.7,0.9,3.0); W((11.4,10.5),(10.5,17.0),[0.5],1.7,0.9,3.0)
    for v in (5.5,8.5,11.5,14.5,16.2): s.box(10.3,11.15,v-0.11,v+0.11,3.18,3.42,mat='wall')
    s.band(4.4,10.5,4.0,17.0,3.35,3.62,mat='trim',off=0.08)
    W((4.4,17.0),(10.5,17.0),[0.35,0.7],1.5,0.9,3.0)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two-story parapet eave 7.4/total 8.6 m from photos; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
