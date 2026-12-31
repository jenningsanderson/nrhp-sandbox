#!/usr/bin/env python3
"""Belmont Hall (302 W. Main St., Newark).
Evidence: Text p.18: 'two-and-one-half-story, gable-roofed brick building with stuccoed walls and neo-Classical detailing'; original 3 northern bays c.1844, 1911 added bay to southern end, 'Doric-columned porch that extends around three sides', segmental dormers, French doors first floor, irregular windows; 6/6 sash, multi-light casements, eyebrow casements upper; 'parapet chimney occupies the north endwall...datestone 1844-1911'; molded box cornice partial returns, dentil. Photos: NW facade with wrap porch, north gable end parapet chimney+eyebrow, east rear 2-story screened porch.
MATCH: Top candidate: exact name 'Belmont Hall', score 36.9, dist 28.1 m, area 360.6 m2. Rotated rectangle (67 deg) = main block + wrap porch + east screened porch + south porch protrusion; NRHP point offset NE, name decisive.
Frame ANG=67 deg: u along footprint long axis/facade, v across; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001386"; NAME='Belmont Hall'; GERS="0550684a-cb20-4dfc-a179-97301c7e6967"
ANG=67; EAVE=7.0; TOTAL=10.0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.3, 0.31, 0.34, 1]; ACCENT=[0.13, 0.15, 0.17, 1]; TEXTURE="stucco"
ANCHOR=(-75.7607980125, 39.6837644)
FOOTPRINTS=[
 {'gersId': '0550684a-cb20-4dfc-a179-97301c7e6967', 'version': 2, 'outline': [[-75.7607123, 39.6837088], [-75.7606263, 39.683866], [-75.7608067, 39.6839245], [-75.7608917, 39.6837691], [-75.7608471, 39.6837546], [-75.7608835, 39.6836883], [-75.7608259, 39.6836697], [-75.7607906, 39.6837342], [-75.7607123, 39.6837088]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000008e8aa482aff052c063fe1bc583d743408fbeee19aef052c0556ccceb88d74340f9c4950eb1f052c0723788d68ad7434010d31973b2f052c0f741f1be85d743406af008b8b1f052c0aabe4e4585d743403a24b550b2f052c03494241983d74340c99c1d5fb1f052c011621d7d82d74340ac860ecbb0f052c010142e9a84d743408e8aa482aff052c063fe1bc583d74340",-75.7607980125,39.6837644)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-2.0,15.4,-5.8,4.4,0,7.0)  # main block, u=NNE long axis, v+=NW facade
    s.roof_gable(-2.0,15.4,-5.8,4.4,7.0,10.0,axis="u",over=0.4)
    s.box(-2.2,15.6,4.4,7.5,0,0.35,mat='trim')  # NW porch deck in footprint
    s.box(-10.4,-2.0,-1.8,3.4,0,0.35,mat='trim')  # south porch/porte protrusion
    s.walls(-1.0,13.0,-9.1,-5.8,0,5.6,sides="EWS")  # east 2-story screened porch volume
    s.box(-1.2,13.2,-9.3,-5.6,5.6,5.9,mat='roof')
def openings(s):
    for t in (0.14,0.36,0.58,0.8):
        s.win(((-2,4.4),(15.4,4.4)),t,1.1,0.5,3.3,"door" if t==0.36 else "rect"); s.win(((-2,4.4),(15.4,4.4)),t,1.05,4.0,6.4)
    for t in (0.2,0.5,0.8): s.win(((15.4,-5.8),(15.4,4.4)),t,1.0,1.0,3.2); s.win(((15.4,-5.8),(15.4,4.4)),t,1.0,4.0,6.4)
    s.win(((15.4,-5.8),(15.4,4.4)),0.5,1.6,7.6,8.5)  # eyebrow casement, north gable
    for t in (0.25,0.55,0.85): s.win(((-1,-9.1),(13,-9.1)),t,1.7,0.7,2.7); s.win(((-1,-9.1),(13,-9.1)),t,1.7,3.3,5.3)
    s.win(((-2,4.4),(-2,-5.8)),0.35,1.05,1.0,3.2); s.win(((-2,4.4),(-2,-5.8)),0.65,1.05,4.0,6.4)
def refine(s):
    for u in (-1.5,2.5,6.5,10.5,14.5): s.column(u,7.1,0.35,3.7,0.17)  # Doric porch columns NW
    s.box(-2.2,15.6,4.4,7.6,3.7,4.05,mat='trim')
    for v in (-1.4,3.0): s.column(-10.0,v,0.35,3.7,0.17)
    s.box(-10.5,-2.0,-1.9,3.5,3.7,4.05,mat='trim')  # south porch roof
    s.rail(((-2,7.4),(15.4,7.4)),0.35,1.15,n=18)
    for u in (2.0,7.0,12.0): s.dormer(u,3.4,"N",7.1,w=1.05,h=1.25,depth=1.5)  # segmental dormers approx, NW slope (v+)
    s.chimney(15.2,-0.7,9.0,11.0,1.15)  # north parapet chimney
    s.chimney(0.0,-0.7,9.4,10.8,0.9)
    s.band(-2,15.4,-5.8,4.4,6.7,7.0,mat='trim',off=0.09)  # box cornice/dentil line
    s.steps(((-2,7.5),(15.4,7.5)),0.36,w=2.2,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two-and-half-story: eave 7.0 m, gable ridge 10.0 m; Overture height 5.05 m below ridge. Address photo caption 203 W. Main, text/index 302.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
