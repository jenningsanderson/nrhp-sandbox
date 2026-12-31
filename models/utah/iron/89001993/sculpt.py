#!/usr/bin/env python3
"""US Post Office--Cedar City Main (10 N. Main, Cedar City).
Evidence: US Post Office Cedar City Main, 10 N Main: Neo-Classical Revival 2-story red tapestry brick on raised granite basement, flat tar roof, 7 flat-arched bays symmetrical west facade, 5 central bays recessed fronted by 6 engaged fluted terra-cotta Ionic colossal columns, terra-cotta entablature/dentil cornice/belt course, solid brick parapet with terra-cotta coping, granite steps/landing/buttresses with cast-iron lanterns, molded terra-cotta entry, 1/1 double-hung first floor, square 2-light second floor, end wings pedimented frontispieces, side facades 5 bays, rear U-shaped 2nd floor + loading platform. Text Section 7 + Photos pp.1-6 viewed.
MATCH: Top candidate 452b962a named 'Cedar City Offices' (2.0 m, score 38.0, 1400 m2 merged): west 21x29 m block is post office (west facade, 7 bays), east merged annex not modelled. Name/address convergence; identity held (merged).
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF='89001993'; NAME='US Post Office--Cedar City Main'; GERS='452b962a-fe1c-459f-8532-2ec15f5db1cc'
ANG=0; EAVE=9.4; TOTAL=10.6
WALL=[0.6, 0.34, 0.3, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.17, 0.2, 0.23, 1]; TEXTURE='brick'
ANCHOR=(-113.06119256666666, 37.67773928333333)
FOOTPRINTS=[
 {'gersId': '452b962a-fe1c-459f-8532-2ec15f5db1cc', 'version': 3, 'outline': [[-113.0612166, 37.677737], [-113.061248, 37.6777265], [-113.0612477, 37.6778104], [-113.061491, 37.6778099], [-113.0614907, 37.6775462], [-113.0612558, 37.6775504], [-113.0612555, 37.6776144], [-113.0609075, 37.6776063], [-113.0609065, 37.6778987], [-113.0610498, 37.677899], [-113.0610862, 37.6778559], [-113.0611555, 37.6778167], [-113.0612166, 37.677737]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
# Panelised walls: single-quad walls overpaint openings in painter renders and read as blank.
install_panelization(Builder,[True,2.5])
PTS=footprint_from_wkb('0103000000010000000d0000003abe07f9ea435cc003250516c0d64240823cbb7ceb435cc0f790f0bdbfd64240221d797beb435cc0c071be7dc2d64240e57ff277ef435cc0d8b38c79c2d642408560b076ef435cc0b94379d5b9d642402e6c729deb435cc024b2b4f8b9d64240cf4c309ceb435cc03ba69311bcd64240312592e8e5435cc02308a1cdbbd64240496760e4e5435cc01e407562c5d642405a9b6b3de8435cc0dc7ef964c5d642402acf17d6e8435cc048f36cfbc3d642401d1ec2f8e9435cc0619797b2c2d642403abe07f9ea435cc003250516c0d64240',-113.06119256666666,37.67773928333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)

    s.box(-26.6,-5.2,-21.6,8.1,0,1.1,mat='trim')
    s.walls(-26.3,-5.6,-21.3,7.8,1.1,9.4)
    s.box(-26.5,-5.4,-21.5,8.0,9.4,9.65,mat='roof')
 
    W((-26.3,-21.3),(-26.3,7.8),[0.10,0.24,0.38,0.62,0.76,0.90],1.25,1.9,5.0)
    W((-26.3,-21.3),(-26.3,7.8),[0.5],1.7,1.1,4.6,'door')
    W((-26.3,-21.3),(-26.3,7.8),[0.10,0.24,0.38,0.50,0.62,0.76,0.90],1.15,6.0,8.2)
    W((-26.3,7.8),(-5.6,7.8),[0.18,0.42,0.66,0.88],1.2,1.9,5.0)
    W((-26.3,-21.3),(-5.6,-21.3),[0.18,0.42,0.66,0.88],1.2,1.9,5.0)
    W((-26.3,7.8),(-5.6,7.8),[0.18,0.42,0.66,0.88],1.1,6.0,8.2)
    W((-26.3,-21.3),(-5.6,-21.3),[0.18,0.42,0.66,0.88],1.1,6.0,8.2)
    for v in (-16.5,-12.4,-8.3,-4.2,-0.1,4.0): s.column(-26.62,v,1.1,8.35,0.42)
    for v in (-16.5,-12.4,-8.3,-4.2,-0.1,4.0): s.box(-26.95,-26.15,v-0.48,v+0.48,8.3,8.75,mat='trim')
    s.steps(((-26.3,-21.3),(-26.3,7.8)),0.5,w=3.0,top=1.1,n=6)
 
    s.band(-26.3,-5.6,-21.3,7.8,8.35,9.05,mat='trim',off=0.16)
    s.band(-26.3,-5.6,-21.3,7.8,9.4,10.35,mat='wall',off=0.13)
    s.band(-26.3,-5.6,-21.3,7.8,1.1,1.55,mat='trim',off=0.1)
    s.brackets(((-26.45,-21.3),(-26.45,7.8)),8.3,n=22)
    for v in (-18.4,5.0): s.pyramid(-26.45,v,0.85,1.15,5.15,5.95,mat='trim')
    s.box(-26.55,-26.3,-10.5,-3.0,8.55,8.95,mat='trim')

    # stage-5: Neo-Classical west front - recessed central bays, entablature, pedimented end wings
    s.seg((-26.3,-16.8),(-26.3,4.3),1.1,8.35,'accent',0.03)
    for v in (-16.5,-12.4,-8.3,-4.2,-0.1,4.0):
        s.box(-27.05,-26.15,v-0.55,v+0.55,1.1,1.65,mat='trim')
        s.box(-27.05,-26.15,v-0.58,v+0.58,7.75,8.38,mat='trim')
    s.box(-27.0,-26.2,-21.3,7.8,8.35,9.1,mat='trim'); s.box(-26.95,-26.25,-21.3,7.8,5.15,5.5,mat='trim')
    for v in (-18.4,5.0):
        s.box(-26.95,-26.2,v-1.65,v+1.65,5.5,5.85,mat='trim'); s.pyramid(-26.58,v,0.55,1.85,5.85,6.75,mat='trim')
    # granite steps, buttresses and lanterns; parapet coping
    s.box(-28.3,-26.3,-9.6,-3.9,0,0.55,mat='trim')
    for v in (-9.3,-4.2):
        s.box(-27.6,-26.3,v-0.45,v+0.45,0,2.2,mat='trim')
        s.column(-27.35,v,2.2,3.15,0.09); s.box(-27.62,-27.08,v-0.27,v+0.27,3.15,3.85,mat='accent')
        s.pyramid(-27.35,v,0.36,0.36,3.85,4.3,mat='roof')
    s.band(-26.3,-5.6,-21.3,7.8,10.15,10.42,mat='trim',off=0.16)
    # side facades to 5 bays both floors; flat-arch lintels west
    W((-26.3,7.8),(-5.6,7.8),[0.55],1.2,1.9,5.0); W((-26.3,-21.3),(-5.6,-21.3),[0.55],1.2,1.9,5.0)
    W((-26.3,7.8),(-5.6,7.8),[0.55],1.1,6.0,8.2); W((-26.3,-21.3),(-5.6,-21.3),[0.55],1.1,6.0,8.2)
    W((-5.6,-21.3),(-5.6,7.8),[0.14,0.32,0.5,0.68,0.86],1.2,1.9,5.0)
    W((-5.6,-21.3),(-5.6,7.8),[0.14,0.32,0.5,0.68,0.86],1.1,6.0,8.2)
    for v in (-17.85,-13.55,-9.25,-4.95,-0.65):
        s.box(-5.62,-5.4,v-0.6,v+0.6,1.9,5.0,mat='accent'); s.box(-5.62,-5.4,v-0.55,v+0.55,6.0,8.2,mat='accent')
    for v in (-18.4,-14.45,-10.35,-6.25,-2.15,1.95,5.0):
        s.box(-26.55,-26.22,v-0.78,v+0.78,5.02,5.3,mat='trim')
        s.box(-26.55,-26.22,v-0.72,v+0.72,8.22,8.48,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Parapet eave 9.4/total 10.6 m from photos (2 story + raised basement); Overture height 9.1 m supports.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
