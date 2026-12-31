#!/usr/bin/env python3
"""United States Post Office-Los Alamos, New Mexico (15000493), 199 Central Park Sq., Los Alamos.
Evidence read/viewed: 1948 one-story+basement Moderne/Territorial Revival post office facing south Central Ave, irregular plan concrete/stone, central cut-limestone core seven bays with incised UNITED STATES POST OFFICE, entries in second-to-last bays, west windowless red-orange stucco volume with brick coping + raised letters, east taller rectangular clock tower (clock removed) with limestone planter, flat roofline, brick cornice, west loading dock/truck bays, north clerestory volume. Text PDF description/figures; Photos PDF placeholder.
MATCH: Score 90 point-in-footprint named Los Alamos Post Office; footprint 39.2x22.3m irregular. Anchor vertex-mean.
Frame: u axis 0.0 deg from east, v 90 deg CCW; coordinates in metres about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='15000493'; NAME='United States Post Office-Los Alamos, New Mexico'; GERS='5d4ebeb6-9b1d-4733-8c89-5b02ee9a58cc'
ANG=0; EAVE=4.8; TOTAL=8.6
WALL=[0.84, 0.78, 0.66, 1]; ROOF=[0.5, 0.48, 0.45, 1]; ACCENT=[0.66, 0.34, 0.26, 1]; TEXTURE='ashlar'
ANCHOR=(-106.3010549,35.88172912307692)
FOOTPRINTS=[{"gersId": '5d4ebeb6-9b1d-4733-8c89-5b02ee9a58cc', "version": 4, "outline": [[-106.3008116, 35.8817369], [-106.3008105, 35.881806], [-106.301087, 35.8818082], [-106.301156, 35.8818103], [-106.3011563, 35.8818039], [-106.3012439, 35.8818066], [-106.3012449, 35.8817482], [-106.3012132, 35.8817479], [-106.3012154, 35.8816101], [-106.3010489, 35.8816083], [-106.3010486, 35.8816286], [-106.3008396, 35.8816264], [-106.3008378, 35.8817372], [-106.3008116, 35.8817369]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000e0000007a104c7f40935ac0959636c1dcf04140c7f2ae7a40935ac052b5dd04dff041400c90680245935ac01d2c5217dff04140a1bfd02346935ac052e3ef28dff0414000df122546935ac01dfe3ff3def04140a6a77e9447935ac0cf32e609dff041408e65b09847935ac047270120ddf04140e8c7ba1347935ac089e87c1dddf041404d03f51c47935ac062a98999d8f04140cbff9a6244935ac0eb30708ad8f041406ce0586144935ac0f01bba34d9f04140dfd5bcf440935ac026a54522d9f04140a31930ed40935ac054d5bac3dcf041407a104c7f40935ac0959636c1dcf04140',-106.3010549,35.88172912307692)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def flat(s,u0,u1,v0,v1,h): s.box(u0,u1,v0,v1,h,h+0.18,mat="roof")
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-14.5,16,-13.3,8.6,0,4.8)
    flat(s,-14.5,16,-13.3,8.6,4.8)
    s.walls(-17.1,-9,-2,8.6,0,5.4)
    flat(s,-17.1,-9,-2,8.6,5.4)
    s.walls(16,22,-4.5,8.5,0,5.2)
    flat(s,16,22,-4.5,8.5,5.2)
    s.walls(16,21.5,-11.4,-4.5,0,9.8)
    flat(s,16,21.5,-11.4,-4.5,9.8)
    # Stage 2: openings/features
    for t in (.08,.22,.36,.5,.64,.78,.92): s.win(S(-14.5,-13.3,16,-13.3),t,2.4,1.8,4.1,mat='roof')
    s.win(S(-14.5,-13.3,16,-13.3),.22,2.0,.1,3.2,'door'); s.win(S(-14.5,-13.3,16,-13.3),.78,2.0,.1,3.2,'door')
    for t in (.2,.45,.7,.9): s.win(S(16,8.6,-14.5,8.6),t,1.8,2.6,4.2,mat='roof')
    s.win(S(16,-11.4,21.5,-11.4),.5,2.7,6.3,9.0,'disc',mat='accent')
    # Stage 3: materials/refinement
    s.band(-14.5,16,-13.3,8.6,4.45,4.85,mat='accent',off=.1)
    s.band(16,21.5,-11.4,-4.5,9.4,9.9,mat='accent',off=.14)
    s.box(-17.1,-9,-13.3,-2,0,5.4,mat='accent')
    s.box(-14.5,16,-13.55,-13.3,4.05,4.45,mat='trim')
    s.box(14,22,-13.8,-11.4,0,1.0,mat='wall')
    # Stage 5 fix: east clock tower as tall square tower (was long low slab); seven-bay core; dock/planter
    s.win(S(21.5,-4.5,21.5,-11.4),.5,2.7,6.3,9.0,'disc',mat='accent')
    s.box(17.2,20.3,-11.65,-11.35,4.6,5.9,mat='trim')
    for i in range(8): s.box(-14.7+i*4.35,-14.25+i*4.35,-13.6,-13.25,0.4,4.5,mat='trim')
    s.box(-14.5,16,-13.62,-13.28,4.0,4.55,mat='trim')
    s.box(-12,13,-15.2,-13.9,0,0.55,mat='wall')
    for t in (.25,.55,.85): s.win(S(16,8.6,-14.5,8.6),t,3.2,0.2,3.6,mat='trim')
    s.box(-12,14,8.6,10.4,0,0.9,mat='wall')
    s.band(-17.1,-9,-13.3,-2,5.05,5.5,mat='trim',off=.12)
    # Stage 6 fix: clock faces dark-ringed with hands; letter band + thunderbird grilles read
    s.win(S(16,-11.52,21.5,-11.52),.5,2.1,6.6,8.7,'disc',mat='trim')
    s.win(S(21.62,-4.5,21.62,-11.4),.5,2.1,6.6,8.7,'disc',mat='trim')
    s.box(18.68,18.82,-11.72,-11.58,7.65,8.45,mat='accent'); s.box(18.75,19.45,-11.72,-11.58,7.58,7.72,mat='accent')
    s.box(21.72,21.86,-8.02,-7.88,7.65,8.45,mat='accent'); s.box(21.72,21.86,-7.95,-7.25,7.58,7.72,mat='accent')
    for i in range(24): s.box(-13.6+i*1.22,-13.05+i*1.22,-13.72,-13.6,4.14,4.4,mat='accent')
    for i in range(7):
        u=-12.4+i*4.35
        s.box(u-.85,u+.85,-13.66,-13.5,3.35,3.95,mat='trim')
        s.win(S(u-.85,-13.72,u+.85,-13.72),.5,.55,3.42,3.9,'disc',mat='accent')
    for v in (-10.5,-7.5,-4.5): s.box(-17.28,-17.08,v-.09,v+.09,0.6,4.9,mat='trim')
    for i in range(6): s.box(-16.6+i*1.25,-16.05+i*1.25,-13.48,-13.34,4.62,4.9,mat='trim')
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.8m/total 8.6m from nomination form, photo proportion and Overture height 4.712676048278809; see README.',photo_credit="NRHP nomination Text/Photos PDF (cache-nm1)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
