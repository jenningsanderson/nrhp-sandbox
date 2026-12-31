#!/usr/bin/env python3
"""House at North Lehmberg Avenue (02000735), 1105 N. Lehmberg Ave., Casa Grande.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-az4-0). Spanish Colonial/Mission Revival stucco house, east-facing, flat parapet roof with raised corners and tile coping, red-tile shed porch on wood post, arched porch/side entries, 3/1 wood casements, plain exterior chimney on north side breaking parapet, carport parapet extension. Photos viewed: stucco facade, tile porch left, arched entry, open carport right.
MATCH: score 38.1, dist 1.9m, area 214m2 vs <2000sqft house plus carport extension; margin 11.0 over 373m2 neighbour. L-polygon decomposed into main south block + NE carport wing, not bbox. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.6deg from footprint longest edge; modelled walls are the
decomposed footprint rectangles/polygon in build(), openings only on those walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000735"; NAME="House at North Lehmberg Avenue"; GERS="909a285a-68de-4654-88f3-b2c9b6ff6c6f"
ANG=0.6; EAVE=3.4; TOTAL=4.6
WALL=[0.9, 0.85, 0.76]; ROOF=[0.62, 0.28, 0.18]; ACCENT=[0.16, 0.18, 0.2]; TEXTURE="stucco"
ANCHOR=(-111.74354617,32.8855203)
FOOTPRINTS=[{'gersId': '909a285a-68de-4654-88f3-b2c9b6ff6c6f', 'version': 2, 'outline': [[-111.7434479, 32.8854484], [-111.7434494, 32.8855805], [-111.7435606, 32.8855796], [-111.7435601, 32.8855335], [-111.74363, 32.8855329], [-111.743629, 32.8854469], [-111.7434479, 32.8854484]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000ea3180a694ef5bc0d425885f56714040c6cecaac94ef5bc0d8bcaab35a71404006e6327f96ef5bc09c001eac5a71404012071a7d96ef5bc09701672959714040c49448a297ef5bc01a845e2459714040dcd6169e97ef5bc01becf25256714040ea3180a694ef5bc0d425885f56714040",-111.74354617,32.8855203)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def _box(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    s.box=_box  # uv-aligned boxes (lib box yaw misaligns on angled frames)
    def rect(u0,u1,v0,v1,h,cap='accent'):
        s.walls(u0,u1,v0,v1,0,h); s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h-0.02,h,mat='wall',cap=cap)

    rect(-7.8,9.1,-8.0,1.5,3.4)
    s.walls(-1.3,9.1,1.5,6.6,0,3.1,sides="NW")  # carport wing, open east
    s.box(-1.3,9.1,1.5,6.6,3.1,3.35,mat='accent')
    for v in (2.2,4.2,6.2): s.column(8.9,v,0,3.1,0.12)
#STAGE2
    E=((9.1,-8.0),(9.1,1.5)); Sf=((9.1,-8.0),(-7.8,-8.0)); Nf=((-7.8,1.5),(-1.3,1.5))
    s.win(E,0.66,1.1,0.2,2.4,'door'); s.win(E,0.20,1.2,1.0,2.5); s.win(E,0.42,1.2,1.0,2.5)
    s.win(E,0.90,1.0,0.2,2.5,'arch')
    for t in (0.25,0.55,0.82): s.win(Sf,t,1.1,1.0,2.5)
    for t in (0.3,0.7): s.win(Nf,t,1.1,1.0,2.5)
#STAGE3
    s.band(-7.8,9.1,-8.0,1.5,3.25,3.55,mat='roof',off=0.08)  # tile coping
    for u,v in ((-7.8,-8.0),(9.1,-8.0),(-7.8,1.5)): s.box(u-0.35,u+0.35,v-0.35,v+0.35,3.4,3.95,mat='wall')
    s.roof_shed_u(9.1,10.7,-4.2,0.6,3.25,2.7,mat='roof')  # attached tile porch, east face
    for v in (-4.0,0.4): s.column(10.5,v,0,2.7,0.11)
    s.chimney(-4.0,1.7,2.6,4.6,0.8,mat='wall')  # documented north chimney
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 4.6m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
