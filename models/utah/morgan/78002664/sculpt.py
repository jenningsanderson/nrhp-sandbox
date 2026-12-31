#!/usr/bin/env python3
"""Heiner, Daniel, House (543 N. 700 East, Morgan).
Evidence: Daniel Heiner House, five-over-five I-form central-hall house, two-story porch almost full facade width with columns matching five-part facade division, porch railings/balustrades, stucco walls originally scored as cut stone, painted slate blue, shingle roof (asphalt covered). Photo 1 viewed: 6 porch columns, centre door, 2 windows each side both floors, end chimneys, quoins.
MATCH: Top candidate 18b0fe45 score 35.0, dist 5.0 m, 168 m2 rotated square trace (body+two-story porch), margin 10.1 over 303 m2 neighbour. Accepted; square trace is porch-inclusive.
Frame u at 47.5 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78002664"; NAME='Heiner, Daniel, House'; GERS="18b0fe45-951c-46e7-b0d6-fadded2a17de"
ANG=47.5; EAVE=6.8; TOTAL=9.4
WALL=[0.35, 0.44, 0.55, 1]; ROOF=[0.56, 0.53, 0.49, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="stucco"
ANCHOR=(-111.67750625, 41.0507706)
FOOTPRINTS=[
 {'gersId': '18b0fe45-951c-46e7-b0d6-fadded2a17de', 'version': 5, 'outline': [[-111.6775137, 41.0508531], [-111.6776158, 41.0507681], [-111.6774987, 41.0506881], [-111.6773968, 41.0507731], [-111.6775137, 41.0508531]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e3056c625ceb5bc03ab3b85a828644402f10a90e5eeb5bc00c97b0917f86444048e581235ceb5bc0f0e599f27c864440909a1b785aeb5bc01e02a2bb7f864440e3056c625ceb5bc03ab3b85a82864440",-111.67750625,41.0507706)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-6.7,6.7,-6.7,6.7,0,0.5,mat='trim')
    s.walls(-6.5,6.5,-4.0,6.5,0.5,6.8)  # I-form body, facade -v
    s.roof_gable(-6.5,6.5,-4.0,6.5,6.8,8.7,axis='u',over=0.4)  # shallower main roof
    s.box(-6.5,6.5,-6.6,-3.9,3.35,3.6,mat='trim')  # porch balcony deck
    s.roof_shed_v(-6.5,6.5,-6.85,-3.85,5.85,6.45,over=0.12)  # distinct low porch roof below main eave
    for u in (-6.2,-3.7,-1.25,1.25,3.7,6.2):
        s.column(u,-6.35,0.5,3.35,0.14); s.column(u,-6.35,3.6,5.95,0.13)
    # openings/features

    W(((-6.5,-4.0),(6.5,-4.0)),[0.5],1.25,0.5,2.9,'door')
    W(((-6.5,-4.0),(6.5,-4.0)),[0.12,0.3,0.7,0.88],1.15,1.0,3.0); W(((-6.5,-4.0),(6.5,-4.0)),[0.12,0.3,0.5,0.7,0.88],1.15,4.1,6.1)
    W(((6.5,-4.0),(6.5,6.5)),[0.3,0.7],1.05,1.0,3.0); W(((6.5,-4.0),(6.5,6.5)),[0.3,0.7],1.05,4.1,6.1)
    W(((-6.5,6.5),(-6.5,-4.0)),[0.3,0.7],1.05,1.0,3.0); W(((-6.5,6.5),(-6.5,-4.0)),[0.3,0.7],1.05,4.1,6.1)
    W(((-6.5,6.5),(6.5,6.5)),[0.2,0.5,0.8],1.05,1.0,3.0); W(((-6.5,6.5),(6.5,6.5)),[0.2,0.5,0.8],1.05,4.1,6.1)
    # materials/refinement

    s.rail(((-6.35,-6.35),(6.35,-6.35)),3.6,4.55,n=26)
    s.rail(((-6.35,-6.35),(-6.35,-4.1)),3.6,4.55,n=5); s.rail(((6.35,-6.35),(6.35,-4.1)),3.6,4.55,n=5)
    s.chimney(-5.6,1.2,7.8,9.4,0.8,mat='trim'); s.chimney(5.6,1.2,7.8,9.4,0.8,mat='trim')  # end chimneys seated on roof
    for u in (-6.55,6.55):
        for h in (0.9,1.9,2.9,4.2,5.2,6.2): s.box(u-0.22,u+0.22,-4.22,-3.78,h,h+0.5,mat='trim')  # quoins
    s.steps(((-6.5,-6.6),(6.5,-6.6)),0.5,w=2.0,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8 m / total 9.4 m (chimneys; ridge 8.7 m) from nomination description + photo proportion; Overture height 4.271670341491699 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
