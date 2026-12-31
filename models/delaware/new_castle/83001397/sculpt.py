#!/usr/bin/env python3
"""83001397 Samuel Lindsey House (New London Rd., McClellandville).
Evidence: Text D: 'brick, two-and-a-half story, mansard-roofed Second Empire style dwelling'; 'plan of the main block is nearly square with an original two story, brick flounder extending from the rear elevation'; 'symmetrically arranged five bay facade'; center 'double doors on the first floor, a projecting bay window on the second floor, and a double dormer at the roof level'; 'full length porch supported by five chamfered posts'; 'Segmental dormers pierce the mansard roof; three on the facade and rear, and two on each of the side elevations'; 'massive molded box cornice with a paneled frieze and paired brackets'; slate shingles patterned. Photos: facade from NE, NW side + flounder, rear SW with later fire escape (not modelled).
MATCH: Top candidate chosen: exact name 'Samuel Lindsey House', score 47.9, dist 8.3 m, area 265.2 m2. Footprint ANG39: main u-2.6..13.0 v-6.8..6.8, flounder u-10.4..-2.6 v0..6.7 (NW half). Facade taken as NE end (u=13, toward New London Rd; porch within footprint u11.6..13) — orientation inference flagged.
Frame u at 39 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001397"; NAME="Samuel Lindsey House"; GERS="e17d48c6-1257-49b2-ba3d-f2e5c13bc28f"
ANG=39; EAVE=7.0; TOTAL=10.4
WALL=[0.52, 0.29, 0.23, 1]; ROOF=[0.34, 0.36, 0.4, 1]; ACCENT=[0.15, 0.17, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-75.7766881, 39.707521633333336)
FOOTPRINTS=[
 {'gersId': 'e17d48c6-1257-49b2-ba3d-f2e5c13bc28f', 'version': 3, 'outline': [[-75.7766204, 39.7076427], [-75.7768315, 39.7075094], [-75.7767822, 39.7074631], [-75.7767128, 39.7075069], [-75.7766617, 39.7074591], [-75.77652, 39.7075486], [-75.7766204, 39.7076427]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000700000003da0c26b4f152c067e0360994da43402bc0779bb7f152c0694e03ab8fda43405b47b0ccb6f152c03ad09e268eda43409d989aa9b5f152c0e0980a968fda4340926346d3b4f152c0f9e010058eda4340282cf180b2f152c051aad8f390da434003da0c26b4f152c067e0360994da4340",-75.7766881,39.707521633333336)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-2.8,13.2,-7.0,7.0,0,0.4,mat='trim'); s.box(-10.5,-2.6,-0.1,6.8,0,0.4,mat='trim')
    s.walls(-2.6,11.6,-6.7,6.7,0,7.0)
    s.roof_hip(-2.6,11.6,-6.7,6.7,7.0,10.2,inset=2.5,over=0.45)
    s.box(-0.2,9.2,-4.3,4.3,10.15,10.4,mat='roof')
    s.walls(-10.3,-2.6,0.1,6.6,0,5.4); s.roof_shed_u(-10.3,-2.6,0.1,6.6,5.4,7.0)  # rear flounder
    s.box(11.6,13.05,-6.8,6.8,3.55,3.85,mat='roof')  # full-length facade porch roof
def openings(s):
    for v in (-5.2,-2.6,2.6,5.2):
        s.win(((11.6,v-0.55),(11.6,v+0.55)),0.5,1.0,0.5,3.5); s.win(((11.6,v-0.55),(11.6,v+0.55)),0.5,1.0,4.2,6.5)
    s.win(((11.6,-1.3),(11.6,0)),0.5,1.1,0.15,3.3,"door"); s.win(((11.6,0),(11.6,1.3)),0.5,1.1,0.15,3.3,"door")
    s.box(11.6,12.45,-1.25,1.25,3.85,6.65,mat='wall')  # projecting 2nd-floor center bay
    s.win(((12.45,-0.8),(12.45,0.8)),0.5,1.3,4.3,6.3)
    for v in (-4.0,0,4.0): s.dormer(10.9,v,"E",7.15,w=1.5 if v==0 else 1.05,h=1.5,depth=1.7)
    for u in (1.5,7.5):
        s.dormer(u,6.0,"N",7.15,w=1.05,h=1.5,depth=1.7); s.dormer(u,-6.0,"S",7.15,w=1.05,h=1.5,depth=1.7)
    for u in (0.5,4.5,8.5):
        s.win(((u-0.5,6.7),(u+0.5,6.7)),0.5,0.95,0.7,3.4); s.win(((u-0.5,6.7),(u+0.5,6.7)),0.5,0.95,4.2,6.5)
        s.win(((u-0.5,-6.7),(u+0.5,-6.7)),0.5,0.95,0.7,3.4); s.win(((u-0.5,-6.7),(u+0.5,-6.7)),0.5,0.95,4.2,6.5)
    for u in (-8.8,-6.2,-3.8): s.win(((u-0.45,6.6),(u+0.45,6.6)),0.5,0.85,0.8,3.0); s.win(((u-0.45,6.6),(u+0.45,6.6)),0.5,0.85,3.7,5.9)
    s.win(((-10.3,2.6),(-10.3,4.2)),0.5,1.2,0.8,3.0)
def refine(s):
    s.band(-2.6,11.6,-6.7,6.7,6.55,7.05,mat='trim',off=0.18)
    s.brackets(((11.75,-6.4),(11.75,6.4)),6.55,n=12)
    for v in (-6.3,-3.15,0,3.15,6.3): s.column(12.85,v,0.35,3.55,0.14)
    s.steps(((13.05,-1.4),(13.05,1.4)),0.5,w=2.4,top=0.4,n=2)
    s.chimney(2.0,0,9.6,11.0,w=0.8); s.chimney(7.5,0,9.6,11.0,w=0.8)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave/cornice 7.0/mansard top 10.4 m (2.5-story Second Empire, Photos pp.1-3).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
