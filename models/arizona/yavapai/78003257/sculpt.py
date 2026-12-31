#!/usr/bin/env python3
"""Wells House (78003257), 303 S. Cortez, Prescott.
Evidence: 1878-79 Victorian Italianate 2-story wood frame, symmetrical plan/front, clapboard, shingle roof with intersecting ridges, decorative gable tie beams, tall windows/central mass, pair of corbeled chimneys, porch modified c.1890. Front photo viewed.
MATCH: nearest 18.5m score21.5, margin 12.0; 240m2 irregular plan fits house+porch/additions. identity_held: assumptive nearest <=25m on S. Cortez; footprint includes porch/addition mass. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, explicit modelled-wall ranges in build(); openings on those walls.
No procedural generator; dimensions/features hand-specified from nomination+photos."""
import math, sys
from pathlib import Path
REF="78003257"; NAME="Wells House"; GERS="c162a7a4-754b-40aa-88ff-f6334a4d94b3"
ANG=0; EAVE=6.2; TOTAL=9.3
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.34, 0.3, 0.27, 1]; ACCENT=[0.2, 0.24, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-112.4684347,34.53772629)
FOOTPRINTS=[{'gersId': 'c162a7a4-754b-40aa-88ff-f6334a4d94b3', 'version': 2, 'outline': [[-112.4683467, 34.5378001], [-112.4685469, 34.537799], [-112.4685461, 34.5376972], [-112.4685081, 34.5376974], [-112.4685079, 34.5376706], [-112.4683819, 34.5376712], [-112.4683821, 34.5377004], [-112.4683459, 34.5377006], [-112.4683467, 34.5378001]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000021ec6f64f91d5cc08ca438a2d64441401a0923acfc1d5cc02769fe98d6444140c60ac8a8fc1d5cc04c930843d34441404fda6509fc1d5cc07612b644d3444140bb1a8f08fc1d5cc0a682e563d244414074a213f8f91d5cc02300ee68d24441400962eaf8f91d5cc0e785e05dd3444140ceed1461f91d5cc011058e5fd344414021ec6f64f91d5cc08ca438a2d6444140",-112.4684347,34.53772629)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W_(seg,t,w,h0,h1,kind="rect"): s.win(seg,t,w,h0,h1,kind)
    # Stage 5 fix: compact symmetrical mass centred in elongated footprint;
    # central front gable with legible tie beams, Italianate hooded windows.
    s.walls(-6.0,4.0,-5.0,5.0,0,EAVE); s.roof_gable(-6.0,4.0,-5.0,5.0,EAVE,8.4,axis='u',over=0.35)
    s.walls(4.0,5.8,-2.6,2.6,0,EAVE); s.roof_gable(4.0,5.8,-2.6,2.6,EAVE,8.7,axis='u',over=0.3)
    # east porch, symmetrical about centreline v=0
    s.box(5.8,7.4,-3.8,3.8,0,0.45,mat='trim'); s.roof_hip(5.8,7.4,-3.8,3.8,3.7,4.5,inset=0.8,over=0.25)
    for v in (-3.5,-1.75,1.75,3.5): s.column(7.2,v,0.45,3.7,0.13)
    s.rail(((7.4,-3.8),(7.4,-0.9)),0.45,1.3,n=5); s.rail(((7.4,0.9),(7.4,3.8)),0.45,1.3,n=5)
    E=((5.8,-2.6),(5.8,2.6)); N=((-6.0,5.0),(4.0,5.0)); S=((4.0,-5.0),(-6.0,-5.0)); W=((-6.0,5.0),(-6.0,-5.0))
    NE=((4.0,2.6),(4.0,5.0)); SE=((4.0,-5.0),(4.0,-2.6))
    W_(E,0.5,1.3,0.45,3.0,'door'); W_(E,0.5,0.9,4.1,6.0)
    for t in (0.18,0.82):
        W_(E,t,0.9,1.0,3.1); W_(E,t,0.85,4.1,6.0)
    for seg in (N,S):
        for t in (0.2,0.5,0.8): W_(seg,t,0.9,1.0,3.1); W_(seg,t,0.85,4.1,6.0)
    for t in (0.3,0.7): W_(W,t,0.9,1.0,3.1); W_(W,t,0.85,4.1,6.0)
    W_(NE,0.5,0.85,1.0,3.1); W_(SE,0.5,0.85,1.0,3.1)
    # Italianate window hoods + sill bands on front, bracketed cornice
    for v in (-1.66,0.0,1.66):
        s.box(5.78,6.02,v-0.62,v+0.62,3.18,3.42,mat='trim')
        s.box(5.78,6.02,v-0.58,v+0.58,6.05,6.28,mat='trim')
    s.band(-6.0,4.0,-5.0,5.0,3.5,3.72,mat='trim',off=0.08); s.band(4.0,5.8,-2.6,2.6,3.5,3.72,mat='trim',off=0.08)
    s.band(-6.0,4.0,-5.0,5.0,5.9,6.2,mat='trim',off=0.1); s.band(4.0,5.8,-2.6,2.6,5.9,6.2,mat='trim',off=0.1)
    for u,v in ((-6.0,-5.0),(-6.0,5.0),(5.8,-2.6),(5.8,2.6)): s.box(u-0.18,u+0.18,v-0.18,v+0.18,0,EAVE,mat='trim')
    # decorative gable tie beams: tie, king post, stepped diagonal braces
    s.box(5.78,6.0,-2.1,2.1,6.95,7.22,mat='accent')
    s.box(5.78,6.0,-0.14,0.14,7.22,8.35,mat='accent')
    for i in range(4):
        s.box(5.78,6.0,0.25+i*0.42,0.62+i*0.42,7.95-i*0.2,8.18-i*0.2,mat='accent')
        s.box(5.78,6.0,-0.62-i*0.42,-0.25-i*0.42,7.95-i*0.2,8.18-i*0.2,mat='accent')
    # pair of corbelled chimneys, symmetrical
    for v in (-2.5,2.5):
        s.box(-1.55,-0.45,v-0.55,v+0.55,7.0,7.35,mat='accent')
        s.chimney(-1.0,v,7.2,9.3,0.75,mat='accent')
    s.steps(E,0.5,w=2.0,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 9.3m from nomination storeys/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
