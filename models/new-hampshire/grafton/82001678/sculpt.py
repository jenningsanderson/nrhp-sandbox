#!/usr/bin/env python3
"""Thayer's Hotel (82001678), 136 Main St., Littleton.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
3.5-story temple-form Greek Revival hotel, monumental Greek Doric portico, corner pilasters, steep roof seven gabled dormers per slope, large octagonal cupola paired round-arch sash tent roof, 5x3 bay fenestration, balconies with scroll consoles center front, oriel windows sides, 1907 one-story dining wing front and three-story rear bedroom wing. Photo 1 viewed.
MATCH: REJECTED top 27ceee87/903688b4/44a8cb3d small commercial footprints 291-375m2 at point. Reassigned fc11ad6a v1 score30.1 dist27.2m area858.6 name Thayer's Inn class hotel floors3 - name/size/identity convergence. Identity: confident by name/class: Thayer's Inn hotel 858m2; nearer small commercial blocks rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg from east, explicit dimensions below. No procedural generator."""
import math, sys
from pathlib import Path
REF="82001678"; NAME="Thayer's Hotel"; GERS="fc11ad6a-413a-4d03-823a-8ea6b069d7e3"
ANG=0.0; EAVE=11.0; TOTAL=19.2
WALL=[0.93, 0.9, 0.84, 1]; ROOF=[0.3, 0.29, 0.3, 1]; ACCENT=[0.22, 0.25, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-71.77444081, 44.30670939)
FOOTPRINTS=[
 {'gersId': 'fc11ad6a-413a-4d03-823a-8ea6b069d7e3', 'version': 1, 'outline': [[-71.7743233, 44.3066755], [-71.7742584, 44.3068223], [-71.7743931, 44.3068541], [-71.7743799, 44.3068858], [-71.7745583, 44.3069239], [-71.7746776, 44.3066375], [-71.7745185, 44.3066036], [-71.7745309, 44.3065739], [-71.774393, 44.3065444], [-71.7743751, 44.3065729], [-71.7743233, 44.3066755]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000f98150838ef151c0027e8d2441274640cfa91a738df151c07d1700f445274640e0af13a88ff151c05f12c2fe46274640814bb6708ff151c0ac4dad08482746401ad6f95c92f151c02e6e484849274640673c5b5194f151c0151dc9e53f27464068e90ab691f151c0fe6a69c93e274640744f0dea91f151c0512745d03d2746401650a8a78ff151c0cf62ced83c2746408d55945c8ff151c081abe1c73d274640f98150838ef151c0027e8d2441274640",-71.77444081,44.30670939)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-4,10,-9,9,0,11); s.roof_gable(-4,10,-9,9,11,16.2,axis='u',over=.45)
    s.walls(10,12.6,-8.2,8.2,0,10.6); s.roof_gable(10,12.6,-8.2,8.2,10.6,15.4,axis='u',over=.35)
    s.walls(-16,-4,-6,8,0,9.5); s.roof_gable(-16,-4,-6,8,9.5,12.8,axis='u',over=.35)
    s.walls(1,10,-15.5,-9,0,4.0); s.roof_hip(1,10,-15.5,-9,4.0,5.0,2.2,over=.3)
    s.cyl(3,0,2.3,14.6,17.4,mat='wall',seg=8); s.cone(3,0,2.8,17.4,19.6,seg=8)

    F=((12.6,-8.2),(12.6,8.2))
    for v in (-6.4,-3.2,3.2,6.4):
     for h in (1.0,4.6,8.0): s.win(F,(v+8.2)/16.4,1.15,h,h+2.3)
    s.win(F,.5,1.9,.25,3.6,'door'); s.win(F,.5,1.7,4.4,7.2,'door'); s.win(F,.5,1.7,7.8,10.4,'door')
    s.win(((12.6,-3),(12.6,3)),.5,1.5,11.6,14.2,'arch')
    for sd in (-9,9):
     seg=((-4,sd),(10,sd))
     for t in (.2,.45,.7,.9):
      for h in (1.1,4.7,8.1): s.win(seg,t,1.05,h,h+2.2)
    for u in (-2.5,-0.67,1.17,3.0,4.83,6.67,8.5): s.dormer(u,-7.6,'S',11.5,w=1.0,h=1.6,depth=1.8); s.dormer(u,7.6,'N',11.5,w=1.0,h=1.6,depth=1.8)  # seven documented dormers per slope, even rhythm
    for v in (-13.5,-11): s.win(((10,-15.5),(10,-9)),(v+15.5)/6.5,1.6,.8,3.2)

    for v in (-7.6,-2.6,2.6,7.6): s.column(13.35,v,.25,10.6,.42)  # Doric portico clear of front wall (was embedded at 12.35)
    s.box(12.55,13.8,-8.65,8.65,10.6,11.15,mat='trim')  # portico entablature over columns
    s.roof_gable(12.5,13.8,-8.65,8.65,11.15,15.35,axis='u',over=.18)  # pedimented portico roof continuing main pitch
    for v in (-7.6,-2.6,2.6,7.6): s.box(13.0,13.7,v-.5,v+.5,.1,.55,mat='trim')  # column bases
    s.band(-4,10,-9,9,10.45,11.0,mat='trim',off=.14)
    for h in (4.25,7.65):
     s.box(10.2,12.75,-1.7,1.7,h,h+.22,mat='trim'); s.rail(((12.7,-1.7),(12.7,1.7)),h+.22,h+1.0,n=9)
     for v in (-1.35,-.45,.45,1.35): s.box(12.35,12.72,v-.14,v+.14,h-.55,h,mat='trim')  # scroll consoles under centre balconies
    for sd in (-9.35,9.35): s.box(1.8,4.6,sd-.35,sd+.35,3.8,10.2,mat='trim')
    s.steps(F,.5,w=3.2,top=.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 19.2m from nomination form + photo proportion; Overture height not used as identity.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
