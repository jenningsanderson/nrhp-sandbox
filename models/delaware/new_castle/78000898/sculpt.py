#!/usr/bin/env python3
"""Rumsey Farm (W of Middletown on DE4, Middletown).
Evidence: NPS Text Sec.7 + Photos 1-3 viewed (south facade, front porch detail, side/rear inner angle). Built 1854 peach house, L-shaped plan, relatively flat roof, protruding box cornice with enlarged dentil bracket course, frieze/architrave with guttae, same cornice on porches; facade five lights each floor, endwalls windows flanking chimneys, rear wing wall no fenestration, 6/6 sash floors 1-2 and 3/3 third, shutters panelled first/louvered above; small front porch square Doric columns + pilasters, sidelights/transom; side porch over wing area, rear screened porch in inner angle with Doric columns; Doric corner pilasters, clapboard, wood detailing. MATCH: top candidate point-in-footprint score90.0 dist0 area255.9 (ML footprint, no name). Frame u(NE)/v(NW): main u-5.9..9 v-11.2..1.5 (facade SE/south), wing u-0.1..8.8 v1.5..8.9, inner-angle notch NW.
Anchor = footprint ring vertex-mean, never the NRHP point. No procedural
generator; explicit dimensions from evidence above. Frame u at 37 deg
from east, v 90 deg CCW."""
import math, sys
from pathlib import Path
REF="78000898"; NAME="Rumsey Farm"; GERS="14bb142f-d703-4860-b8be-b902b69b82c6"
ANG=37; EAVE=10.2; TOTAL=11.2
WALL=[0.90,0.87,0.80,1]; ROOF=[0.36,0.37,0.38,1]; ACCENT=[0.15,0.18,0.16,1]; TEXTURE="clapboard"
ANCHOR=(-75.74918757142858, 39.44156442857143)
FOOTPRINTS=[
 {'gersId': '14bb142f-d703-4860-b8be-b902b69b82c6', 'version': 4, 'outline': [[-75.749253, 39.441543], [-75.749163, 39.441452], [-75.749026, 39.441533], [-75.749168, 39.441677], [-75.749251, 39.441628], [-75.749199, 39.441575], [-75.749253, 39.441543]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000700000083dbdac2f3ef52c08d63247b84b84340e3175e49f2ef52c07c60c77f81b84340a376bf0af0ef52c0698d412784b843406ccd565ef2ef52c09c3237df88b84340b35f77baf3ef52c0bb7f2c4487b843408acc5ce0f2ef52c098dd938785b8434083dbdac2f3ef52c08d63247b84b84340",-75.74918757142858,39.44156442857143)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-6.2,9.3,-11.5,9.2,0,0.35,mat='trim')
    s.walls(-5.9,9.0,-11.2,1.5,0,10.2)  # main block, facade south (v-)
    s.roof_hip(-5.9,9.0,-11.2,1.5,10.2,11.2,5.5,over=0.5)  # relatively flat roof
    s.walls(-0.1,8.8,1.5,8.9,0,9.0)  # wing extending north at east end (L plan)
    s.roof_hip(-0.1,8.8,1.5,8.9,9.0,10.0,3.2,over=0.45)
def openings(s):
    for u in (-4.0,-1.2,4.3,7.1):  # five-bay facade, door centre
        for h in ((1.0,3.3),(4.15,6.45),(7.35,9.35)):
            s.win(((u-0.55,-11.2),(u+0.55,-11.2)),0.5,1.05,h[0],h[1])
    for h in ((4.15,6.45),(7.35,9.35)):
        s.win(((1.0,-11.2),(2.1,-11.2)),0.5,1.05,h[0],h[1])
    s.win(((0.9,-11.2),(2.2,-11.2)),0.5,1.3,0.3,3.35,"door")
    for v in (-8.6,-1.2):  # west endwall windows flanking chimney
        for h in ((1.0,3.3),(4.15,6.45),(7.35,9.35)):
            s.win(((-5.9,v-0.55),(-5.9,v+0.55)),0.5,1.0,h[0],h[1])
    for v in (-8.6,-1.2,4.2):  # east endwall main+wing
        for h in ((1.0,3.3),(4.15,6.45)):
            s.win(((9.0,v-0.55),(9.0,v+0.55)),0.5,1.0,h[0],h[1])
    for u in (2.0,5.5):  # wing inner/west wall to rear porch (Photo 3); rear wing wall blank per text
        for h in ((1.0,3.3),(4.15,6.45)):
            s.win(((-0.1,u+1.5),(-0.1,u+2.6)),0.5,1.0,h[0],h[1])
    s.win(((-3.6,1.5),(-2.5,1.5)),0.5,1.1,0.3,3.1,"door")  # rear door to inner-angle porch
    for u in (-4.6,-1.6): s.win(((u-0.55,1.5),(u+0.55,1.5)),0.5,1.0,4.15,6.45)
def refine(s):
    s.band(-5.9,9.0,-11.2,1.5,9.72,10.25,mat='trim',off=0.20)  # protruding dentil box cornice
    s.band(-0.1,8.8,1.5,8.9,8.55,9.02,mat='trim',off=0.18)
    s.brackets(((-5.9,-11.2),(9.0,-11.2)),9.72,n=20)
    s.brackets(((9.0,-11.2),(9.0,1.5)),9.72,n=16)
    for u,v in ((-5.9,-11.2),(9.0,-11.2),(-5.9,1.5)):  # Doric corner pilasters
        s.box(u-0.22,u+0.22,v-0.22,v+0.22,0.35,9.72,mat='trim')
    # small front porch, square Doric columns, full entablature (Photo 2)
    s.box(0.15,2.95,-13.15,-11.2,3.55,3.95,mat='trim')
    s.column(0.45,-12.9,0.35,3.55,0.17); s.column(2.65,-12.9,0.35,3.55,0.17)
    s.steps(((0.9,-11.2),(2.2,-11.2)),0.5,w=2.0,top=0.4,n=3)
    # rear porch in inner angle of L (Photo 3)
    s.box(-5.9,-0.1,1.5,5.6,3.45,3.8,mat='trim')
    for u in (-5.4,-3.0,-0.6): s.column(u,5.35,0.35,3.45,0.15)
    s.chimney(-5.9,-4.85,9.6,11.75,1.0); s.chimney(8.9,-4.85,9.6,11.75,1.0)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 10.2 m (three floors, Photo 1), low flat/hip roof to 11.2 m; wing eave 9.0/10.0 m. Overture ML height 3.35 m is plainly wrong for three stories, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
