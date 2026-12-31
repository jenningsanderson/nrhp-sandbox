#!/usr/bin/env python3
"""Savin--Wilson House (Co. Rd. 326, between DE 12 and Co. Rd. 83, Duck Creek Hundred).
Evidence: Built about 1820, 'main block ... two-story, five-bay, gable-roofed brick building with an interior brick chimney pile at either gable end. A one-story, gable-roofed frame kitchen wing abuts the south wall. The house faces roughly west'; 42' x 20', Flemish-bond front, three-course belt course and brick cornice, cement porch at entry, five-light transom; kitchen wing late-19th-c. frame (Sec.7 + cont. p.2; text also says 'front (north)', a template inconsistency - west used, per road/photo). Photo p.1: whitewashed 5-bay front with shutters, south gable with two attic windows, white frame wing to south with end chimney and small rear shed.
MATCH: Top candidate exact name 'Savin-Wilson House', score 45.3, dist 19.7 m, 212.0 m2. Frame u=113.2deg (NNW): main u-4.73..7.74 x v-4.06..3.93 (12.5x8.0 m vs text 12.8x6.1 m - footprint deeper), south wing u-10.56..-4.73. Footprint also has a front (west) protrusion u-1.94..5.86 x v3.93..7.26 and a rear block behind the wing, neither in the 1989 photo; modelled as open porch and low rear shed respectively, flagged. Identity confident.
Frame u at 113.2 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92001135"; NAME="Savin--Wilson House"; GERS="762f998e-9ed0-43bf-a8ba-948f0c53aee9"
ANG=113.2; EAVE=6.2; TOTAL=9.7
WALL=[0.86, 0.82, 0.74, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.15, 0.17, 0.19, 1]; TEXTURE="brick"
ANCHOR=(-75.5353173909091, 39.28645825454545)
FOOTPRINTS=[
 {'gersId': '762f998e-9ed0-43bf-a8ba-948f0c53aee9', 'version': 1, 'outline': [[-75.5353109, 39.2865366], [-75.5353941, 39.2865075], [-75.5353865, 39.2864916], [-75.5354214, 39.2864812], [-75.535386, 39.2864162], [-75.5353538, 39.2864224], [-75.535319, 39.2863539], [-75.5351634, 39.2864058], [-75.5351929, 39.2864556], [-75.5352524, 39.2864334], [-75.5353109, 39.2865366]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b0000004f2ca68842e252c0b30d373bada443402b7e9de543e252c084471b47aca44340130ebdc543e252c0134abac1aba4434007a51e5844e252c09c757c6aaba443401f2fa4c343e252c0b5053a49a9a4434084b2953c43e252c0c16b3c7da9a443405b7b9faa42e252c081ca9d3ea7a443400941fd1d40e252c03e31fcf1a8a443404aa3b89940e252c0c6e0bc93aaa44340c146489341e252c0b5bd82d9a9a443404f2ca68842e252c0b30d373bada44340",-75.5353173909091,39.28645825454545)
T,_th=uv_transform(ANG)

def massing(s):
    # Stage 5 (judge NJ31): documented 42x20 ft main block (12.5x6.1 m),
    # front facade plane kept; footprint-only porch/rear-shed volumes removed.
    s.walls(-4.73,7.74,-2.17,3.93,0,6.2)  # main block, 20 ft deep
    s.roof_gable(-4.73,7.74,-2.17,3.93,6.2,8.8,axis="u",over=0.35)
    s.walls(-10.56,-4.73,-2.17,4.67,0,3.6,mat='trim')  # white frame kitchen wing, south
    s.roof_gable(-10.56,-4.73,-2.17,4.67,3.6,5.9,axis="u",over=0.3,gable='trim')
    s.chimney(7.2,0.88,6.2,9.7,w=0.95); s.chimney(-4.2,0.88,6.2,9.7,w=0.95)
    s.chimney(-9.9,1.25,3.6,6.8,w=0.8)  # wing end chimney, Photo p.1

def openings(s):
    F=((-4.73,3.93),(7.74,3.93)); R=((7.74,-2.17),(-4.73,-2.17))
    for t in (0.1,0.3,0.7,0.9): s.win(F,t,0.9,1.0,2.9); s.win(R,t,0.9,1.0,2.9)
    for t in (0.1,0.3,0.5,0.7,0.9): s.win(F,t,0.9,3.95,5.7); s.win(R,t,0.9,3.95,5.7)
    s.win(F,0.5,1.1,0.15,2.85,"door"); s.win(R,0.5,1.05,0.15,2.7,"door")
    s.win(F,0.5,1.1,2.92,3.28)  # documented five-light transom over front door
    Ng=((7.74,3.93),(7.74,-2.17)); Sg=((-4.73,-2.17),(-4.73,3.93))
    for t in (0.32,0.68): s.win(Ng,t,0.7,6.7,7.7); s.win(Sg,t,0.7,6.7,7.7)  # gable attic windows
    s.win(Ng,0.5,0.9,1.0,2.8); s.win(Ng,0.5,0.9,3.95,5.65)
    for t in (0.3,0.72): s.win(((-10.56,4.67),(-4.73,4.67)),t,1.15,1.05,2.6)  # wing front
    s.win(((-10.56,4.67),(-10.56,-2.17)),0.5,0.9,1.0,2.55)
    s.win(((-4.73,-2.17),(-10.56,-2.17)),0.5,0.9,1.0,2.55)  # wing rear window

def refine(s):
    s.band(-4.73,7.74,-2.17,3.93,3.38,3.6,mat='trim',off=0.09)  # three-course belt course
    s.band(-4.73,7.74,-2.17,3.93,5.9,6.2,mat='trim',off=0.11)  # brick cornice
    # Documented modern cement porch is only a small stoop at the entry
    # (Photo p.1) -- no roof, columns or full-width platform.
    s.box(0.51,2.51,3.93,4.73,0,0.35,mat='trim')
    s.steps(((-4.73,3.93),(7.74,3.93)),0.5,w=1.8,top=0.35,n=2)  # cement entry steps
    for u in (-3.48,-0.99,4.0,6.49):  # dark ground-floor front shutters, Photo p.1
        s.box(u-0.84,u-0.52,3.93,4.02,1.0,2.9,mat='accent')
        s.box(u+0.52,u+0.84,3.93,4.02,1.0,2.9,mat='accent')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 6.2 m, ridge 8.8 m, chimney tops 9.7 m from Photo p.1 proportions; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
