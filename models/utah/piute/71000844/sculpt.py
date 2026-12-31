#!/usr/bin/env python3
"""Piute County Courthouse (Main St. at Center St., Junction).
Evidence: Piute County Courthouse, red-burnt brick on granite slabs, two full stories, small false towers in three corners and major tower on southeast, Edwardian style with arched windows/archways on both floors, exterior unaltered. Photo 1 viewed: SE tower with pyramidal roof and round window, central arched entrance, gabled centre bay with triple arched windows.
MATCH: Top candidate 6623b0a1 score 90, point-in-footprint, 362 m2 L-plan, margin 67 over next. Accepted.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="71000844"; NAME='Piute County Courthouse'; GERS="6623b0a1-5b56-43f9-abda-52f454c954b2"
ANG=0; EAVE=7.0; TOTAL=14.6
WALL=[0.52, 0.24, 0.18, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="brick"
ANCHOR=(-112.22043553750001, 38.2373255625)
FOOTPRINTS=[
 {'gersId': '6623b0a1-5b56-43f9-abda-52f454c954b2', 'version': 2, 'outline': [[-112.2205644, 38.23744], [-112.2205603, 38.2372188], [-112.2203243, 38.2372215], [-112.2203252, 38.2372678], [-112.2203547, 38.2372675], [-112.2203566, 38.2373749], [-112.2204988, 38.2373733], [-112.2205, 38.2374407], [-112.2205644, 38.23744]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000005c2a25ba1d0e5cc09161156f641e4340f1d2f2a81d0e5cc089ff852f5d1e4340e7c017cb190e5cc03b342c465d1e4340051fdece190e5cc06ab290ca5e1e43404681994a1a0e5cc0ac730cc85e1e43404c9d91521a0e5cc01532fc4c621e4340aab3ffa61c0e5cc0c838903f621e4340273108ac1c0e5cc0a39ef474641e43405c2a25ba1d0e5cc09161156f641e4340",-112.22043553750001,38.2373255625)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-11.4,10.0,-12.1,5.8,0,0.6,mat='trim'); s.box(-11.6,-5.3,5.5,13.0,0,0.6,mat='trim')  # granite slab plinth, L-plan
    s.walls(-11.0,9.7,-11.8,5.5,0.6,7.0)  # main two-story block
    s.walls(-11.3,-5.6,5.5,12.7,0.6,7.0)  # NW wing of L trace
    s.roof_gable(-11.0,9.7,-11.8,5.5,7.0,9.2,axis='u',over=0.35)  # main roof, panelized planes (no sweeping hip)
    s.roof_gable(-11.3,-5.6,5.5,12.7,7.0,8.8,axis='v',over=0.3)  # NW wing roof
    s.walls(6.4,9.9,-12.0,-8.4,0.6,11.4)  # major SE tower, rises clear of main roof
    s.pyramid(8.15,-10.2,2.05,2.1,11.4,14.6)  # steep pyramidal cap
    for (cu,cv) in [(8.2,3.9),(-9.7,11.1),(-9.6,-10.2)]:
        s.walls(cu-1.5,cu+1.5,cv-1.6,cv+1.6,0.6,8.8)  # three smaller false corner towers
        s.pyramid(cu,cv,1.75,1.85,8.8,10.7)
    s.walls(9.7,10.5,-3.2,0.4,0.6,7.6)  # projecting gabled centre bay, east front
    s.roof_gable(9.5,10.7,-3.2,0.4,7.6,9.3,axis='u',over=0.18)
    # openings/features

    W(((9.7,-8.4),(9.7,-3.2)),[0.3,0.72],1.1,1.1,3.4,'arch'); W(((9.7,-8.4),(9.7,-3.2)),[0.3,0.72],1.1,4.2,6.5,'arch')
    W(((9.7,0.4),(9.7,5.5)),[0.3,0.72],1.1,1.1,3.4,'arch'); W(((9.7,0.4),(9.7,5.5)),[0.3,0.72],1.1,4.2,6.5,'arch')
    W(((10.5,-3.2),(10.5,0.4)),[0.22,0.5,0.78],0.72,4.3,6.6,'arch')  # triple arched windows, centre bay
    W(((10.5,-3.2),(10.5,0.4)),[0.5],0.8,6.85,7.75,'arch')
    W(((10.5,-3.2),(10.5,0.4)),[0.5],1.9,0.6,3.7,'arch')  # central arched entrance at photo scale
    W(((-11.0,-11.8),(6.4,-11.8)),[0.15,0.35,0.55,0.75,0.92],1.1,1.1,3.4,'arch'); W(((-11.0,-11.8),(6.4,-11.8)),[0.15,0.35,0.55,0.75,0.92],1.1,4.2,6.5,'arch')
    W(((-5.6,5.5),(9.7,5.5)),[0.2,0.45,0.7,0.9],1.1,1.1,3.4,'arch'); W(((-5.6,5.5),(9.7,5.5)),[0.2,0.45,0.7,0.9],1.1,4.2,6.5,'arch')
    W(((-11.3,12.7),(-11.3,-11.8)),[0.12,0.3,0.5,0.72,0.9],1.1,1.1,3.4,'arch'); W(((-11.3,12.7),(-11.3,-11.8)),[0.12,0.3,0.5,0.72,0.9],1.1,4.2,6.5,'arch')
    W(((9.9,-12.0),(9.9,-8.4)),[0.5],1.25,1.1,3.4,'arch'); W(((9.9,-12.0),(9.9,-8.4)),[0.5],1.25,4.2,6.6,'arch')
    W(((9.9,-12.0),(9.9,-8.4)),[0.5],1.7,7.3,9.5,'arch')  # large tower arch below round window
    W(((6.4,-12.0),(9.9,-12.0)),[0.5],1.25,4.2,6.6,'arch'); W(((6.4,-12.0),(9.9,-12.0)),[0.5],1.7,7.3,9.5,'arch')
    W(((9.9,-12.0),(9.9,-8.4)),[0.5],0.95,9.9,11.0,'disc')  # round tower window
    W(((6.4,-12.0),(9.9,-12.0)),[0.5],0.95,9.9,11.0,'disc')
    # materials/refinement

    s.band(-11.0,9.7,-11.8,5.5,3.7,3.95,mat='trim',off=0.08)
    s.band(6.4,9.9,-12.0,-8.4,11.05,11.4,mat='trim',off=0.09)  # granite/trim contrast at tower cap
    s.band(-11.0,9.7,-11.8,5.5,6.7,7.0,mat='trim',off=0.08)
    s.steps(((10.5,-3.2),(10.5,0.4)),0.5,w=2.2,top=0.6,n=4)
    s.brackets(((10.05,-11.8),(10.05,5.5)),6.9,n=10)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0 m / total 14.6 m (SE tower cap) from nomination description + photo proportion; Overture height 5.0742082595825195 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
