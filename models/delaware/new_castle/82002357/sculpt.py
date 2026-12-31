#!/usr/bin/env python3
"""St. Georges Cemetery Caretaker's House (Kirkwood and St. Georges Rd., St. Georges).
Evidence: L shaped, one-and-a-half story, gable roof, brick common bond, slate shingles; one-story porch shelters main entrance in right angle of two wings, four-panel door rectangular transom, porch chamfered piers shaped brackets; symmetrically placed 4/4 double windows on gable ends and 4/4 elsewhere, wooden lintels lug sills; king posts through ridge overhang, foliage bargeboards gable ends; modern aluminum siding addition north end (Text p.24). Photo p.1: two brick gable wings, porch in inner angle, white bargeboard trim, two chimneys, white siding addition at side. Garage candidate/other buildings rejected by exact name.
MATCH: top candidate score 60.3 dist 4.7m area 106.9m2 name "St. Georges Cemetery Caretaker's House" evidence ['dist 4.7m', "name-sim 1.00 'St. Georges Cemetery Caretaker's House'"]; anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="82002357"; NAME="St. Georges Cemetery Caretaker's House"; GERS="ecfb6efd-c7ed-40f2-9e8d-ff0002ba4eff"
ANG=0; EAVE=3.7; TOTAL=6.8
WALL=[0.55, 0.33, 0.27, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.16, 0.19, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-75.66955798181817, 39.56026587272727)
FOOTPRINTS=[
 {'gersId': 'ecfb6efd-c7ed-40f2-9e8d-ff0002ba4eff', 'version': 2, 'outline': [[-75.6695581, 39.5603018], [-75.6696198, 39.5603038], [-75.6696238, 39.5602005], [-75.6695581, 39.5602025], [-75.6695608, 39.5602191], [-75.669534, 39.5602211], [-75.6695366, 39.5602501], [-75.6695152, 39.5602501], [-75.6695098, 39.5603369], [-75.6695635, 39.5603369], [-75.6695581, 39.5603018]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b0000006791370adaea52c0e97129f8b7c743404370010ddbea52c08a69f008b8c74340e367c81ddbea52c0f75965a6b4c743406791370adaea52c098512cb7b4c74340c0ab8a15daea52c01a8c6c42b5c74340d86322a5d9ea52c0bb833353b5c74340671e0ab0d9ea52c0558a7846b6c74340320b4856d9ea52c0558a7846b6c743407fd6a13fd9ea52c0fb1e9a1eb9c7434019c6dd20daea52c0fb1e9a1eb9c743406791370adaea52c0e97129f8b7c74340",-75.66955798181817,39.56026587272727)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-5.6,0.0,-7.2,4.2,0,0.35,mat='trim'); s.box(0.0,4.1,-1.7,7.9,0,0.35,mat='trim')
    s.walls(-5.6,0.0,-7.2,4.2,0,3.7)  # west wing, gable south
    s.roof_gable(-5.6,0.0,-7.2,4.2,3.7,6.5,axis="v",over=0.45)
    s.walls(0.0,4.1,-1.7,5.4,0,3.7)  # east wing, gable south, porch in SE inner angle
    s.roof_gable(0.0,4.1,-1.7,5.4,3.7,6.3,axis="v",over=0.45)
    s.walls(0.0,4.1,5.4,7.9,0,2.9,mat='trim')  # modern aluminum-siding addition, north end
    s.roof_shed_v(0.0,4.1,5.4,7.9,3.4,2.9)
    s.box(0.0,4.1,-5.0,-1.7,0,0.35,mat='trim')  # porch deck in right angle
    s.roof_hip(0.0,4.1,-5.0,-1.7,3.05,3.75,1.0,over=0.2)

def openings(s):
    s.win(((-3.7,-7.2),(-1.9,-7.2)),0.5,1.65,1.0,2.8)  # double 4/4 gable end
    s.win(((-3.25,-7.2),(-2.35,-7.2)),0.5,0.85,4.3,5.8)
    s.win(((1.2,-1.7),(2.9,-1.7)),0.5,1.55,1.0,2.8); s.win(((1.65,-1.7),(2.45,-1.7)),0.5,0.75,4.2,5.6)
    s.win(((0.0,-4.2),(0.0,-3.2)),0.5,0.95,0.35,2.6,"door")  # entrance in right angle
    s.win(((0.0,-2.9),(0.0,-2.1)),0.5,0.75,1.0,2.7)
    for v in (-5.0,-1.5,2.0): s.win(((-5.6,v+0.45),(-5.6,v-0.45)),0.5,0.85,1.0,2.7)
    for v in (0.5,3.5): s.win(((4.1,v-0.45),(4.1,v+0.45)),0.5,0.85,1.0,2.7)
    s.win(((4.1,6.2),(4.1,7.0)),0.5,0.75,1.0,2.4)

def refine(s):
    for u,v in ((0.25,-4.75),(2.05,-4.85),(3.85,-4.75)): s.column(u,v,0.35,3.05,0.13)  # chamfered porch piers
    s.chimney(-2.8,1.8,5.6,6.8,0.7,mat='accent'); s.chimney(2.05,3.2,5.4,6.6,0.65,mat='accent')
    s.box(-2.95,-2.65,-7.75,-7.45,6.35,6.8,mat='trim'); s.box(1.9,2.2,-2.25,-1.95,6.15,6.55,mat='trim')  # king-post finials
    s.band(-5.6,0.0,-7.2,4.2,3.45,3.7,mat='trim',off=0.08); s.band(0.0,4.1,-1.7,5.4,3.45,3.7,mat='trim',off=0.08)  # barge/eave trim line
    s.steps(((1.2,-5.0),(2.9,-5.0)),0.5,w=1.7,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.7/ridge 6.5 (1.5 story, Photo p.1); Overture height 5.18 m between eave and ridge, consistent. Total 6.8 = chimney/king post.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
