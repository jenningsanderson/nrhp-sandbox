#!/usr/bin/env python3
"""Prettyman's Meat Market and Grocery/Brigg's Jeweler (85000891), 114 W. Main St., Casa Grande.
Evidence: Inventory form in Photos PDF (Text not digitized), photo looking north viewed: one-story rectangular stuccoed-adobe commercial, gabled metal roof behind curved parapet, two-bay parapet defined by three pilasters, flat canopy cantilevered at parapet midheight, two contemporary storefront bays (T entry east, glass door+sidelight+fixed square window west), shed-gable rear addition, east wall bell-curved base/infilled opening.
MATCH: Point-in-footprint score 90.0 but area 1318.6m2 merged commercial block 46.3x31.0m, margin 69.7; modelled only the two-bay segment around NRHP point (u -8..4, v 2..14) inside merged footprint, identity_held merged.
Frame: u at -32.0deg from east, v 90deg CCW; modelled walls/openings are explicit
segments inside the Overture footprint (never bbox openings). Anchor = footprint
ring vertex-mean, never NRHP point. No procedural generator; dimensions/features
above are hand-specified for this building."""
import math, sys
from pathlib import Path
REF="85000891"; NAME="Prettyman's Meat Market and Grocery/Brigg's Jeweler"; GERS="d05e3a95-1ce1-40fc-ada7-19967447f349"
ANG=-32.0; EAVE=4.2; TOTAL=5.6
WALL=[0.94, 0.88, 0.76, 1]; ROOF=[0.58, 0.6, 0.62, 1]; ACCENT=[0.16, 0.22, 0.26, 1]; TEXTURE="stucco"
ANCHOR=(-111.75509775,32.87620724); CENTER=(-2, 8)
FOOTPRINTS=[
 {'gersId': 'd05e3a95-1ce1-40fc-ada7-19967447f349', 'version': 2, 'outline': [[-111.7547407, 32.8762406], [-111.7551593, 32.8764622], [-111.7552968, 32.876279], [-111.755168, 32.8762109], [-111.7551929, 32.8761777], [-111.7551451, 32.8761524], [-111.7551606, 32.8761316], [-111.7549186, 32.8760035], [-111.7547407, 32.8762406]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.5])  # panelize walls/openings (painter legibility + bay rhythm)
PTS=footprint_from_wkb("0103000000010000000900000073ddefab4df05bc0b636e8a6287040404c31ac8754f05bc01197d2e92f70404080b163c856f05bc0f69507e92970404016bf29ac54f05bc009f3c3ad27704040f8ea991455f05bc0047e439726704040040f1d4c54f05bc0ed2708c325704040930e208d54f05bc0ff7e8c142570404018891a9650f05bc03dd7f7e12070404073ddefab4df05bc0b636e8a628704040",-111.75509775,32.87620724)
T,_th=uv_transform(ANG)
F=((4.0,2.0),(4.0,14.0)); Bk=((-8.0,14.0),(-8.0,2.0)); Lf=((-8.0,2.0),(4.0,2.0)); Rt=((4.0,14.0),(-8.0,14.0))
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.5,shed_v_step=1.5); s.B.c=T(*CENTER)
    # Stage 1: massing (u=SE depth, v=NE frontage; front SE at u+)
    s.walls(-8.0,4.0,2.0,14.0,0,4.2)
    s.roof_gable(-8.0,3.55,2.0,14.0,4.2,5.05,axis='u',over=0.12)  # low gable set back behind parapet, panelled, not hip-like
    s.walls(-11.0,-8.0,4.0,12.0,0,3.0)  # rear shed-gable addition
    s.roof_gable(-11.0,-8.0,4.0,12.0,3.0,3.8,axis='u',over=0.2)
    # Stage 2: storefront openings on modelled front wall
    s.win(F,0.16,1.9,0.55,2.95)  # west bay fixed square window
    s.win(F,0.34,0.55,0.25,2.95)  # west sidelight
    s.win(F,0.43,1.05,0.15,2.95,'door')  # west glass door, no overlap
    s.win(F,0.62,1.7,0.55,2.95); s.win(F,0.88,1.7,0.55,2.95)  # east bay glass flanking T entry
    s.win(F,0.75,1.2,0.15,2.95,'door'); s.win(F,0.75,2.6,3.02,3.35)  # T-entry door + transom bar
    s.win(Rt,0.5,1.1,1.2,2.8)  # east infilled opening read as recessed panel
    s.win(Bk,0.5,1.1,0.15,2.5,'door')
    # Stage 3: curved parapet (stepped), pilasters, canopy
    for i in range(24):  # CURVED two-bay Mission parapet: fine cosine segments per bay + following cap
        v0=2.0+12.0*i/24; v1=2.0+12.0*(i+1)/24; vm=(v0+v1)/2
        bay=0 if vm<8.0 else 1; h=5.02+0.62*math.cos((vm-(5.0+6.0*bay))/3.0*math.pi/2)**2
        s.box(3.82,4.22,v0,v1,4.2,h,mat='wall'); s.box(3.74,4.30,v0,v1,h,h+0.14,mat='trim')
    for v in (2.3,8.0,13.7):
        s.box(3.8,4.45,v-0.32,v+0.32,0,5.2,mat='trim')  # three pilasters defining bays
    for i in range(8):  # flat cantilever canopy, panelled, attached to front
        s.box(4.0,5.65,2.2+11.6*i/8,2.2+11.6*(i+1)/8,3.42,3.56,mat='trim')
    s.band(-8.0,4.0,2.0,14.0,3.95,4.2,mat='trim',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 5.6m from nomination form stories + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
