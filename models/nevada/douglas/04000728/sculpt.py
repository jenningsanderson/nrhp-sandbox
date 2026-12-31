#!/usr/bin/env python3
"""Reese--Johnson--Virgin House (193 Genoa Ln., Genoa).
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache tranche2-1).
1855 Carpenter Gothic 2-story clapboard house (Pink House), high cross-gabled wood-shake roof, jig-cut bargeboards/pendants/finials, brick chimney with Gothic insets, wrap-around porch c.1904 turned balusters/Doric columns, Gothic-arched floor-to-ceiling upstairs windows, additions E/S (Photo 1).
MATCH: score 37.9 at 2.1m, margin 7.6; OSM name The Pink House. Chosen GERS 5e97614e-229a-4785-b0dd-0485691643f6 v3, 216.7 m2,
dist 2.1 m, score 37.9, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 2.1m'].
Anchor = footprint ring vertex-mean (-119.84532555, 39.003261775), never NRHP point.
Frame u at 72 deg (footprint long axis), front -v. Heights eave 6.2 /
total 9.0 m from text/photos/Overture height 5.031696319580078.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; sign lettering not modelled."""
import math, sys
from pathlib import Path
REF="04000728"; NAME="Reese--Johnson--Virgin House"; GERS="5e97614e-229a-4785-b0dd-0485691643f6"
ANG=72; EAVE=6.2; TOTAL=9.0
WALL=[0.94,0.60,0.64,1]; ROOF=[0.4, 0.34, 0.3, 1]; ACCENT=[0.95, 0.93, 0.88, 1]; TEXTURE="clapboard"
ANCHOR=(-119.84532555, 39.003261775)
FOOTPRINTS=[
 {'gersId': '5e97614e-229a-4785-b0dd-0485691643f6', 'version': 3, 'outline': [[-119.8452197, 39.0033066], [-119.8453757, 39.0033465], [-119.8454318, 39.0032176], [-119.845275, 39.0031764], [-119.8452197, 39.0033066]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d65b5e1418f65dc0346ec5596c8043405215aea21af65dc02d077aa86d804340e6fffa8d1bf65dc0c4622f6f69804340174850fc18f65dc03c0f931568804340d65b5e1418f65dc0346ec5596c804340",-119.84532555,39.003261775)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage5: Gothic identity at readable scale; wrap porch; stronger pink.
    s.box(-7.27,7.21,-6.85,6.91,0,0.35,mat='trim')
    s.walls(-7.02,6.96,-6.60,6.66,0.35,6.20)
    s.roof_gable(-7.02,6.96,-6.60,6.66,6.20,9.00,axis='u',over=0.45)
    s.roof_gable(-2.63,2.57,-6.60,6.66,6.50,9.40,axis='v',over=0.4)  # cross gable
    s.walls(0.67,6.96,-10.31,-6.60,0.35,3.00)  # subordinate addition
    s.roof_gable(0.67,6.96,-10.31,-6.60,3.00,4.00,axis='u',over=0.4)
    for t in [0.2,0.5,0.8]: s.win(((6.96,-6.60),(-7.02,-6.60)),t,1.1,0.90,2.90,'gothic')
    for t in [0.2,0.8]: s.win(((6.96,-6.60),(-7.02,-6.60)),t,1.05,3.35,6.00,'gothic')  # floor-to-ceiling upper
    s.win(((6.96,-6.60),(-7.02,-6.60)),0.5,1.15,3.35,6.10,'gothic')  # cross-gable tall window
    for u in [-7.02,6.96]:
        seg=((u,-6.60),(u,6.66)) if u<0 else ((u,6.66),(u,-6.60))
        s.win(seg,0.5,1.05,3.35,6.00,'gothic')  # gable-end tall window
        s.win(seg,0.5,1.1,0.90,2.90,'gothic')
    for t in [0.3,0.7]: s.win(((-7.02,6.66),(6.96,6.66)),t,1.0,1.0,2.8,'gothic')  # rear reduced
    s.win(((6.96,-6.60),(-7.02,-6.60)),0.5,1.4,0.35,2.90,'door')
    # jig-cut bargeboards: stepped trim up cross-gable front slopes + pendant/finials
    for i in range(6):
        f=i/6; s.box(-2.63+2.60*f-0.14,-2.63+2.60*f+0.14,-7.05,-6.82,6.55+2.75*f,6.85+2.75*f,mat='trim')
        s.box(2.57-2.60*f-0.14,2.57-2.60*f+0.14,-7.05,-6.82,6.55+2.75*f,6.85+2.75*f,mat='trim')
    s.cone(-0.03,-6.95,0.16,8.55,9.45,mat='trim',seg=8)  # pendant/finial at cross-gable apex
    s.cone(-7.02,0.03,0.15,8.85,9.65,mat='trim',seg=8); s.cone(6.96,0.03,0.15,8.85,9.65,mat='trim',seg=8)
    # wrap-around porch: front run + west return, Doric columns, balusters
    s.box(-7.02,6.96,-9.00,-6.60,0.30,0.55,mat='trim'); s.box(-9.42,-7.02,-9.00,1.50,0.30,0.55,mat='trim')
    s.roof_shed_v(-7.02,6.96,-9.00,-6.60,3.45,4.05,over=0.3)
    s.roof_shed_u(-9.42,-7.02,-9.00,1.50,3.45,4.05,over=0.3)
    for u in [-6.6,-3.3,0.0,3.3,6.6]: s.column(u,-8.75,0.55,3.45,0.17)
    for v in [-6.0,-2.5,1.0]: s.column(-9.17,v,0.55,3.45,0.17)
    s.rail(((-7.02,-8.85),(6.96,-8.85)),0.55,1.35,n=22)  # turned balusters (rail)
    s.rail(((-9.27,-9.00),(-9.27,1.50)),0.55,1.35,n=16)
    s.chimney(5.36,0.03,6.20,10.10,0.85,mat='accent')
    s.win(((4.93,0.03),(5.79,0.03)),0.5,0.4,8.6,9.5,'gothic')  # Gothic inset cue on chimney
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2/total 9.0 m from Section 7/photos; Overture height 5.031696319580078. Match: score 37.9 at 2.1m, margin 7.6; OSM name The Pink House",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
