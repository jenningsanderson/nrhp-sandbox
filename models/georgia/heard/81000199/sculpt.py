#!/usr/bin/env python3
"""Heard County Jail (81000199), Court Sq. and Shady Lane, Franklin, Georgia.
Evidence: 1880 Heard County Jail, Franklin: two-story red-brick (American bond) Romanesque-vernacular combined jail/sheriff residence, square form, high pyramidal tower over front centre, hipped main roof in Photos 1-2, corbelled cornice, one-story front porch on four square wooden columns, central front door with transom flanked by one-over-one windows, second-floor central arched opening flanked by four-over-four barred windows, pair of small arched tower openings above, three interior brick chimneys, 1960s framed shed additions east/west and 1930s rear shed. Front faces south (Photo 1: front+east, facing NW).
MATCH: Chosen score 34.2 (>=34), dist 5.8 m, area 142.8 m2, margin 14.1 over 284.9 m2 neighbour to south; 12.2x11.7 m square fits square-plan text. Identity confidence moderate-high; porch/sheds lie outside footprint.
Anchor = footprint ring vertex-mean (-85.09921650, 33.28032700), never the NRHP point.
Frame: u at 0 deg from east, v 90 deg CCW from u; explicit dimensions
from nomination/photos. No procedural generator; hand-sculpted for this building."""
import math, sys
from pathlib import Path
REF="81000199"; NAME='Heard County Jail'; GERS="b42d944c-412b-4a98-b392-90bd36d45b29"
ANG=0; EAVE=6.8; TOTAL=13.5
WALL=[0.52, 0.26, 0.2, 1]; ROOF=[0.23, 0.2, 0.19, 1]; ACCENT=[0.16, 0.15, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-85.09921650,33.28032700)
FOOTPRINTS=[
 {'gersId': 'b42d944c-412b-4a98-b392-90bd36d45b29', 'version': 2, 'outline': [[-85.099282, 33.280274], [-85.099151, 33.280274], [-85.099151, 33.28038], [-85.099282, 33.28038], [-85.099282, 33.280274]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000037c5e3a25a4655c0a5f5b704e0a3404068976f7d584655c0a5f5b704e0a3404068976f7d584655c0eb39e97de3a3404037c5e3a25a4655c0eb39e97de3a3404037c5e3a25a4655c0a5f5b704e0a34040",-85.09921650,33.28032700)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-6.1,6.1,-5.9,5.9,0,6.8)
    s.roof_hip(-6.1,6.1,-5.9,5.9,6.8,9.4,4.2,over=0.35)
    s.walls(-1.9,1.9,-5.9,-2.4,0,10.6)  # front-centre hanging/water tower
    s.pyramid(0,-4.15,2.15,2.0,10.6,13.5)
    s.box(-4.2,4.2,-8.3,-5.9,3.25,3.5,mat='roof')  # porch roof slab
    s.box(6.1,8.6,-3.5,3.5,0,2.8,mat='trim')  # east framed shed (1960s)
    s.box(-8.6,-6.1,-3.5,3.5,0,2.8,mat='trim')  # west framed shed
    s.box(-3.5,3.5,5.9,8.2,0,2.9,mat='trim')  # rear shed (1930s)
    # Stage 2: openings/features
    F=((6.1,-5.9),(-6.1,-5.9)); Bk=((-6.1,5.9),(6.1,5.9))
    Lf=((-6.1,-5.9),(-6.1,5.9)); Rt=((6.1,5.9),(6.1,-5.9))
    s.win(F,0.5,1.3,0.2,2.9,'door')
    for t in (0.22,0.78): s.win(F,t,1.0,0.9,2.9); s.win(F,t,1.0,4.1,6.2)
    s.win(F,0.5,1.2,4.0,6.4,'arch')
    s.win(F,0.44,0.55,8.6,10.1,'arch'); s.win(F,0.56,0.55,8.6,10.1,'arch')
    for seg in (Lf,Rt):
        for t in (0.25,0.5,0.75): s.win(seg,t,0.95,4.1,6.3)
        for t in (0.35,0.65): s.win(seg,t,0.95,0.9,2.9)
    for t in (0.3,0.7): s.win(Bk,t,0.95,4.1,6.2); s.win(Bk,t,0.95,0.9,2.9)
    s.win(Bk,0.5,1.1,0.2,2.7,'door')
    # Stage 3: materials/refinement
    for u in (-3.6,-1.2,1.2,3.6): s.column(u,-8.05,0,3.25,0.14,mat='trim')
    # Stage 5 fix: stepped corbelled cornice (two offsets), smaller chimneys,
    # vertical bars on side/rear/front upper barred windows (judge discrepancy)
    s.band(-6.1,6.1,-5.9,5.9,6.2,6.45,mat='wall',off=0.05)
    s.band(-6.1,6.1,-5.9,5.9,6.45,6.8,mat='wall',off=0.11)  # corbelled cornice
    s.band(-1.9,1.9,-5.9,-2.4,10.25,10.6,mat='wall',off=0.09)
    for u,v in ((-5.2,0),(5.2,0),(0,4.8)): s.chimney(u,v,7.9,9.7,0.55)
    for sx in (-6.16,6.1):
        for t in (0.25,0.5,0.75):
            v=-5.9+11.8*t
            for dv in (-0.28,0,0.28): s.box(sx,sx+0.06,v+dv-0.03,v+dv+0.03,4.15,6.25,mat='accent')
    for t in (0.3,0.7):
        u=-6.1+12.2*t
        for du in (-0.28,0,0.28): s.box(u+du-0.03,u+du+0.03,5.9,5.96,4.15,6.15,mat='accent')
    for u in (-3.42,3.42):
        for du in (-0.28,0,0.28): s.box(u+du-0.03,u+du+0.03,-5.96,-5.9,4.15,6.15,mat='accent')
    s.steps(F,0.5,w=2.2,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8 m / tower total 13.5 m from two-story form + photo proportion; Overture height 4.77 m not used (below two-story eave).',photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
