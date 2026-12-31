#!/usr/bin/env python3
"""Nichols Memorial Library (81000076), Main St., Kingston.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). 1898 one-story+basement irregular-stone library facing west, steep red slate hipped roof copper-capped, east ell, porch left of centre with curved roof + granite steps, three-sash bay window left of entrance, round tower right of entrance above eaves with conical roof + four small windows under eaves, three stack-room windows right of tower, stone chimney north side above ridge, dormers east, stained-glass transoms, granite sills. Photo 1 viewed.
MATCH: confident. Chosen fe764739 v4 score37.5 dist2.5m area242.7 - confident; next 38.9m rejected by distance/margin. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -82.5deg from east, v = u+90deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="81000076"; NAME="Nichols Memorial Library"; GERS="fe764739-5a9f-4a3a-a5c9-2d157e695dc2"
ANG=-82.5; EAVE=4.6; TOTAL=8.8
WALL=[0.55, 0.5, 0.45, 1]; ROOF=[0.55, 0.25, 0.2, 1]; ACCENT=[0.35, 0.32, 0.3, 1]; TEXTURE="stone"
ANCHOR=(-71.052952525,42.9367295)
FOOTPRINTS=[
 {'gersId': 'fe764739-5a9f-4a3a-a5c9-2d157e695dc2', 'version': 4, 'outline': [[-71.0529457, 42.9367645], [-71.0529557, 42.9368205], [-71.0530849, 42.9368082], [-71.053055, 42.9366402], [-71.0529033, 42.9366547], [-71.0529091, 42.9366875], [-71.0528762, 42.9366906], [-71.0528903, 42.9367698], [-71.0529457, 42.9367645]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000af7d5c7663c351c0e3c62de6e7774540c1e84da063c351c077dcf0bbe9774540555a35be65c351c0f4cfc254e9774540ea78cc4065c351c0388f79d3e37745406ed685c462c351c085121c4de47745404a8ad9dc62c351c037894160e5774540276fdb5262c351c03dbc427ae5774540a431ff8d62c351c0b370a312e8774540af7d5c7663c351c0e3c62de6e7774540",-71.052952525,42.9367295)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-10.0,8.7,-9.6,1.1,0,4.6)  # main block, west facade -v, north -u
    s.roof_hip(-10.0,8.7,-9.6,1.1,4.6,8.8,5.0,over=0.45)
    s.walls(-3.8,5.1,1.1,5.6,0,4.2)  # east ell
    s.roof_hip(-3.8,5.1,1.1,5.6,4.2,6.6,2.2,over=0.35)
    s.cyl(2.6,-9.3,2.05,0,6.1,mat='wall',seg=16)  # round tower right/south of door
    s.cone(2.6,-9.3,2.45,6.1,8.4,mat='roof',seg=16)
    s.walls(-7.6,-4.4,-10.15,-9.6,0.7,3.9)  # bay window left/north of entrance
    s.roof_hip(-7.6,-4.4,-10.15,-9.6,3.9,4.5,0.7,over=0.15)

    F=((-10.0,-9.6),(8.7,-9.6)); Bk=((5.1,5.6),(-3.8,5.6))
    s.win(F,(-2.0+10.0)/18.7,1.35,0.75,3.55,'door')
    for u in (-6.0,): s.win(((-7.6,-10.15),(-4.4,-10.15)),0.5,2.2,1.15,3.55)
    for u in (5.8,7.3): s.win(F,(u+10.0)/18.7,0.85,1.7,3.5)  # stack-room windows
    for v in (-6.5,-3.0,0.0): s.win(((-10.0,1.1),(-10.0,-9.6)),(1.1-v)/10.7,1.05,1.25,3.6)
    for v in (-6.0,-2.0,0.5): s.win(((8.7,-9.6),(8.7,1.1)),(v+9.6)/10.7,1.05,1.25,3.6)
    for u in (-2.4,0.6,3.6): s.win(Bk,(5.1-u)/8.9,1.05,1.2,3.55)
    for a in (200,245,290,335):
        r=math.radians(a); s.win(((2.6+2.0*math.cos(r)-0.35,-9.3+2.0*math.sin(r)),(2.6+2.0*math.cos(r)+0.35,-9.3+2.0*math.sin(r))),0.5,0.55,4.9,5.75)

    s.box(-3.6,-0.4,-11.15,-9.6,3.75,4.15,mat='roof')  # curved porch roof approx
    for u in (-3.4,-0.6): s.box(u-0.28,u+0.28,-11.05,-10.5,0,3.8,mat='accent')  # porch pillars
    s.steps(F,(-2.0+10.0)/18.7,w=2.4,top=0.75,n=4)  # four granite steps
    s.chimney(-9.2,-4.2,4.6,9.6,w=1.5,mat='wall')  # north stone chimney above ridge
    s.dormer(-1.5,3.4,'E',4.7,w=1.1,h=1.3,depth=1.4); s.dormer(2.8,3.4,'E',4.7,w=1.1,h=1.3,depth=1.4)
    s.band(-10.0,8.7,-9.6,1.1,0,0.75,mat='accent',off=0.07)  # raised basement
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 8.8m steep hip from photo (tower roof slightly below main ridge); Overture height 4.59m matches eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
