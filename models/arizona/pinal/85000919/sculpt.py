#!/usr/bin/env python3
"""Pioneer Market (85000919), 119 Florence St., Casa Grande.
Evidence: Inventory form in Photos PDF (Text not digitized), photo viewed: one-story masonry rectangular Pioneer Market, two-bay brick facade articulated by three pilasters, three-course parapet cap, string course/frieze between bays, original commercial fronts below later canopy, each bay central single glass-panel wood door flanked by three-quarter-height multilight windows, plywood-infilled clerestory above canopy used for signage, south facade four windows + door with transom and three-course segmental arch.
MATCH: Point-in-footprint score 90.0 area 313.1m2 L-shaped 32.0x12.3m, margin 61.6; long axis read as depth, two-bay facade at NE short end (photo side wall + storefront), SW lobe rear addition.
Frame: u at 58.0deg from east, v 90deg CCW; modelled walls/openings are explicit
segments inside the Overture footprint (never bbox openings). Anchor = footprint
ring vertex-mean, never NRHP point. No procedural generator; dimensions/features
above are hand-specified for this building."""
import math, sys
from pathlib import Path
REF="85000919"; NAME="Pioneer Market"; GERS="8216bdf9-8bc4-47ad-b192-7420e8c59125"
ANG=58.0; EAVE=4.8; TOTAL=5.4
WALL=[0.64, 0.34, 0.26, 1]; ROOF=[0.45, 0.43, 0.41, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-111.7547123,32.87643717); CENTER=(0, 2)
FOOTPRINTS=[
 {'gersId': '8216bdf9-8bc4-47ad-b192-7420e8c59125', 'version': 1, 'outline': [[-111.7546107, 32.8765585], [-111.75468, 32.8765945], [-111.7548611, 32.8763491], [-111.7547487, 32.8762906], [-111.7546651, 32.8764039], [-111.7547082, 32.8764264], [-111.7546107, 32.8765585]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.5])  # panelize walls/openings (painter legibility + bay rhythm)
PTS=footprint_from_wkb("010300000001000000070000008c6dad8a4bf05bc0f243a511337040407fbc57ad4cf05bc03fada23f347040407261eea44ff05bc0843012352c704040b4cc7dcd4df05bc06765564a2a704040affbd86e4cf05bc01e4bc4002e70404079419f234df05bc0eeac82bd2e7040408c6dad8a4bf05bc0f243a51133704040",-111.7547123,32.87643717)
T,_th=uv_transform(ANG)
F=((16.4,-1.0),(16.4,6.6)); Bk=((-1.6,6.6),(-1.6,-1.0)); Lf=((-1.6,-1.0),(16.4,-1.0)); Rt=((16.4,6.6),(-1.6,6.6))
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.5,shed_v_step=1.5); s.B.c=T(*CENTER)
    # Stage 1: massing (u=NE depth, v=NW width; two-bay front NE at u+)
    s.walls(-1.6,16.4,-1.0,6.6,0,4.8)  # SHRUNK from 32m merged depth to documented rectangular market (18m)
    for i in range(10): s.box(-1.6+18.0*i/10,-1.6+18.0*(i+1)/10,-1.0,6.6,4.8,5.02,mat='roof')  # flat roof panelled
    s.walls(-1.6,6.0,-5.2,-1.0,0,4.0)  # SW rear lobe, shrunk inside L footprint
    for i in range(5): s.box(-1.6+7.6*i/5,-1.6+7.6*(i+1)/5,-5.2,-1.0,4.0,4.22,mat='roof')
    # Stage 2: storefronts on modelled front end + south side
    for t in (0.27,0.73):
        s.win(F,t,1.15,0.15,2.85,'door')
        for dt in (-0.185,0.185):
            s.win(F,t+dt,1.35,0.55,2.85)  # multilight windows flanking each door, no overlap
        s.win(F,t,2.9,3.9,4.55)  # plywood clerestory/signage panel above canopy
    for t in (0.18,0.38,0.62,0.84):
        s.win(Lf,t,1.1,1.2,3.1)  # south four windows
    s.win(Lf,0.5,1.1,0.15,2.8,'arch')  # south door, segmental arch + transom read
    for t in (0.3,0.6,0.85):
        s.win(Rt,t,1.1,1.2,3.1)
    # Stage 3: pilasters, parapet cap, string course, canopy
    for v in (-0.7,2.8,6.3):
        s.box(16.25,16.75,v-0.3,v+0.3,0,5.25,mat='wall')
    for i in range(6):  # three-course parapet cap + string course + canopy, panelled strips on facade
        a=-1.0+7.6*i/6; b=-1.0+7.6*(i+1)/6
        s.box(16.18,16.72,a,b,5.02,5.32,mat='trim'); s.box(16.3,16.66,a,b,3.58,3.82,mat='trim')
        s.box(16.4,18.0,a+0.15,b-0.15,3.15,3.3,mat='trim')
    s.band(-1.6,16.4,-1.0,6.6,4.55,4.8,mat='trim',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8m/total 5.4m from nomination form stories + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
