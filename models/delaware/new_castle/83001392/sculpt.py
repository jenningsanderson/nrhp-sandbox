#!/usr/bin/env python3
"""83001392 John Evans House (W. Main St. and N. College Ave., Newark).
Evidence: Text D: 'two-story, gable-roofed, brick building that measures six bays across its main (south) facade. A two-story wing, slightly lower in level than the main block, extends from eastern side of the rear (north) elevation'; 'two storefront bay windows installed on the south elevation' 1912; 'pedimented door frames on the south and east elevations'; 'Windows are six-over-nine sash with paneled shutters on the first floor and louvered shutters on the second. The gable dormers are lit by round-arched sash windows.' Photos: gambrel-profile roof, 3 south dormers, shutters, east facade + rear wing. Also known as Raub Hall (Univ. of Delaware) — web check confirms identity.
MATCH: Top candidate chosen despite name 'Raub Hall' (the house's University of Delaware name): score 37.9, dist 2.1 m, area 340.5 m2, NW corner Main/College. 'George Evans House' candidate (48.8 m) rejected — different house. Footprint: main u-9..10.6 v-14.2..-1.6, NE rear wing u4.9..8.7 v-1.6..5.1, plus NW block u-10.4..-3 v1.8..5.5 + connector not in 1983 text (merged/later addition, modelled lower, flagged).
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001392"; NAME="John Evans House"; GERS="96198ec9-3080-4a93-aa86-598950f0bf2f"
ANG=0; EAVE=6.2; TOTAL=9.6
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.32, 0.33, 0.36, 1]; ACCENT=[0.13, 0.15, 0.14, 1]; TEXTURE="brick"
ANCHOR=(-75.75430712857143, 39.68321810714286)
FOOTPRINTS=[
 {'gersId': '96198ec9-3080-4a93-aa86-598950f0bf2f', 'version': 2, 'outline': [[-75.7543434, 39.683267], [-75.7544297, 39.6832682], [-75.7544286, 39.6832347], [-75.7544127, 39.6832345], [-75.7544118, 39.6830887], [-75.7541825, 39.6830909], [-75.7541857, 39.6832038], [-75.7542052, 39.6832045], [-75.7542055, 39.6832644], [-75.7542498, 39.6832643], [-75.7542496, 39.683219], [-75.7543269, 39.6832191], [-75.754326, 39.6832473], [-75.7543424, 39.6832471], [-75.7543434, 39.683267]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f000000053d8a2947f052c0d0b7054b75d743406428829348f052c0cab2165575d74340b10ae58e48f052c006ff113c74d74340f98b344c48f052c0dc7f643a74d74340db2d6e4848f052c0326255736fd74340cb2dad8644f052c0fdd8c9856fd743401827199444f052c060c0dc3873d74340481ee3e544f052c072fdbb3e73d74340a73d25e744f052c0b242363575d74340ee00f4a045f052c01d835f3475d7434059411da045f052c0bf805eb873d743408e7f55e446f052c0544035b973d7434071218fe046f052c0474ac4a574d743401d7f582547f052c01ecb16a474d74340053d8a2947f052c0d0b7054b75d74340",-75.75430712857143,39.68321810714286)
T,_th=uv_transform(ANG)

def gambrel(s,u0,u1,v0,v1,eave,ridge,axis="u"):
    s.roof_gable(u0,u1,v0,v1,eave,(eave+ridge)/2+0.4,axis=axis,over=0.4)
    if axis=="u":
        d=(v1-v0)*0.22; s.roof_gable(u0,u1,v0+d,v1-d,(eave+ridge)/2,ridge,axis="u",over=0.15)
    else:
        d=(u1-u0)*0.22; s.roof_gable(u0+d,u1-d,v0,v1,(eave+ridge)/2,ridge,axis="v",over=0.15)
def massing(s):
    s.box(-9.2,10.8,-14.4,-1.4,0,0.3,mat='trim'); s.box(4.7,8.9,-1.6,5.3,0,0.3,mat='trim'); s.box(-10.6,-1.4,0.0,5.7,0,0.3,mat='trim')
    s.walls(-9.0,10.6,-14.2,-1.6,0,6.2); gambrel(s,-9.0,10.6,-14.2,-1.6,6.2,9.6,"u")
    s.walls(4.9,8.7,-1.6,5.1,0,5.6); gambrel(s,4.9,8.7,-1.6,5.1,5.6,8.4,"v")
    # Stage 5: undocumented merged NW block/connector kept only as a low
    # subordinate volume (eave 3.5/shed 4.0, connector 3.0) so the documented
    # six-bay main block (eave 6.2/ridge 9.6) and lower NE rear wing dominate.
    s.walls(-10.4,-3.0,1.8,5.5,0,3.5); s.roof_shed_v(-10.4,-3.0,1.8,5.5,4.0,3.5,over=0.3)
    s.walls(-3.0,-1.6,0.1,3.2,0,3.0); s.box(-3.1,-1.5,0.0,3.3,3.0,3.25,mat='roof')
def openings(s):
    for u in (-7.5,-4.4,-1.3,1.8,4.9,8.0):  # six-bay south facade
        if u not in (-4.4,1.8): s.win(((u-0.5,-14.2),(u+0.5,-14.2)),0.5,0.95,1.0,3.3)
        s.win(((u-0.5,-14.2),(u+0.5,-14.2)),0.5,0.95,4.0,5.9)
    s.win(((8.6,-14.2),(9.9,-14.2)),0.5,1.1,0.15,2.9,"door")
    for v in (-11.5,-8.0,-4.5):
        s.win(((10.6,v-0.5),(10.6,v+0.5)),0.5,0.95,1.0,3.3); s.win(((10.6,v-0.5),(10.6,v+0.5)),0.5,0.95,4.0,5.9)
    s.win(((10.6,-10.3),(10.6,-9.2)),0.5,1.1,0.15,2.9,"door")  # between east bays
    for u in (-5.5,0.8,6.8): s.dormer(u,-13.3,"S",6.35,w=1.05,h=1.45,depth=1.6)
    for v in (0.5,3.2): s.win(((8.7,v-0.45),(8.7,v+0.45)),0.5,0.85,1.1,3.1); s.win(((8.7,v-0.45),(8.7,v+0.45)),0.5,0.85,3.8,5.3)
    for u in (-8.6,-6.4,-4.2): s.win(((u-0.45,5.5),(u+0.45,5.5)),0.5,0.85,1.0,2.9)
def refine(s):
    for u in (-4.4,1.8):  # 1912 storefront bay windows, south ground floor
        s.box(u-1.1,u+1.1,-15.0,-14.15,0.25,3.55,mat='wall'); s.box(u-1.2,u+1.2,-15.1,-14.1,3.55,3.8,mat='roof')
        s.win(((u-0.9,-15.0),(u+0.9,-15.0)),0.5,1.6,0.7,3.2)
    s.box(8.45,10.05,-14.58,-14.18,2.92,3.18,mat='trim'); s.box(10.58,10.98,-10.45,-9.05,2.92,3.18,mat='trim')  # pedimented door frames, simplified lintels
    for u in (-7.5,-4.4,-1.3,1.8,4.9,8.0):
        for h0,h1 in (((4.0,5.9),) if u in (-4.4,1.8) else ((1.0,3.3),(4.0,5.9))):
            s.box(u-0.85,u-0.55,-14.38,-14.22,h0,h1,mat='accent'); s.box(u+0.55,u+0.85,-14.38,-14.22,h0,h1,mat='accent')
    s.band(-9.0,10.6,-14.2,-1.6,5.95,6.22,mat='trim',off=0.09)
    s.chimney(-6.5,-7.9,8.6,10.3,w=0.85); s.chimney(6.8,-7.9,8.6,10.3,w=0.85); s.chimney(6.8,3.8,7.6,9.1,w=0.75)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 6.2/gambrel ridge 9.6 m (2-story + dormers, Photos pp.1-2); rear wing lower.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
