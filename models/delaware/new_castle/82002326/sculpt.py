#!/usr/bin/env python3
"""Fairview (US 13 (Cox's Neck Rd.), Delaware City).
Evidence: "1822 brick structure is a standard rectangular, two-story, five-bay plan"; Furness "raised the roof ... to add a third story, which is corbeled and shingled in wood", retained 1822 gable line west, eaves below window tops except shed dormers, semi-hipped/hipped junctions, "four chimneys ... massively corbeled", open porch across front (wrought-iron posts removed 1970s, brick porch). Photos 32/33/34 of 37 viewed: brick block, shingled upper story, front porch, bay window on addition, massive chimneys. Outbuildings (shed, garage intrusion) not modelled.
MATCH: Top candidate accepted: exact name, point-in-footprint, score 115. Stepped footprint = 1822 block + 1880 Furness addition/kitchen stem.
Form: 1822 five-bay brick block with corbelled shingled third story and gable roof, stepped 1880 addition with semi-hip roof, bay window, front porch, four massive corbelled chimneys, shed dormers. Uncertainties: Facade orientation read from footprint long face + photo captions (facade facing north); addition internal splits approximated; porch rebuilt brick per text.
Frame u at 114.0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82002326"; NAME='Fairview'; GERS="c6884e59-48f5-4da2-8880-ada4b95164dc"
ANG=114.0; EAVE=8.2; TOTAL=11.4
WALL=[0.55, 0.36, 0.3, 1]; ROOF=[0.42, 0.34, 0.26, 1]  # weathered wood-shingle brown-grey
ACCENT=[0.2, 0.24, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-75.61383036, 39.563571769999996)
FOOTPRINTS=[
 {'gersId': 'c6884e59-48f5-4da2-8880-ada4b95164dc', 'version': 2, 'outline': [[-75.6139397, 39.5635504], [-75.6138683, 39.5634259], [-75.6137119, 39.5634792], [-75.613753, 39.5635508], [-75.6137071, 39.5635665], [-75.6137791, 39.5636921], [-75.613887, 39.5636554], [-75.6138671, 39.5636207], [-75.6139061, 39.5636074], [-75.6138843, 39.5635693], [-75.6139397, 39.5635504]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000d44dbdc94ae752c0e8d2646b22c843404523449e49e752c0141c03571ec84340a0ea460e47e752c0f6fc1f1620c843409ab4a9ba47e752c03cd1bf6e22c84340acf424fa46e752c0834f73f222c84340f95d222848e752c0bc410f1027c84340221cb3ec49e752c05e9b32dc25c84340c8a53b9949e752c0a0ec1cb924c843402794cf3c4ae752c04d648b4924c84340c80160e149e752c0ca43f00923c84340d44dbdc94ae752c0e8d2646b22c84340",-75.61383036,39.563571769999996)
T,_th=uv_transform(ANG)
def bx(s,u0,u1,v0,v1,h0,h1,mat='trim'):
    s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)

def massing(s):
    s.walls(-13.5,1.7,-5.1,9.5,0,6.4)  # 1822 brick block
    s.walls(-13.65,1.85,-5.25,9.65,6.4,8.2,mat='roof')  # corbelled wood-shingled third story
    s.roof_gable(-13.5,1.7,-5.1,9.5,8.2,11.4,axis="v",over=0.45)
    s.walls(-4.8,10.4,-9.4,0.7,0,6.2)  # 1880 Furness addition
    s.roof_hip(-4.8,10.4,-9.4,0.7,6.2,9.6,inset=3.4,over=0.4)
    s.walls(1.6,6.2,0.7,4.3,0,5.4)  # kitchen/servants stem
    s.roof_gable(1.6,6.2,0.7,4.3,5.4,7.6,axis="u",over=0.3)
def openings(s):
    a,b=(-13.5,-5.1),(-13.5,9.5)  # five-bay facade
    s.win((a,b),0.5,1.6,0.15,3.0,"door")
    for t in (0.12,0.31,0.69,0.88):
        s.win((a,b),t,1.15,1.0,3.2); s.win((a,b),t,1.15,3.9,5.9)
    s.win((a,b),0.5,1.15,3.9,5.9)
    for t in (0.128,0.314,0.5,0.686,0.872):  # third-story windows, aligned over the five bays, on corbelled face
        s.win(((-13.65,-5.25),(-13.65,9.65)),t,1.0,6.7,7.9)
    for t in (0.2,0.5,0.8): s.win(((-13.5,9.5),(1.7,9.5)),t,1.1,1.0,3.1)
    for t in (0.206,0.5,0.794): s.win(((-13.65,9.65),(1.85,9.65)),t,1.0,6.7,7.9)
    for t in (0.18,0.42,0.66,0.88):  # addition front
        s.win(((-4.8,-9.4),(10.4,-9.4)),t,1.15,1.0,3.2); s.win(((-4.8,-9.4),(10.4,-9.4)),t,1.15,3.9,5.8)
    s.win(((10.4,-9.4),(10.4,0.7)),0.5,1.2,1.0,3.2); s.win(((6.2,0.7),(6.2,4.3)),0.5,1.0,1.0,2.8)
def refine(s):
    # front porch across 1822 facade (brick porch, ex wrought-iron)
    bx(s,-15.3,-13.5,-4.6,9.0,0,0.45,mat='wall'); s.roof_shed_u(-15.4,-13.4,-4.7,9.1,3.3,3.75)
    for v in (-4.2,0.2,4.6,8.6): s.column(-15.05,v,0.45,3.3,0.12)
    # bay window on addition (photo 33)
    s.prism([(1.8,-9.4),(2.3,-10.7),(4.7,-10.7),(5.2,-9.4)],0,3.4,mat='wall')
    bx(s,1.7,5.3,-10.8,-9.3,3.4,3.65,mat='roof')
    s.win(((2.3,-10.7),(4.7,-10.7)),0.5,1.8,0.9,3.0)
    for u,v in ((-11.5,8.6),(-11.5,-4.2),(2.8,-4.4),(4.0,3.4)):  # four massively corbelled chimneys
        s.chimney(u,v,6.0,11.0,w=1.05); bx(s,u-0.75,u+0.75,v-0.75,v+0.75,10.2,10.65,mat='wall')
    s.dormer(-9.0,-4.8,'S',8.0,w=1.6,h=1.3,depth=1.5); s.dormer(-3.0,-4.8,'S',8.0,w=1.6,h=1.3,depth=1.5)  # shed dormers approx
    s.band(-13.5,1.7,-5.1,9.5,6.15,6.45,mat='trim',off=0.14)  # corbel course

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1822 block raised to three stories: brick to 6.4 m, corbelled shingled third story to eave 8.2 m, ridge 11.4 m; Overture height 5.50 m below eave, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
