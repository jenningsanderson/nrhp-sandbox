#!/usr/bin/env python3
"""W. D. Burrows House (DE 42, Kenton).
Evidence: Text K-1350 'Hopewell': c.1830 '2-story, 5-bay, center-hall brick'; northern portion facing west full 2-story 3-bay side-hall, southern slightly lower 2-bay, each own chimneys, Flemish bond, massive corbelled brick cornice, full basement, 2/2 windows shutters facade, 'two front roof surfaces have wide shed dormers with double windows', rear wing L-shape short 3-bay 2-story single interior gable chimney. Photo south/west facade: 5 bays, arched entrance porch in north section, two wide dormers, three chimneys.
MATCH: REASSIGNED to named OSM candidate: top ML 71c3966e 40.6m2 score69.4 dist0.6m is outbuilding-scale, 7629f5b1 232.9m2/22c9c4ba 308.8m2 rectangles east/north are farm buildings; named 'W. D. Burrows House' 138.6m2 score49.1 dist53.8m west toward Route 42, L outline = main block+rear wing. Identity high (name+L form+road side).
Frame u at 19 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001364"; NAME="W. D. Burrows House"; GERS="374a2215-6ed1-43fd-be38-96a29fc4d5bb"
ANG=19; EAVE=6.4; TOTAL=9.8
WALL=[0.58, 0.33, 0.26, 1]; ROOF=[0.3, 0.29, 0.3, 1]; ACCENT=[0.2, 0.28, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-75.6752893857143, 39.23618415714286)
FOOTPRINTS=[
 {'gersId': '374a2215-6ed1-43fd-be38-96a29fc4d5bb', 'version': 1, 'outline': [[-75.6753069, 39.2362307], [-75.6753888, 39.2362085], [-75.6753399, 39.2361002], [-75.675187, 39.2361416], [-75.6752126, 39.2361983], [-75.6752836, 39.2361791], [-75.6753069, 39.2362307]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000d7906e3a38eb52c0d567bdce3c9e43406b05f29139eb52c0c34483143c9e4340c50bd8c438eb52c01fca0688389e4340cceb884336eb52c0d19c50e3399e434037b6e8ae36eb52c076eff2be3b9e43409c61b4d837eb52c0d63fe31d3b9e4340d7906e3a38eb52c0d567bdce3c9e4340",-75.6752893857143,39.23618415714286)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-7.4,0.5,-7.6,5.6,0,0.4,mat='trim')
    s.walls(-7.2,0.3,-1.5,5.4,0,6.4); s.roof_gable(-7.2,0.3,-1.5,5.4,6.4,9.2,axis="v",over=0.35)
    s.walls(-7.2,0.3,-7.4,-1.5,0,5.9); s.roof_gable(-7.2,0.3,-7.4,-1.5,5.9,8.5,axis="v",over=0.35)
    s.walls(0.3,6.8,-7.4,-0.7,0,5.6); s.roof_gable(0.3,6.8,-7.4,-0.7,5.6,8.0,axis="u",over=0.3)
def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    # west facade u=-7.2, v bays -5.8,-3.4,door -1.0,1.4,3.8 (t along v-7.4..5.4)
    W((-7.2,5.4),(-7.2,-7.4),[0.125,0.312,0.688,0.875],1.0,0.9,2.9)
    W((-7.2,5.4),(-7.2,-7.4),[0.125,0.312,0.5,0.688,0.875],1.0,3.8,5.7)
    W((-7.2,5.4),(-7.2,-7.4),[0.5],1.15,0.4,3.0,"door")
    W((-7.2,5.4),(0.3,5.4),[0.35,0.7],0.9,1.0,2.9); W((-7.2,5.4),(0.3,5.4),[0.35,0.7],0.9,3.9,5.8)
    W((6.8,-7.4),(6.8,-0.7),[0.3,0.7],0.9,1.0,2.8); W((6.8,-7.4),(0.3,-7.4),[0.3,0.65],0.9,1.0,2.8)
    W((0.3,-0.7),(6.8,-0.7),[0.35,0.7],0.9,3.7,5.3)
def refine(s):
    s.band(-7.2,0.3,-1.5,5.4,6.05,6.4,mat='wall',off=0.12); s.band(-7.2,0.3,-7.4,-1.5,5.55,5.9,mat='wall',off=0.12)
    # wide low shed dormers with double windows, one per front roof
    # surface (text + photo); front plane set back from the eave, shed
    # roof rising only slightly to meet the main slope
    for vc,z0 in ((2.2,0.0),(-4.6,-0.5)):
        s.seg((-6.6,vc+1.3),(-6.6,vc-1.3),6.75+z0,8.2+z0,mat='wall')
        for dv in (-1.3,1.3):
            s.B.g.triangle('wall',P(s.T(-6.6,vc+dv),6.75+z0),P(s.T(-6.6,vc+dv),8.2+z0),P(s.T(-4.55,vc+dv),8.42+z0))
        s.roof_shed_u(-6.85,-4.4,vc-1.45,vc+1.45,8.28+z0,8.58+z0,over=0.05)
        for t in (0.27,0.73): s.win(((-6.6,vc-1.3),(-6.6,vc+1.3)),t,0.95,7.0+z0,8.0+z0)
    # facade shutters (documented; photo shows them at every bay)
    for v in (3.8,1.4,-3.4,-5.8):
        for h0,h1 in ((0.9,2.9),(3.8,5.7)):
            s.box(-7.33,-7.21,v-1.02,v-0.62,h0,h1,mat='accent'); s.box(-7.33,-7.21,v+0.62,v+1.02,h0,h1,mat='accent')
    for dv in (-1.02,0.62): s.box(-7.33,-7.21,-1.0+dv,-1.0+dv+0.4,3.8,5.7,mat='accent')
    s.roof_gable(-8.7,-7.0,-2.3,0.3,3.45,4.35,axis="u",over=0.12)
    s.column(-8.45,-2.0,0.4,3.45,0.09); s.column(-8.45,0.0,0.4,3.45,0.09)
    # arched entrance opening under the pediment (photo): trim arch band
    # built as short segments between outer/inner arch curves
    for i in range(10):
        a0,a1=math.pi*i/10,math.pi*(i+1)/10
        o=[(-0.5*math.cos(a0),2.72+1.15*math.sin(a0)),(-0.5*math.cos(a1),2.72+1.15*math.sin(a1)),
           (-0.4*math.cos(a1),2.72+0.92*math.sin(a1)),(-0.4*math.cos(a0),2.72+0.92*math.sin(a0))]
        s.B.poly(s.T(-8.62,-2.15),s.T(-8.62,0.15),0.5,2.3,o,'trim',0.05)
    s.steps(((-7.2,0.3),(-7.2,-2.3)),0.5,w=1.8,top=0.4,n=2)
    s.chimney(-3.45,5.0,7.8,9.8,w=0.95,mat='wall'); s.chimney(-3.45,-1.5,7.6,9.5,w=0.9,mat='wall')
    s.chimney(-3.45,-7.0,7.2,9.1,w=0.9,mat='wall'); s.chimney(6.2,-4.05,6.8,8.7,w=0.8,mat='wall')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'North eave 6.4/ridge 9.2m, south eave 5.9/ridge 8.5m, chimneys 9.8m from Photo; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
