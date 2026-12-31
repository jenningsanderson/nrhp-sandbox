#!/usr/bin/env python3
"""Kanab (Union Pacific) Lodge (86 S 200 W, Kanab).
Evidence: Kanab (Union Pacific) Lodge, 86 S 200 W: complex 1880s-1930s. North c.1885 1.5-story brick central-passage house facing east, sandstone foundation, 3 small front dormers + larger north dormer, 1/1 windows flanking central door, corbelled chimneys, Tuscan porch columns, balcony removed/porch roof altered. South lobby/dining/kitchen 1928-32 frame square-butt shingle, sandstone foundation/fireplaces/chimneys, dining room c.74x44ft projecting east with central 2-story space, band windows 2/2, small round windows with keystones E/W, cornice returns. SW 1938 frame laundry with monitor skylight. Text Section 7 + Photos pp.1-12 viewed.
MATCH: Point-in-footprint top candidate 71042395 (score 90, 1142 m2, 48.3x39.3 m) merged complex outline; modelled as subdivided house/lobby/dining/laundry volumes inside footprint. Identity held (merged complex).
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF='03000153'; NAME='Kanab (Union Pacific) Lodge'; GERS='71042395-86b4-4523-80c9-a13f5064582a'
ANG=0; EAVE=5.2; TOTAL=8.8
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.45, 0.38, 0.32, 1]; ACCENT=[0.2, 0.23, 0.21, 1]; TEXTURE='shingle'
ANCHOR=(-112.53336791764707, 37.04669574705882)
FOOTPRINTS=[
 {'gersId': '71042395-86b4-4523-80c9-a13f5064582a', 'version': 1, 'outline': [[-112.5336295, 37.0465906], [-112.5336289, 37.0465306], [-112.5331831, 37.0465334], [-112.5331839, 37.0466153], [-112.5331014, 37.0466158], [-112.5331027, 37.0467513], [-112.5331375, 37.0467511], [-112.5331387, 37.0468864], [-112.5333891, 37.0468849], [-112.5333884, 37.0468056], [-112.5332872, 37.0468062], [-112.5332855, 37.0466267], [-112.5334616, 37.0466257], [-112.5334628, 37.046753], [-112.5335855, 37.0467523], [-112.533645, 37.0467083], [-112.5336438, 37.0465905], [-112.5336295, 37.0465906]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
# Panelised walls: single-quad walls overpaint openings in painter renders and read as blank.
install_panelization(Builder,[True,2.5])
PTS=footprint_from_wkb('0103000000010000001200000093ab58fc26225cc088a647aef6854240d46cd4f926225cc0b2a1f6b6f4854240ea5102ac1f225cc0fa9573cef48542403d505daf1f225cc0227f7a7df7854240eb9c55551e225cc00a3dac81f7854240327ac95a1e225cc0d24554f2fb8542405bb1bfec1e225cc0a9c6a6f0fb854240d82ec8f11e225cc04750a15f00864240be22090c23225cc08f160c53008642403684190923225cc084a2d4b9fd85424007d8a26021225cc00120ddbefd854240967b815921225cc069cf1bddf7854240ff6a1f3c24225cc09953b8d4f78542407ce8274124225cc0b5fe9600fc854240ab07cc4326225cc0a3c1b7fafb85424022ab5b3d27225cc0d3799e89fa854240a42d533827225cc0f3e670adf685424093ab58fc26225cc088a647aef6854240',-112.53336791764707,37.04669574705882)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)

    s.box(-2.2,20.7,5.8,21.4,0,0.5,mat='trim'); s.box(7.0,24.0,-9.1,6.4,0,0.5,mat='trim'); s.box(-8.7,7.6,-8.0,12.5,0,0.5,mat='trim'); s.box(-24.9,16.7,-18.6,-7.4,0,0.5,mat='trim'); s.box(-19.6,-1.6,0.9,15.5,0,0.5,mat='trim')
    s.walls(-1.9,20.4,6.1,21.1,0.5,5.0)
    s.roof_gable(-1.9,20.4,6.1,21.1,5.0,8.2,axis='v',over=0.5)
    s.walls(7.3,23.7,-8.8,6.1,0.5,5.2)
    s.roof_gable(7.3,23.7,-8.8,6.1,5.2,8.8,axis='u',over=0.5)
    s.walls(-8.4,7.3,-7.7,12.2,0.5,4.2)
    s.roof_gable(-8.4,7.3,-7.7,12.2,4.2,6.6,axis='u',over=0.45)
    s.walls(-24.6,16.4,-18.3,-7.7,0.5,4.6)
    s.roof_gable(-24.6,16.4,-18.3,-7.7,4.6,7.0,axis='u',over=0.45)
    s.walls(-19.3,-1.9,1.2,15.2,0.5,3.8)
    s.roof_hip(-19.3,-1.9,1.2,15.2,3.8,5.6,3.5,over=0.4)
 
    W((20.4,6.1),(20.4,21.1),[0.25,0.75],1.05,1.1,3.5)
    W((20.4,6.1),(20.4,21.1),[0.5],1.2,0.5,3.4,'door')
    W((23.7,-8.8),(23.7,6.1),[0.2,0.45,0.7,0.9],1.4,1.2,3.6)
    W((7.3,-8.8),(23.7,-8.8),[0.3,0.65],1.3,1.2,3.6)
    W((-24.6,-18.3),(16.4,-18.3),[0.2,0.45,0.7,0.9],1.2,1.1,3.4)
    for v in (9.5,13.6,17.7): s.dormer(19.6,v,'E',4.8,w=1.15,h=1.4,depth=1.5)
    s.dormer(9.0,20.3,'N',4.8,w=1.7,h=1.6,depth=1.7)
    s.roof_hip(20.4,22.4,6.1,21.1,3.5,4.15,0.8,over=0.25)
    for v in (7.0,11.0,15.0,19.0,20.5): s.column(22.15,v,0.5,3.5,0.14)
    s.win(((23.7,-8.8),(23.7,6.1)),0.5,0.85,6.2,7.1,'disc')
    s.win(((7.3,-8.8),(7.3,6.1)),0.5,0.85,6.2,7.1,'disc')
 
    s.band(-1.9,20.4,6.1,21.1,4.7,5.02,mat='trim',off=0.09)
    s.chimney(9.0,10.0,6.8,8.9,0.85,mat='trim'); s.chimney(15.5,-6.5,6.8,9.3,1.1,mat='trim')
    s.chimney(-4.0,-13.0,6.0,7.8,1.0,mat='trim')
    s.rail(((22.15,6.5),(22.15,20.7)),0.5,1.45,n=16)
    s.steps(((20.4,6.1),(20.4,21.1)),0.5,w=2.0,top=0.5,n=3)

    # stage-5: distinct volumes - junction pilasters/bands, house vs lobby/dining/laundry
    for u,v in ((20.4,6.1),(7.3,-8.8),(-8.4,-7.7),(-1.9,6.1)):
        s.box(u-0.28,u+0.28,v-0.28,v+0.28,0.5,5.2,mat='trim')
    s.band(7.3,23.7,-8.8,6.1,4.85,5.22,mat='trim',off=0.09)
    s.band(-8.4,7.3,-7.7,12.2,3.85,4.22,mat='trim',off=0.09)
    s.band(-24.6,16.4,-18.3,-7.7,4.25,4.62,mat='trim',off=0.09)
    # c.1885 house: regular 1/1 sash all sides, porch entablature/deck, corbelled chimney caps
    W((-1.9,21.1),(20.4,21.1),[0.2,0.45,0.7,0.9],1.05,1.1,3.5)
    W((-1.9,6.1),(20.4,6.1),[0.25,0.55,0.85],1.05,1.1,3.5)
    W((20.4,6.1),(20.4,21.1),[0.38,0.62],1.0,3.85,4.75)
    s.box(20.4,22.4,6.1,21.1,0.3,0.52,mat='trim'); s.box(22.0,22.32,6.1,21.1,3.18,3.52,mat='trim')
    for u,v in ((9.0,10.0),(15.5,-6.5)): s.box(u-0.62,u+0.62,v-0.62,v+0.62,8.55,8.9,mat='trim')
    # dining: continuous band windows with trim strips, round keystone windows, cornice returns
    W((23.7,-8.8),(23.7,6.1),[0.32,0.58,0.82],1.35,1.2,3.6)
    s.box(23.68,23.9,-8.8,6.1,3.62,3.88,mat='trim'); s.box(23.68,23.9,-8.8,6.1,0.95,1.2,mat='trim')
    s.win(((23.7,-8.8),(23.7,6.1)),0.5,1.15,5.9,7.1,'disc')
    s.win(((7.3,-8.8),(23.7,-8.8)),0.5,1.0,5.7,6.8,'disc')
    W((7.3,-8.8),(23.7,-8.8),[0.15,0.5,0.85],1.3,1.2,3.6)
    for u in (7.3,23.7): s.box(u-0.5,u+0.5,-9.05,-8.55,4.85,5.25,mat='trim')
    # lobby + laundry regular windows; monitor skylight seated on laundry ridge
    W((-8.4,-7.7),(-8.4,12.2),[0.2,0.45,0.7,0.9],1.15,1.1,3.4)
    W((-24.6,-18.3),(-24.6,-7.7),[0.35,0.7],1.1,1.1,3.4)
    W((-24.6,-18.3),(16.4,-18.3),[0.32,0.58,0.82],1.2,1.1,3.4)
    s.box(-14.5,-7.5,-14.2,-11.8,6.55,7.45,mat='trim'); s.roof_hip(-14.5,-7.5,-14.2,-11.8,7.45,7.95,1.0,over=0.18)
    W((-14.5,-14.2),(-7.5,-14.2),[0.2,0.5,0.8],1.1,6.7,7.3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'House eave 5.0/ridge 8.2, dining central space top 8.8, additions eave 3.8-5.2 m from photos; Overture height 4.6 m is complex average.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
