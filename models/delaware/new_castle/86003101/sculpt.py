#!/usr/bin/env python3
"""T. Pierson Farm (Southwood Rd., Newark).
Evidence: c.1810 two-story two-bay rubble fieldstone house, late-19th-c. two-story three-bay whitewashed weatherboard frame wing on east endwall making five-bay facade with center crossgable, stuccoed stone facade, 2/2 sash, paneled/louvered shutters, gable-end bay window on frame wing, full-facade shed porch later glazed (trimmed rafters, chamfered posts), one-story rear lean-to on frame wing (Text Sec.7; Photo 12 dwelling from southwest, Photo 13 barn). Barn/outbuilding not modelled.
MATCH: REASSIGNED: top candidates are farm-complex buildings north/west (213-245m2, irregular/barn-scale; barn Photo 13 with cupola). Chosen candidate 3, score 32.8, 37.2m, clean 19.8x9.9m rectangle (198.4m2) southmost toward Southwood Rd, long axis NE-SW, size fits stone+frame house with glazed porch and rear lean-to. Identity moderate; anchor unverified.
Frame u at 48 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86003101"; NAME="T. Pierson Farm"; GERS="7d5de929-d02c-44aa-af31-72a862039238"
ANG=48; EAVE=6.4; TOTAL=9.6
WALL=[0.72, 0.64, 0.52, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.14, 0.16, 0.18, 1]; TEXTURE="stucco"  # stage-5: stuccoed stone facade (was stone texture)
ANCHOR=(-75.7154136, 39.7900585)
FOOTPRINTS=[
 {'gersId': '7d5de929-d02c-44aa-af31-72a862039238', 'version': 4, 'outline': [[-75.7153792, 39.7901548], [-75.7155344, 39.7900216], [-75.715448, 39.7899622], [-75.7152928, 39.7900954], [-75.7153792, 39.7901548]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000460fd7c5c8ed52c08363e0ca23e543406ecacb50cbed52c01a91836d1fe54340457f68e6c9ed52c0c1093b7b1de543401dc4735bc7ed52c02adc97d821e54340460fd7c5c8ed52c08363e0ca23e54340",-75.7154136,39.7900585)
T,_th=uv_transform(ANG)
def massing(s):
 s.walls(-9.9,-2.2,-3.2,3.9,0,6.4); s.walls(-2.2,8.6,-3.2,3.9,0,6.4,mat='trim')
 s.roof_gable(-9.9,-2.2,-3.2,3.9,6.4,9.6,axis='u',over=0.35); s.roof_gable(-2.2,8.6,-3.2,3.9,6.4,9.3,axis='u',over=0.35,gable='trim')
 s.walls(-1.3,1.9,-3.95,0.6,3.8,6.4,mat='trim'); s.roof_gable(-1.3,1.9,-3.95,0.6,6.4,9.0,axis='v',over=0.25,gable='trim')  # center crossgable, deeper projection (stage-5)
 s.walls(-9.9,9.9,-4.9,-3.2,0,0.45,mat='trim')  # stage-5 glazed porch: white knee wall only, no solid accent wall
 s.box(-9.9,9.9,-5.0,-4.8,2.95,3.18,mat='trim')  # white porch beam over glazing
 s.roof_shed_v(-9.9,9.9,-5.05,-3.1,3.1,3.95)  # glazed full-facade porch roof
 s.box(8.6,9.9,-1.6,1.6,0,5.7,mat='trim'); s.roof_gable(8.6,9.9,-1.6,1.6,5.7,6.7,axis='u',over=0.15,gable='trim')  # gable-end bay
 s.walls(-2.2,8.6,3.9,4.9,0,3.3,mat='trim'); s.roof_shed_v(-2.2,8.6,3.85,5.0,3.9,3.3)

def openings(s):
 for u in (-8.2,-5.2,0.3,3.4,6.6): s.win(((-9.9,-3.2),(8.6,-3.2)),(u+9.9)/18.5,0.95,4.1,5.9)
 for u in (-8.2,-5.2,3.4,6.6): s.win(((-9.9,-3.2),(8.6,-3.2)),(u+9.9)/18.5,0.95,0.9,2.9)
 s.win(((-9.9,-3.2),(8.6,-3.2)),10.2/18.5,1.1,0.15,2.8,'door')
 for u in (-8,-5,-2,1,4,7): s.win(((-9.9,-4.9),(9.9,-4.9)),(u+9.9)/19.8,1.5,0.5,2.9)
 s.win(((-9.9,-4.9),(9.9,-4.9)),0.515,1.1,0.1,2.8,'door')
 s.win(((-9.9,-3.2),(-9.9,-4.9)),0.5,1.2,0.55,2.9); s.win(((9.9,-4.9),(9.9,-3.2)),0.5,1.2,0.55,2.9)  # glazed porch end returns
 s.win(((-1.3,-3.95),(1.9,-3.95)),0.5,0.8,6.9,8.2)  # crossgable window
 s.win(((-9.9,3.9),(-9.9,-3.2)),0.35,0.9,1.0,2.9); s.win(((-9.9,3.9),(-9.9,-3.2)),0.65,0.9,4.1,5.9); s.win(((-9.9,3.9),(-9.9,-3.2)),0.5,0.6,7.0,8.0)
 for v in (-0.9,0.9): s.win(((9.9,-1.6),(9.9,1.6)),(v+1.6)/3.2,0.85,0.9,2.9); s.win(((9.9,-1.6),(9.9,1.6)),(v+1.6)/3.2,0.85,3.8,5.4)
 for u in (-7,-4,0,4,7): s.win(((8.6,3.9),(-9.9,3.9)),(8.6-u)/18.5,0.9,4.1,5.9)

def refine(s):
 s.chimney(-9.3,0.35,8.0,10.3,0.9,mat='wall')
 s.band(-9.9,8.6,-3.2,3.9,6.15,6.4,mat='trim',off=0.07)
 for u in (-9.6,-6.5,-3.4,-0.3,2.8,5.9,9.0): s.column(u,-4.85,0,3.15,0.11)  # white chamfered porch posts
 for u in (-8.2,-5.2,0.3,3.4,6.6):  # dark paneled/louvered shutters, upper facade (Photo 12)
  s.box(u-0.86,u-0.54,-3.32,-3.2,4.1,5.9,mat='accent'); s.box(u+0.54,u+0.86,-3.32,-3.2,4.1,5.9,mat='accent')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4/ridge 9.6m from Photo 12 proportions; Overture height 4.97m is below eave, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
