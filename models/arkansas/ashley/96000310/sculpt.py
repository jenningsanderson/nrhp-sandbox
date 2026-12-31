#!/usr/bin/env python3
"""Hawkins, Dr. M. C., House (96000310), 4684 AR 8, Parkdale.
Evidence: 1912 Frank Gibb Prairie two-story brick veneer, T plan large rectangular main block hipped roof enclosed overhanging eaves, rear kitchen gable, composition shingles, brick gabled dormers front/rear three four-pane casements concrete lintel boxed eaves returns, no extant chimneys (historic two not modelled). North central entrance porch two brick columns+pilasters flat roof second deck brick posts stick balustrade, 9-pane door sidelights 10-pane transom, large 8/1 windows concrete lintels first, second identical no lintels abutting frieze, double deck doors. East matching porch/deck, sleeping porch wraps south 3+4 6/6, south kitchen end gable exterior brick chimney, west four 6/1 each story. Section 7 read; photo plates in Text (separate Photos placeholder).
MATCH: score 35.9, dist 4.1m, area 201.2m2, margin 35.9; 17.5x12.0m fits main block+T; identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v 90deg CCW. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="96000310"; NAME='Hawkins, Dr. M. C., House'; GERS="379ed337-89d0-4fb2-bbe2-e21efc36526c"
ANG=0; EAVE=6.8; TOTAL=9.9
WALL=[0.55, 0.32, 0.25, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.2, 0.24, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-91.54830398,33.12079520)
FOOTPRINTS=[{'gersId': '379ed337-89d0-4fb2-bbe2-e21efc36526c', 'version': 4, 'outline': [[-91.5483791, 33.120836], [-91.5483763, 33.1207305], [-91.5481913, 33.120734], [-91.5481941, 33.1208395], [-91.5483791, 33.120836]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d613a7a418e356c0f816d68d778f4040b299e89818e356c09b90d618748f4040e95cf69015e356c0f4c13236748f40400dd7b49c15e356c0524832ab778f4040d613a7a418e356c0f816d68d778f4040",-91.54830398,33.12079520)
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-8.2,8.2,-4.6,5.6,0,EAVE)
    s.roof_hip(-8.2,8.2,-4.6,5.6,EAVE,TOTAL,3.4,over=0.65)
    s.walls(-2.6,2.6,-8.6,-4.6,0,5.6)  # rear kitchen T
    s.roof_gable(-2.6,2.6,-8.6,-4.6,5.6,7.9,axis='v',over=0.45)
    s.box(-2.4,2.4,5.6,7.8,3.35,3.62,mat='roof')  # north porch/deck
    s.box(8.2,10.0,-1.5,3.5,3.35,3.62,mat='roof')  # east porch/deck
    s.walls(5.8,8.2,-4.6,-1.5,3.6,6.6,mat='accent')  # enclosed sleeping porch SE read
def openings(s):
    F=((8.2,5.6),(-8.2,5.6)); Bk=((-8.2,-4.6),(8.2,-4.6)); Lf=((-8.2,5.6),(-8.2,-4.6)); Rt=((8.2,-4.6),(8.2,5.6))
    s.win(F,0.5,1.5,0.3,2.95,'door'); s.win(F,0.5,1.6,3.7,6.35,'door')
    for t in (0.2,0.8): s.win(F,t,1.45,1.0,3.15); s.win(F,t,1.45,4.15,6.55)
    for t in (0.16,0.38,0.62,0.84): s.win(Lf,t,1.0,1.0,3.1); s.win(Lf,t,1.0,4.15,6.55)
    s.win(Rt,0.3,1.05,1.0,3.1); s.win(Rt,0.72,1.05,1.0,3.1); s.win(Rt,0.72,1.05,4.15,6.55)
    for t in (0.18,0.82): s.win(Bk,t,1.05,1.0,3.1); s.win(Bk,t,1.05,4.15,6.55)
    s.win(((2.6,-8.6),(-2.6,-8.6)),0.28,1.0,1.0,3.0); s.win(((2.6,-8.6),(-2.6,-8.6)),0.74,1.05,0.3,2.7,'door')
    for u in (-2.1,2.1): s.box(u-0.3,u+0.3,7.35,7.95,0,3.35,mat='wall')
    for v in (-1.2,3.2): s.box(9.55,10.15,v-0.3,v+0.3,0,3.35,mat='wall')
def refine(s):
    s.dormer(0,4.2,'N',7.55,w=2.2,h=1.45,depth=1.7); s.dormer(0,-3.4,'S',7.55,w=2.2,h=1.45,depth=1.7)
    s.rail(((-2.4,7.8),(2.4,7.8)),3.62,4.45,n=10); s.rail(((10.0,-1.5),(10.0,3.5)),3.62,4.45,n=9)
    s.chimney(0,-8.75,3.5,8.4,0.75)  # kitchen exterior chimney only
    s.band(-8.2,8.2,-4.6,5.6,6.45,6.8,mat='trim',off=0.09)
    s.steps(((-1.3,7.8),(1.3,7.8)),0.5,w=2.2,top=0.35,n=3)
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refine(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.9m from nomination form, story count and photo proportion; Overture height 7.13043737411499 not used as eave.",photo_credit="NRHP nomination Text PDF photo plates")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
