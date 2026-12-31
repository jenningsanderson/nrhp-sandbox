#!/usr/bin/env python3
"""Fleming House (NE of Smyrna on DE 9, Smyrna).
Evidence: NPS Text Sec.7 + Photos facade viewed. Quoted: 'five-bay, single-pile, two-and-a-half story center hall plan frame structure with a two-story frame wing, both sheathed with clapboard'; 'gable roof of the main section has two interior end chimneys, a box cornice with bed moulding, and dormers on the facade'; 'Greek revival gable dormers... ornate pilasters'; '1/1 double hung sashes'; 'frame facade porch has trabeated Greek revival posts'; outbuildings NOT modelled.
MATCH: Accept top candidate (score 44.3, exact name 'Fleming House', dist 20.7 m). Note second candidate b7b5b400 (score 38.3, dist 1.7 m, 99 m2, unnamed) is closer to the NRHP point but unnamed/smaller; exact-name footprint with main+wing plan is the defensible identity, recorded here. Footprint merged main+wing+porches: main read u-6.9..6.45, v-5.1..5.67 (facade south v=-5.1), wing north-west u-6.7..2.05, v5.67..10.7, low south porch strip v-7.2..-5.1.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000934"; NAME="Fleming House"; GERS="bfa4e6a8-6c19-4cfb-a077-fa99e0228fc0"
ANG=0; EAVE=6.4; TOTAL=9.6
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.32, 0.33, 0.35, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-75.55086743, 39.3547131)
FOOTPRINTS=[
 {'gersId': 'bfa4e6a8-6c19-4cfb-a077-fa99e0228fc0', 'version': 1, 'outline': [[-75.5509454, 39.35481], [-75.5509481, 39.3546773], [-75.5509113, 39.3546746], [-75.5509132, 39.3546524], [-75.5508408, 39.3546482], [-75.5508408, 39.354669], [-75.5507925, 39.3546669], [-75.5507925, 39.3547644], [-75.5508462, 39.3547623], [-75.5508435, 39.3548059], [-75.5509454, 39.35481]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b0000006db87eb042e352c09a25016a6aad4340c6d2d1bb42e352c01911d61066ad4340cc1f782142e352c067dc2ffa65ad4340d23b702942e352c055b9f53f65ad43405c53c5f940e352c0ea4aba1c65ad43405c53c5f940e352c0d8f335cb65ad434074982f2f40e352c0a23c98b965ad434074982f2f40e352c07de47beb68ad43400e886b1041e352c0472dded968ad4340b56d180541e352c0c4769c476aad43406db87eb042e352c09a25016a6aad4340",-75.55086743,39.3547131)
T,_th=uv_transform(ANG)
def massing(s):
 s.walls(-6.9,6.45,-5.1,5.67,0,6.4); s.roof_gable(-6.9,6.45,-5.1,5.67,6.4,9.2,axis='u',over=0.35)  # main section
 s.walls(-6.7,2.05,5.67,10.7,0,5.6); s.roof_gable(-6.7,2.05,5.67,10.7,5.6,8.0,axis='v',over=0.3)  # two-storey wing
 s.walls(-3.9,2.3,-7.2,-5.1,0,0.35,mat='trim')  # porch deck in merged footprint strip

def openings(s):
 for t in (0.12,0.31,0.69,0.88):
  s.win(((6.45,-5.1),(-6.9,-5.1)),t,1.0,1.0,3.1); s.win(((6.45,-5.1),(-6.9,-5.1)),t,0.95,3.9,5.8)
 s.win(((6.45,-5.1),(-6.9,-5.1)),0.5,1.3,0.2,3.1,'door'); s.win(((6.45,-5.1),(-6.9,-5.1)),0.5,0.95,3.9,5.8)
 for t in (0.3,0.7):
  s.win(((6.45,-5.1),(6.45,5.67)),t,0.9,1.1,3.0); s.win(((6.45,-5.1),(6.45,5.67)),t,0.85,3.9,5.7)
  s.win(((-6.9,5.67),(-6.9,-5.1)),t,0.9,1.1,3.0)
  s.win(((2.05,10.7),(-6.7,10.7)),t,0.9,1.1,3.0); s.win(((2.05,10.7),(-6.7,10.7)),t,0.85,3.6,5.2)
 s.win(((-6.7,10.7),(-6.7,5.67)),0.5,0.9,1.1,3.0)

def refine(s):
 s.band(-6.9,6.45,-5.1,5.67,6.1,6.4,mat='trim',off=0.12)  # box cornice
 s.chimney(-6.4,0.3,7.8,9.6,w=0.9); s.chimney(5.95,0.3,7.8,9.6,w=0.9)  # interior end chimneys
 s.dormer(-3.6,-4.8,'S',6.5,w=1.15,h=1.4); s.dormer(0.2,-4.8,'S',6.5,w=1.15,h=1.4); s.dormer(3.9,-4.8,'S',6.5,w=1.15,h=1.4)  # facade dormers (photo shows at least one clear)
 # Facade porch with trabeated posts, centre three bays (photo)
 s.box(-3.6,3.4,-7.0,-5.1,3.35,3.6,mat='trim')
 for u in (-3.3,-1.2,1.0,3.1): s.column(u,-6.75,0.25,3.35,0.14)
 s.steps(((6.45,-5.1),(-6.9,-5.1)),0.5,w=2.4,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4/ridge 9.2 m, chimneys 9.6 m from 2.5-storey facade photo proportions; Overture height null.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
