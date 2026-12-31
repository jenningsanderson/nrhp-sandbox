#!/usr/bin/env python3
"""Williams, Dr. Robert George, House (84000002), AR 8 and 209, Parkdale.
Evidence: 1903, remodelled 1917 Colonial Revival, 2.5-story frame, novelty siding, brick piers, gabled side/rear additions, two-story flat-roof three-sided portico south with seven fluted Doric columns extending to east porte-cochere, second-floor sawn-slat railing, sidelight/transom entry, large 1/1 front windows, triple second-floor window, pair fixed gable windows, west shed porch + stair windows, rear two-story water tower low pyramid roof + sleeping porches. Front photo viewed: white, tall columns, balcony rail, front gable. Photos PDF placeholder; plates in Text viewed.
MATCH: score 27.2, dist 12.8m, area 268.7m2, margin 27.2; nearest <=25m at AR 8/209 corner, 14.9x19.4m fits house+portico; assumptive identity_held=true. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v 90deg CCW. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="84000002"; NAME='Williams, Dr. Robert George, House'; GERS="84ddfb96-5e78-47d8-b4cd-a87377eeb256"
ANG=0; EAVE=7.0; TOTAL=10.6
WALL=[0.9, 0.88, 0.8, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.18, 0.22, 0.24, 1]; TEXTURE="wood"
ANCHOR=(-91.54881396,33.12153374)
FOOTPRINTS=[{'gersId': '84ddfb96-5e78-47d8-b4cd-a87377eeb256', 'version': 4, 'outline': [[-91.548878, 33.1216001], [-91.5488706, 33.1214296], [-91.5487179, 33.1214342], [-91.5487253, 33.1216047], [-91.548878, 33.1216001]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009cdf30d120e356c05d589297908f4040192f27b220e356c0186250018b8f4040b5ceae311ee356c0d7cee6278b8f4040387fb8501ee356c01bc528be908f40409cdf30d120e356c05d589297908f4040",-91.54881396,33.12153374)
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-5.5,5.5,-6,7.5,0,EAVE)
    s.roof_gable(-5.5,5.5,-6,7.5,EAVE,TOTAL,axis='v',over=0.4)
    s.walls(-7.2,-5.5,-4,3,0,5.6); s.roof_gable(-7.2,-5.5,-4,3,5.6,7.4,axis='v',over=0.3)  # west gabled addition
    s.walls(5.5,7.2,-4,3,0,5.6); s.roof_gable(5.5,7.2,-4,3,5.6,7.4,axis='v',over=0.3)  # east gabled addition
    s.box(-6.8,6.8,-9.2,-6,6.55,6.85,mat='roof')  # two-story portico flat roof
    s.box(-6.8,6.8,-9.2,-6,3.25,3.5,mat='trim')  # portico balcony deck
    s.box(6.8,8.6,-9.2,-2,3.25,3.5,mat='roof')  # east porte-cochere
    s.walls(-2,2,7.5,9.6,0,7.6); s.pyramid(0,8.55,2.3,1.35,7.6,9.0)  # rear water tower
def openings(s):
    F=((5.5,-6),(-5.5,-6)); Bk=((-5.5,7.5),(5.5,7.5)); Lf=((-7.2,3),(-7.2,-4)); Rt=((7.2,-4),(7.2,3))
    s.win(F,0.5,1.4,0.3,2.9,'door'); s.win(F,0.28,1.5,0.9,3.0); s.win(F,0.74,1.2,0.9,3.0)
    for t in (0.42,0.5,0.58): s.win(F,t,0.75,4.0,6.1)
    s.win(F,0.22,1.0,4.0,6.1); s.win(F,0.8,1.0,4.0,6.1)
    s.win((( -1.2,-6),(1.2,-6)),0.35,0.7,7.9,9.0); s.win(((-1.2,-6),(1.2,-6)),0.65,0.7,7.9,9.0)
    for seg in (Lf,Rt):
        for t in (0.3,0.7): s.win(seg,t,1.0,1.0,2.9); s.win(seg,t,1.0,3.9,5.3)
    for t in (0.25,0.75): s.win(Bk,t,1.1,3.9,6.1)
    for u in (-6.4,-4.3,-2.1,0,2.1,4.3,6.4): s.column(u,-8.9,0.3,6.55,0.20)  # seven Doric
    for v in (-8.5,-5.5,-2.5): s.column(8.3,v,0.3,3.25,0.16)
def refine(s):
    s.rail(((-6.8,-9.2),(6.8,-9.2)),3.5,4.35,n=16)
    s.steps((( -1.4,-9.2),(1.4,-9.2)),0.5,w=2.4,top=0.35,n=3)
    s.band(-5.5,5.5,-6,7.5,6.65,7.0,mat='trim',off=0.08)
    s.box(-7.4,-5.5,3,5.5,2.9,3.15,mat='roof')  # west shed porch roof
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refine(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.6m from nomination form, story count and photo proportion; Overture height 6.468914985656738 not used as eave.",photo_credit="NRHP nomination Text PDF photo plates")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
