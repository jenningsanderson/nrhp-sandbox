#!/usr/bin/env python3
"""Tonto National Monument Visitor Center (10000734), Arizona State Highway 188, Gila.
Evidence: 1962-64 flat-roofed two-story irregular-plan visitor center, stuccoed concrete block on concrete foundation, stepped facade/roof planes set into canyon slope, portico porch on timber/steel columns along administration wing, stone masonry museum wall/parapet, roof terrace with shade pavilion. Photos PDF not digitized (placeholder); text only.
MATCH: Named 'Tonto National Monument Headquarters' 190.1m from NRHP point, area 293.8m2; identity by name convergence only. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 40.4m at 76.6deg, v depth 12.9m, front facade at +v.
Stage-5 fix applied (see README). No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="10000734"; NAME="Tonto National Monument Visitor Center"; GERS="ba50a5b2-7764-4b14-bbda-cb865ff33802"
ANG=76.6; EAVE=6.8; TOTAL=8.55; W=40.4; D=12.9
WALL=[0.8, 0.72, 0.6, 1]; ROOF=[0.55, 0.5, 0.44, 1]; ACCENT=[0.35, 0.28, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-111.11301485,33.64507585)
FOOTPRINTS=[{'gersId':'ba50a5b2-7764-4b14-bbda-cb865ff33802','version':1,'outline':[[-111.1129056, 33.6452834], [-111.1129703, 33.645286], [-111.1130331, 33.645108], [-111.1130975, 33.6451082], [-111.1130889, 33.6450168], [-111.1130819, 33.644943], [-111.113021, 33.6449508], [-111.1130222, 33.6450126], [-111.1130029, 33.6450126], [-111.1129821, 33.6450126], [-111.1129578, 33.6451003], [-111.1129056, 33.6452834]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c00000042e268d839c75bc06ad37da598d24040d6fac7e73ac75bc088484dbb98d2404064f72eef3bc75bc0a93121e692d2404099f04bfd3cc75bc0d3b0cee792d2404099c239d93cc75bc06faf16e98fd240404091ddbb3cc75bc05e64027e8dd24040b8b06ebc3bc75bc0b7c370bf8dd24040352e77c13bc75bc00441dbc58fd240409af683703bc75bc00441dbc58fd24040232246193bc75bc00441dbc58fd2404000355ab33ac75bc0e59189a592d2404042e268d839c75bc06ad37da598d24040",-111.11301485,33.64507585)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix (text-only): stepped wings set into slope, not a rectangular bar
    s.walls(-W2,-7,-4.0,5.0,0,5.4); s.box(-W2,-7,-4.0,5.0,5.3,5.65,mat='roof')   # west wing
    s.walls(-7,8,-6.45,6.45,0,EAVE); s.box(-7,8,-6.45,6.45,EAVE-0.1,EAVE+0.25,mat='roof')  # museum
    s.walls(8,W2,-3.0,4.0,0,4.4); s.box(8,W2,-3.0,4.0,4.3,4.65,mat='roof')        # admin wing
    for u0,u1,v0,v1,h in ((-W2,-7,-4,5,5.4),(-7,8,-6.45,6.45,EAVE),(8,W2,-3,4,4.4)):
        s.band(u0,u1,v0,v1,h-0.45,h-0.05,mat='trim',off=0.08)  # parapets
    # stone masonry museum wall/parapet across central front
    s.box(-7,8,6.35,6.62,0,EAVE+0.55,mat='accent')
    for h in (1.2,2.4,3.6,4.8,6.0):
        s.box(-7,8,6.62,6.68,h,h+0.1,mat='trim')
    s.win(((-7,6.7),(8,6.7)),0.5,1.3,0.12,2.7,'door')
    for t in (0.18,0.82):
        s.win(((-7,6.7),(8,6.7)),t,0.7,3.4,5.9,'rect')  # slit museum windows
    Fw=((-W2,5.0),(-7,5.0))
    for t in (0.2,0.5,0.8):
        s.win(Fw,t,1.5,0.9,3.1,'rect'); s.win(Fw,t,1.5,3.7,5.0,'rect')
    Fa=((8,4.0),(W2,4.0))
    s.win(Fa,0.5,1.2,0.12,2.6,'door')
    for t in (0.18,0.82):
        s.win(Fa,t,1.6,0.9,3.2,'rect')
    # portico only along administration wing
    s.box(8.4,19.8,4.0,6.3,3.35,3.55,mat='roof')
    [s.column(u,6.0,0,3.35,0.11) for u in (8.8,12.0,15.2,18.4)]
    # roof terrace + shade pavilion over central wing only
    s.box(-5,6,-4.5,1.5,EAVE+0.25,EAVE+0.45,mat='trim')
    [s.column(u,-1.5,EAVE+0.45,TOTAL+0.75,0.09) for u in (-4.5,0.5,5.5)]
    s.box(-5.5,6.5,-4.2,1.2,TOTAL+0.75,TOTAL+0.95,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 8.55m after stage-5 fix; nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
