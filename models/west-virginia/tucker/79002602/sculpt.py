#!/usr/bin/env python3
"""Cottrill Opera House (East Ave., Thomas).
Evidence: Cottrill Opera House: rectangular common-bond brick, high front impression 4-story 5-bay, auditorium+balcony inside; front NW only featured face, sides flat/arched openings, storefront windows north corner indented entrance, theatre entrance slightly south of centre, double doors south corner to stairs; circular brick panels 3rd floor projecting end bays, 3-course brick quoins corners, corbelled cornice under stuccoed upper front, three 2-story arched centre windows behind false coverings, orig high central panel + corner projections, name panels (lettering not modelled), marquee added. Photo viewed front: 3 tall arches, circular panels, stucco upper, storefront.
MATCH: Top score 90 point-in-footprint, 451.0 m2, 26.7x17.2 m frame. Accepted.
Frame u at 152 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="79002602"; NAME='Cottrill Opera House'; GERS="1d74504f-19dc-4f03-abcd-0bdc6137e268"
ANG=152; EAVE=13.2; TOTAL=15.0
WALL=[0.54, 0.28, 0.2, 1]; ROOF=[0.36, 0.35, 0.34, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="brick"
ANCHOR=(-79.49777036, 39.15047382)
FOOTPRINTS=[
 {'gersId': '1d74504f-19dc-4f03-abcd-0bdc6137e268', 'version': 1, 'outline': [[-79.4978655, 39.1505816], [-79.4979571, 39.1504463], [-79.4976833, 39.1503348], [-79.4975917, 39.1504701], [-79.4977542, 39.1505363], [-79.4978655, 39.1505816]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000a1134207dddf53c08fb0034246934340e7d37487dedf53c0f02609d341934340fc500e0bdadf53c0b1b9b42b3e934340b590db8ad8df53c04f43af9a42934340969c6e34dbdf53c030ae02c644934340a1134207dddf53c08fb0034246934340",-79.49777036,39.15047382)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing: front +v, high false front
    s.walls(-13.3,13.3,-8.2,8.2,0,11.8)
    s.box(-13.4,13.4,-8.3,8.3,11.8,11.95,mat='roof')  # flat low roof slab (stage-5: thinned, no pitched read)
    # Stage-5: pale stucco (trim material) above corbelled cornice, brick below
    s.walls(-13.3,13.3,8.2,8.9,11.8,14.0,mat='trim')  # stuccoed upper front
    s.walls(-5.5,5.5,8.2,8.95,14.0,15.0,mat='trim')  # high central panel, stucco
    s.box(-5.7,5.7,8.1,9.05,14.9,15.05,mat='trim')  # central panel cap
    for (a,b) in [(-13.3,-10.3),(10.3,13.3)]:  # projecting end bays / corner projections
        s.walls(a,b,8.2,9.1,0,11.8)
        s.walls(a,b,8.2,9.1,11.8,13.6,mat='trim')  # stuccoed corner projection above cornice
        s.box(a-0.12,b+0.12,8.1,9.22,13.6,13.85,mat='trim')  # projection cap
    # openings/features
    W(((-10.3,8.9),(10.3,8.9)),[0.22,0.5,0.78],2.7,4.6,10.6,'arch')  # three 2-story arched windows
    W(((-13.3,9.1),(-10.3,9.1)),[0.5],1.15,8.6,10.0,'disc'); W(((10.3,9.1),(13.3,9.1)),[0.5],1.15,8.6,10.0,'disc')
    W(((-13.3,9.1),(-10.3,9.1)),[0.5],1.6,0.4,3.8); W(((10.3,9.1),(13.3,9.1)),[0.5],1.6,0.4,3.8)
    W(((-10.3,8.9),(10.3,8.9)),[0.18,0.82],2.6,0.4,3.7)  # storefronts
    W(((-10.3,8.9),(10.3,8.9)),[0.46],2.0,0,3.8,'door')  # theatre entrance
    W(((-10.3,8.9),(10.3,8.9)),[0.14,0.86],0.9,12.2,13.4)
    # side/rear arched openings: INFERENCE from 'sides flat/arched openings', rhythm labelled inferred
    for seg in [((-13.3,-8.2),(-13.3,8.2)),((13.3,8.2),(13.3,-8.2)),((13.3,-8.2),(-13.3,-8.2))]:
        W(seg,[0.2,0.4,0.6,0.8],1.1,1.2,3.6); W(seg,[0.2,0.4,0.6,0.8],1.1,5.2,8.6,'arch')
    # materials/refinement
    s.band(-13.3,13.3,8.2,8.9,11.35,11.8,mat='trim',off=0.1)  # corbelled cornice
    for u in (-13.15,13.15):
        for h in (1.2,3.2,5.2,7.2,9.2): s.box(u-0.35,u+0.35,8.75,9.2,h,h+0.9,mat='trim')  # quoins
    s.box(-3.4,1.2,8.9,10.15,3.85,4.1,mat='roof')  # marquee
    s.box(-4.6,4.6,8.9,9.02,12.35,13.35,mat='accent')  # name panel dark on stucco (no lettering)
    s.box(-4.75,4.75,8.88,8.94,12.25,12.4,mat='trim'); s.box(-4.75,4.75,8.88,8.94,13.3,13.45,mat='trim')
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 13.2/total 15.0 (central front panel) from 4-story-impression front/photo; Overture height null.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
