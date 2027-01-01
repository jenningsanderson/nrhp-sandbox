#!/usr/bin/env python3
"""Great Northern Depot (88000673), Minnesota Ave., Bemidji.
Evidence: One-story cruciform depot: hip-roofed rectangular block 33x217 ft intersected near west end by cross-gabled pavilion 20x48 ft; red-brown brick, buff sandstone trim/water table/stringcourse, green composition shingles, green-and-white doors, green sash, wide overhanging eaves on exposed rafters, oversized freight doors with Roman-arched fanlights and stone keystones both facades, pavilion semicircular fanlight over projecting bay window, personnel doors with transoms.
MATCH: GERS f12c2773-5f88-46d2-be99-6f7a634dbf00 v2 score 34.3 dist 5.7m area 942.7m2 margin 34.0; anchor=footprint ring vertex-mean, never NRHP point. Held: awaiting judge; footprint wider than 33ft block (platform merged), modelled narrower.
Frame: u at -25deg from east. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="88000673"; NAME="Great Northern Depot"; GERS="f12c2773-5f88-46d2-be99-6f7a634dbf00"
ANG=-25; EAVE=4.4; TOTAL=6.9
WALL=[0.48, 0.26, 0.2, 1]; ROOF=[0.22, 0.38, 0.3, 1]; ACCENT=[0.82, 0.74, 0.58, 1]; TEXTURE="brick"
ANCHOR=(-94.88247010,47.46755723)
FOOTPRINTS=[{'gersId': 'f12c2773-5f88-46d2-be99-6f7a634dbf00', 'version': 2, 'outline': [[-94.8828462, 47.4677509], [-94.8829213, 47.4676349], [-94.8820928, 47.4673678], [-94.8820201, 47.4674753], [-94.8828462, 47.4677509]]}]
PTS_UV=[(-34.7, 7.44), (-34.4, -6.56), (34.58, -6.98), (34.52, 6.1)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007719598d80b857c05816f142dfbb4740471c57c881b857c0effbdc75dbbb47405f025c3574b857c00b1a44b5d2bb47408afa6e0473b857c009980a3bd6bb47407719598d80b857c05816f142dfbb4740",-94.88247010,47.46755723)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-33,33,-5,5,0,EAVE); s.roof_hip(-33,33,-5,5,EAVE,TOTAL,7,over=.75)
    s.walls(-29,-22.5,-7.3,7.3,0,4.9); s.roof_gable(-29,-22.5,-7.3,7.3,4.9,7.7,axis='v',over=.65)
    # Stage 2: openings/features
    F=((-33,-5),(33,-5)); B=((33,5),(-33,5))
    for u in (-16,-4,8,20,29):
        t=(u+33)/66; s.win(F,t,2.5,.25,3.9,'arch'); s.win(B,t,2.5,.25,3.9,'arch')
    for u in (-10,2,14,25):
        t=(u+33)/66; s.win(F,t,1.15,.25,3.0,'door'); s.win(B,t,1.5,1.2,3.6,'arch')
    PF=((-29,-7.3),(-22.5,-7.3)); PB=((-22.5,7.3),(-29,7.3))
    s.win(PF,.5,2.2,1.0,3.7,'arch'); s.win(PF,.5,1.5,5.5,6.9,'disc')
    s.win(PB,.5,.9,5.4,6.5); s.win(PB,.28,1.1,1.2,3.6); s.win(PB,.72,1.1,1.2,3.6)
    # Stage 3: materials/refinement
    s.band(-33,33,-5,5,.55,.85,mat='trim',off=.09); s.band(-33,33,-5,5,3.95,4.25,mat='trim',off=.09)
    s.box(-27.4,-24.1,-8.15,-7.3,.8,3.9,mat='wall'); s.box(-27.6,-23.9,-8.3,-7.2,3.9,4.18,mat='trim')
    s.win(((-27.4,-8.15),(-24.1,-8.15)),.5,2.4,1.15,3.65,'arch')
    s.brackets(F,4.35,n=24); s.brackets(B,4.35,n=24)
    s.chimney(18,0,6.0,7.7,.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 6.9m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF / substitute evidence noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
