#!/usr/bin/env python3
"""Draper House (200 Lakeview Ave., Milford).
Evidence: NPS Text Section 7 + Photos viewed. 2-story 5-bay center-hall frame on raised brick foundation, hip roof box cornice/modillions, dormers each face (front two + massive center), telescoping corner turret cone roof (casements 3rd floor), smaller truncated turret right rear flat/cut-shingle, projecting center bay Palladian 2nd floor + entrance 1st, full three-sided Ionic porch with glass-enclosed right section, 2 chimneys, 2-story rear wing. Photo p.1 viewed (turret left, porch, glass section right).
MATCH: top candidate chosen, point-in-footprint. Frame u=65deg along NW front facade (Lakeview Ave), v NW; footprint L = front porch/turret strip + main + rear wing SE, splits inferred. Anchor unverified.
Frame u at 65 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82002365"; NAME="Draper House"; GERS="91da579b-0b0a-4557-8fc3-4238fb0c73a2"
ANG=65; EAVE=7.4; TOTAL=13.2
WALL=[0.94, 0.92, 0.86, 1]; ROOF=[0.34, 0.34, 0.37, 1]; ACCENT=[0.16, 0.19, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-75.432790875, 38.9101571)
FOOTPRINTS=[
 {'gersId': '91da579b-0b0a-4557-8fc3-4238fb0c73a2', 'version': 4, 'outline': [[-75.4329269, 38.9101125], [-75.4328652, 38.9100901], [-75.4328498, 38.9101158], [-75.4326822, 38.9100551], [-75.4326258, 38.9101495], [-75.4327867, 38.9102078], [-75.432761, 38.9102506], [-75.4328294, 38.9102754], [-75.4329269, 38.9101125]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000c1430713b5db52c02497ff907e744340e5643d10b4db52c0e9f417d57d74434021c5a5cfb3db52c05449aeac7e744340eda3ae10b1db52c06d077eaf7c744340f9991f24b0db52c0427c60c77f74434033a9fcc6b2db52c035c86eb081744340fe7e315bb2db52c00a15771783744340d46f157ab3db52c03aad80e783744340c1430713b5db52c02497ff907e744340",-75.432790875,38.9101571)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-6.1,5.6,-7.1,3.1,0,0.7,mat='roof'); s.box(-4.1,3.1,-13.1,-7.0,0,0.7,mat='roof')  # raised brick foundation (grey-brown)
    s.walls(-6.0,5.5,-7.0,3.0,0.7,7.4)  # 2-story main, front v=3 (NW)
    s.roof_hip(-6.0,5.5,-7.0,3.0,7.4,10.9,inset=3.6,over=0.45)
    s.walls(-4.0,3.0,-13.0,-7.0,0.7,6.6)  # 2-story rear wing
    s.roof_gable(-4.0,3.0,-13.0,-7.0,6.6,9.2,axis="v",over=0.35)
    s.cyl(-6.0,3.0,1.95,0.7,9.7)  # telescoping corner turret (photo left)
    s.cone(-6.0,3.0,2.25,9.7,13.2,seg=10)
    s.cyl(5.5,-6.5,1.65,0.7,7.9)  # smaller truncated turret, right rear
    s.cone(5.5,-6.5,1.8,7.9,8.5,seg=10)
    s.walls(-1.2,1.6,3.0,4.4,0.7,7.4)  # projecting center bay
def openings(s):
    s.win(((-1.2,4.4),(1.6,4.4)),0.5,1.7,4.3,6.7,"arch")  # Palladian, 2nd floor
    s.win(((-1.2,4.4),(1.6,4.4)),0.5,1.5,0.7,3.2,"door")  # entrance, filigree sidelights
    for u in (-4.2,-2.6,3.2,4.7):
        s.win(((-6.0,3.0),(5.5,3.0)),(u+6)/11.5,1.0,1.5,3.4)
        s.win(((-6.0,3.0),(5.5,3.0)),(u+6)/11.5,1.0,4.5,6.7)
    for v in (-4.5,-1.5,1.2):
        s.win(((5.5,-7.0),(5.5,3.0)),(v+7)/10,1.0,4.5,6.7)
        s.win(((-6.0,3.0),(-6.0,-7.0)),(3-v)/10,1.0,4.5,6.7)
    for a in (0.25,0.5,0.75): s.win(((-7.9,4.6),(-4.1,4.6)),a,0.65,8.0,9.3)  # turret casements, 3rd floor (approx on cyl)
    s.win(((-7.9,4.6),(-4.1,4.6)),0.5,0.9,4.5,6.7)
    for u in (-2.5,0.5):
        s.win(((-4.0,-13.0),(3.0,-13.0)),(u+4)/7,0.95,4.3,6.2)
        s.win(((-4.0,-13.0),(3.0,-13.0)),(u+4)/7,0.95,1.5,3.3)
def refine(s):
    # full three-sided porch, Ionic columns; glass-enclosed section right
    s.box(-8.3,6.6,3.0,6.5,0.35,0.7,mat='trim')
    s.roof_shed_v(-8.3,6.6,3.0,6.6,4.85,4.15,over=0.15)
    s.roof_shed_u(-8.3,-6.0,-6.0,3.0,4.15,4.85,over=0.15)
    for u in (-8.0,-5.5,-3.0,-0.5,2.0,4.5,6.3): s.column(u,6.35,0.7,4.2,0.13)
    for v in (-5.5,-3.0,-0.5,2.0): s.column(-8.05,v,0.7,4.2,0.13)
    s.box(3.6,6.4,3.3,6.3,0.7,3.9,mat='accent')  # glass-enclosed porch section
    s.rail(((-8.0,6.35),(3.4,6.35)),0.7,1.6,n=16)
    s.dormer(-3.6,2.3,'N',7.2,w=1.2,h=1.6,depth=1.7)
    s.dormer(0.2,2.3,'N',7.2,w=1.7,h=2.0,depth=1.9)  # massive center dormer, rounded sash
    s.dormer(3.9,2.3,'N',7.2,w=1.2,h=1.6,depth=1.7)
    s.dormer(4.8,-2.0,'E',7.2,w=1.2,h=1.5,depth=1.6); s.dormer(-5.3,-2.0,'W',7.2,w=1.2,h=1.5,depth=1.6)
    s.band(-6.0,5.5,-7.0,3.0,7.05,7.4,mat='trim',off=0.12)  # box cornice with modillions
    s.brackets(((-6.0,3.0),(5.5,3.0)),7.05,n=14)
    s.chimney(-3.5,-5.5,8.0,11.6,w=0.9); s.chimney(6.8,-6.5,6.0,10.2,w=0.85)  # interior left + exterior rear of truncated tower
    s.steps(((-1.2,6.5),(1.6,6.5)),0.5,w=2.4,top=0.7,n=3)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4/hip ridge 10.9, turret cone 13.2 from photo; Overture height 5.91 is below eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
