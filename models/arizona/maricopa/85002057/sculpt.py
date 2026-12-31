#!/usr/bin/env python3
"""Gerardo's Building (85002057), 421 S. 3rd St., Phoenix.
Evidence: 2-story brick restaurant/rooms 50x50ft +1-story stucco wing, flat built-up roof stepped parapet, decorative corbelled brick at parapet and 2nd-floor line, wood double-hung, corner-recessed entry, metal signage under parapet, infilled storefront windows. Text+Photos read/viewed.
MATCH: GERS 65ac9497-994d-4af9-932f-cdae1968148c v1 score 90.0 dist 0.0m area 179.9m2. footprint 16.9x10.8 vs form 15.2x15.2; wing merged in footprint, flagged. Anchor=footprint ring vertex-mean, never NRHP point. Frame u=east v=north (Phoenix grid), rects explicit below within footprint bbox.
No procedural generator; explicit dimensions/features from evidence."""
import sys
from pathlib import Path
REF="85002057"; NAME="Gerardo's Building"; GERS="65ac9497-994d-4af9-932f-cdae1968148c"
EAVE=8.2; TOTAL=8.9
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.78, 0.76, 0.7, 1]; ACCENT=[0.14,0.18,0.22,1]; TEXTURE="brick"
ANCHOR=(-112.06969680,33.44333958)
FOOTPRINTS=[{'gersId': '65ac9497-994d-4af9-932f-cdae1968148c', 'version': 1, 'outline': [[-112.0696075, 33.443387], [-112.0697874, 33.4433889], [-112.0697873, 33.4432909], [-112.069605, 33.4432915], [-112.0696075, 33.443387]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009b03047374045cc05c3cbce7c0b84040102b926577045cc06874acf7c0b8404046cb266577045cc0a50e97c1bdb84040d6a8876874045cc0228c9fc6bdb840409b03047374045cc05c3cbce7c0b84040",-112.06969680,33.44333958)
T,_th=uv_transform(0)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    # 2-story brick main block west + 1-story stucco wing east, within footprint bbox
    s.B.c=[-2.7, 0.05]
    for i in range(6): s.seg((-8.2+11.0*i/6,5.3),(-8.2+11.0*(i+1)/6,5.3),0,8.2,mat='wall')
    for i in range(6): s.seg((2.8-11.0*i/6,-5.2),(2.8-11.0*(i+1)/6,-5.2),0,8.2,mat='wall')
    for i in range(6): s.seg((2.8,-5.2+10.5*i/6),(2.8,-5.2+10.5*(i+1)/6),0,8.2,mat='wall')
    for i in range(6): s.seg((-8.2,5.3-10.5*i/6),(-8.2,5.3-10.5*(i+1)/6),0,8.2,mat='wall')
    s.B.c=[5.55, 0.05]
    for i in range(3): s.seg((2.8+5.500000000000001*i/3,5.3),(2.8+5.500000000000001*(i+1)/3,5.3),0,4.2,mat='trim')
    for i in range(3): s.seg((8.3-5.500000000000001*i/3,-5.2),(8.3-5.500000000000001*(i+1)/3,-5.2),0,4.2,mat='trim')
    for i in range(6): s.seg((8.3,-5.2+10.5*i/6),(8.3,-5.2+10.5*(i+1)/6),0,4.2,mat='trim')
    for i in range(6): s.seg((2.8,5.3-10.5*i/6),(2.8,5.3-10.5*(i+1)/6),0,4.2,mat='trim')
    s.box(-7.75,2.35,-4.75,4.85,8.14,8.3,mat='roof')  # flat built-up roof main
    s.box(3.25,7.85,-4.75,4.85,4.14,4.3,mat='roof')  # flat roof stucco wing
    s.band(-8.2,2.8,-5.2,5.3,7.78,8.2,mat='wall',off=0.07)  # main parapet
    s.band(2.8,8.3,-5.2,5.3,3.85,4.2,mat='trim',off=0.07)  # wing parapet
    s.B.c=[-2.7,0.05]
    s.seg((1.3,-5.2),(2.8,-3.7),0,4.2,mat='wall')  # corner-recessed entry wall at main/wing junction
    for t in (0.5,): s.win(((1.3, -5.2), (2.8, -3.7)),t,1.0,0.25,3.3,'door')  # corner-recessed entry
    for t in (0.1768, 0.2632, 0.4568, 0.5432, 0.7368, 0.8232): s.win(((2.8, -5.2), (-8.2, -5.2)),t,0.88,0.7,3.5,'rect',mat='trim')  # infilled storefronts S main (infill panels)
    for t in (0.22, 0.5, 0.78): s.win(((2.8, -5.2), (-8.2, -5.2)),t,0.95,5.0,7.4,'rect')  # upper double-hung S main
    for t in (0.1667, 0.5, 0.8333): s.win(((-8.2, 5.3), (2.8, 5.3)),t,0.95,5.0,7.4,'rect')
    for t in (0.33, 0.67): s.win(((-8.2, 5.3), (-8.2, -5.2)),t,0.95,5.0,7.4,'rect')
    for t in (0.5,): s.win(((-8.2, 5.3), (2.8, 5.3)),t,1.0,0.25,3.2,'door')
    s.B.c=[5.55,0.05]
    for t in (0.3, 0.72): s.win(((8.3, -5.2), (2.8, -5.2)),t,0.95,1.1,3.1,'rect')  # stucco wing windows S
    for t in (0.33, 0.67): s.win(((8.3, -5.2), (8.3, 5.3)),t,0.95,1.1,3.1,'rect')
    for t in (0.5,): s.win(((2.8, 5.3), (8.3, 5.3)),t,0.95,1.1,3.1,'rect')
    s.B.c=[-2.7,0.05]
    s.band(-8.2,2.8,-5.2,5.3,7.55,7.85,mat='trim',off=0.1)  # corbelled brick parapet band main
    s.band(-8.2,2.8,-5.2,5.3,4.3,4.62,mat='trim',off=0.09)  # corbelled 2nd-floor line main
    s.box(-5.0,-0.4,-5.46,-5.3,8.28,8.82,mat='accent')  # metal sign panel on stepped parapet S, clear of windows
    s.box(-5.2,-0.2,-5.38,-5.14,8.2,8.9,mat='wall')  # stepped parapet centre S main
    s.box(-7.6,-5.8,-5.38,-5.14,8.2,8.55,mat='wall'); s.box(0.4,2.2,-5.38,-5.14,8.2,8.55,mat='wall')  # parapet steps
    s.rail(((0.95,-5.55),(3.05,-3.45)),0.25,1.1,n=7)  # entry gate rail at corner recess
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 8.9m from stories/form dimensions + photo proportion; Overture height 8.6 noted not sole source.")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
