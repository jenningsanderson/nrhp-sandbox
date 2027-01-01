#!/usr/bin/env python3
"""South Georgia College Administration Building (80001243), College St., McRae.
Evidence: 1892 two-story rectangular brick South Georgia College Administration Building, attached perpendicular auditorium wing, third-level attic/tower with steep pyramidal cupola, central recessed two-story entrance with double doors, balcony, two columns and three arches, tin roof, broken-off chimneys, regular tall classroom windows (photo 1 viewed: 3-window groups flanking centre each floor, side windows). Boiler room/walkway not modelled.
MATCH: score90 point-in-footprint, margin53.6 over 23.6m2 neighbour, area825.1m2; footprint T/L plan matches main block + perpendicular auditorium. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -8deg, footprint u -15.4..19.3m v -20.1..17.2m.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80001243"; NAME='South Georgia College Administration Building'; GERS="bc94b934-44d8-4e64-a9f7-fa51cf0d4277"
ANG=-8; EAVE=8.0; TOTAL=17.4; W=34.7; D=37.3
U0=-15.41; U1=19.32; V0=-20.13; V1=17.21
WALL=[0.48, 0.27, 0.2, 1]; ROOF=[0.45, 0.46, 0.48, 1]; ACCENT=[0.85, 0.82, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-82.91019606,32.06815214)
FOOTPRINTS=[
 {'gersId': 'bc94b934-44d8-4e64-a9f7-fa51cf0d4277', 'version': 4, 'outline': [[-82.9103529, 32.0682016], [-82.9102886, 32.0681925], [-82.9103369, 32.067997], [-82.9101706, 32.0679652], [-82.9101223, 32.0681516], [-82.9100043, 32.0681288], [-82.9099721, 32.0682561], [-82.9103208, 32.0683243], [-82.9103529, 32.0682016]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000006754cf3843ba54c077c47cd4ba084040fcba1d2b42ba54c08faa2688ba084040e475b3f542ba54c0f19c2d20b4084040f731303c40ba54c010a26b15b30840400f779a713fba54c0c5950e31b90840400aeeac823dba54c036f5cb71b808404070719efb3cba54c052a0aa9dbc08404096372cb242ba54c0d402c5d9be0840406754cf3843ba54c077c47cd4ba084040",-82.91019606,32.06815214)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: main block, auditorium wing, central tower
    s.walls(-14,18,2,16,0,8.0); s.roof_hip(-14,18,2,16,8.0,11.2,6.0,over=0.5)
    s.walls(-10,6,-19,2,0,6.5); s.roof_gable(-10,6,-19,2,6.5,9.6,axis='v',over=0.45)
    s.walls(-2.7,3.7,8.2,16,8.0,12.9); s.pyramid(0.5,12.1,3.5,4.2,12.9,17.4)
    s.box(-3.2,4.2,15.6,17.0,7.6,8.15,mat='trim')
    for u in (-1.8,2.8): s.column(u,16.6,0.5,7.6,0.44)
    # Stage 2: openings
    F=((-14,16),(18,16)); E=((18,16),(18,2)); W=((-14,2),(-14,16))
    s.win(F,0.5,1.8,0.4,3.4,'door')
    for t in (0.08,0.15,0.22,0.68,0.76,0.84,0.92):
        s.win(F,t,1.05,1.2,3.9); s.win(F,t,1.05,4.8,7.4)
    for t in (0.25,0.55,0.85):
        s.win(E,t,1.05,1.2,3.9); s.win(E,t,1.05,4.8,7.4)
        s.win(W,t,1.05,1.2,3.9); s.win(W,t,1.05,4.8,7.4)
    Au=((-10,-19),(-10,2)); Ae=((6,2),(6,-19))
    for t in (0.25,0.5,0.75): s.win(Au,t,1.1,1.6,4.6,'arch'); s.win(Ae,t,1.1,1.6,4.6,'arch')
    for t in (0.38,0.5,0.62): s.win(F,t,1.5,4.6,7.5,'arch')
    # Stage 3: refinement
    s.band(-14,18,2,16,7.55,8.0,mat='trim',off=0.1); s.band(-10,6,-19,2,6.1,6.5,mat='trim',off=0.08)
    s.box(-3.0,4.0,15.8,17.0,4.15,4.45,mat='trim'); s.rail(((-3.0,16.9),(4.0,16.9)),4.45,5.3,n=11)
    Tf=((-2,16),(3,16))
    for t in (0.25,0.5,0.75): s.win(Tf,t,0.55,9.0,11.4,'arch')
    s.chimney(-10,8,9.2,10.4,0.8); s.chimney(12,8,9.2,10.4,0.8)
    s.steps(F,0.5,w=3.4,top=0.5,n=2)
    # Stage 5 fix: tall tower stage + steep pyramidal cupola, recessed arched entrance, denser tall windows
    s.band(-2.7,3.7,8.2,16,12.45,12.95,mat='trim',off=0.14)
    s.box(-3.1,4.1,15.7,17.15,7.6,8.25,mat='trim')
    for t in (0.415,0.5,0.585): s.win(F,t,1.75,0.3,4.25,'arch')  # three entrance arches
    s.win(F,0.5,2.0,0.3,3.6,'door')
    for t in (0.045,0.115,0.185,0.255,0.645,0.715,0.785,0.855,0.945):
        s.win(F,t,1.3,1.05,4.05); s.win(F,t,1.3,4.7,7.55)
    for seg in (E,W):
        for t in (0.14,0.38,0.62,0.86): s.win(seg,t,1.3,1.05,4.05); s.win(seg,t,1.3,4.7,7.55)
    s.band(-14,18,2,16,4.25,4.55,mat='trim',off=0.1)  # floor band between classroom rows
    Tf2=((-2.7,16),(3.7,16))
    for t in (0.22,0.5,0.78): s.win(Tf2,t,0.8,9.2,12.2,'arch')
    for seg in (((3.7,16),(3.7,8.2)),((-2.7,8.2),(-2.7,16))): s.win(seg,0.5,0.8,9.2,12.2,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 16.5m from nomination form, photo proportion and footprint scale; Overture ML height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
