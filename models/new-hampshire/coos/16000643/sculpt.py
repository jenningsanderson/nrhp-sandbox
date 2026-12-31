#!/usr/bin/env python3
"""Noyes, George Washington, House (16000643), 2 Prospect Terrace, Gorham.
Evidence: Three-story Queen Anne, side-gable main block 3 bays, central ell 2x2 bays, single-story connector to large 1-1/2 story barn; wood clapboard/shingle, brick foundation on granite, asphalt roof, gable dormer over SE bay, shed dormer center, octagonal turret SW with steep shingled cap, patterned brick chimney, wrap-around screened porch on brick piers with turned columns/spindle frieze, blue/teal paint with cream trim in 2016 photo (south+east facades viewed, barn right).
MATCH: assumptive identity_held: nearest 0aa474ba dist10.3m score29.7 margin over 9.6, 398.6m2 merged house+ell+barn ML outline consistent with connected complex in text; no name/address tag in candidate, so flagged. GERS 0aa474ba-0ed6-4816-be0f-a854dfa15e4a v4 score 29.7 dist 10.3m area 398.6m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="16000643"; NAME='Noyes, George Washington, House'; GERS="0aa474ba-0ed6-4816-be0f-a854dfa15e4a"
ANG=0; EAVE=8.6; TOTAL=12.4
WALL=[0.42, 0.62, 0.72, 1]; ROOF=[0.38, 0.4, 0.42, 1]; ACCENT=[0.92, 0.88, 0.76, 1]; TEXTURE="clapboard"
ANCHOR=(-71.1713779,44.3889386)
FOOTPRINTS=[{'gersId': '0aa474ba-0ed6-4816-be0f-a854dfa15e4a', 'version': 4, 'outline': [[-71.1713048, 44.3889709], [-71.1712266, 44.3889548], [-71.1711845, 44.3890592], [-71.171291, 44.3890812], [-71.1713146, 44.3890228], [-71.171374, 44.389035], [-71.1713961, 44.3889802], [-71.1714283, 44.3889868], [-71.1714555, 44.3889196], [-71.1715, 44.3889287], [-71.1715314, 44.3888509], [-71.1715042, 44.3888453], [-71.1715163, 44.3888152], [-71.1713628, 44.3887835], [-71.17132, 44.3888897], [-71.1713362, 44.3888931], [-71.1713048, 44.3889709]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000766968a8f6ca51c03f4c67ccc931464023cd6960f5ca51c0a5cf5845c93146404145d5aff4ca51c09d1a1eb1cc31464058c6866ef6ca51c085beaa69cd314640f31483d1f6ca51c0fdb2c57fcb3146409f58a7caf7ca51c0ebff1ce6cb3146405d0a5927f8ca51c051e56a1aca314640f88667aef8ca51c0b049c851ca314640094e7d20f9ca51c0ff62111ec8314640e5d022dbf9ca51c0e77c676ac83146402d4fd65efaca51c09542c5ddc53146401b88c0ecf9ca51c0065acbaec5314640c7ce801ffaca51c007184cb2c43146401070ad9bf7ca51c0badc60a8c3314640a54929e8f6ca51c029a03f23c7314640bde71b2cf7ca51c0ed11c53fc7314640766968a8f6ca51c03f4c67ccc9314640",-71.1713779,44.3889386)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: merged house+ell+barn outline modelled at photo
    # scale inside it (main 15x19m -> 10.5x11m), flared two-tier
    # shingled turret cap, porch on brick piers with spindle frieze,
    # patterned chimney bands, shingle gable.
    s.walls(-10.5,0,-14,-3,0,8.6); s.roof_gable(-10.5,0,-14,-3,8.6,12.4,axis='u',gable='accent')
    s.walls(0,6,-3,5,0,7.4); s.roof_gable(0,6,-3,5,7.4,10.4,axis='v')  # ell 2x2 bays
    s.walls(6,8.5,3,7,0,3.4); s.roof_shed_u(6,8.5,3,7,3.4,3.9)  # single-story connector
    s.walls(8.5,15.2,3,14,0,5.6); s.roof_gable(8.5,15.2,3,14,5.6,9.2,axis='v')  # barn NE, 6.7x11m
    # Stage-6: turret cap corrected to the stated total height -- cap
    # apex was 14.6m vs TOTAL 12.4m. Shaft/band lowered and the flared
    # two-tier cap compressed so its apex lands exactly at 12.4m,
    # level with the main ridge; sash levels respaced to suit.
    s.cyl(-9.5,-12.5,2.3,0,9.6,seg=8)  # octagonal SW turret
    s.cyl(-9.5,-12.5,2.5,8.8,9.6,mat='accent',seg=8)  # shingle band under cap
    s.cone(-9.5,-12.5,3.1,9.6,11.0,seg=8)  # flared cap, lower tier
    s.cone(-9.5,-12.5,2.0,11.0,12.4,seg=8)  # steep upper tier, apex=TOTAL
    for fl,z in enumerate((1.6,4.8,7.3)):  # turret sash, three levels
        s.win(((-10.6,-14.6),(-8.4,-14.6)),0.5,0.9,z,z+1.7)
    F=((-10.5,-14),(0,-14))  # main south, 3 bays
    for t in (0.38,0.62,0.86):
        s.win(F,t,1.05,1.4,4.0); s.win(F,t,1.05,5.2,7.8)
    s.win(F,0.14,1.15,1.0,3.7,'door')
    for t in (0.3,0.62,0.9):  # main east
        s.win(((0,-14),(0,-3)),t,1.0,1.4,4.0); s.win(((0,-14),(0,-3)),t,1.0,5.2,7.8)
    for t in (0.3,0.7):
        s.win(((0,5),(6,5)),t,0.95,1.4,3.8); s.win(((0,5),(6,5)),t,0.95,4.8,6.9)
        s.win(((15.2,3),(15.2,14)),t,1.0,1.6,3.4)  # barn east sash
    s.win(((15.2,3),(15.2,14)),0.5,3.4,0.2,3.6,'door')  # barn door, east gable end
    s.win(((8.5,14),(15.2,14)),0.5,1.0,4.2,5.6)  # barn loft window north
    # stage-6 detail: barn south gable + ell south were near-blank
    s.win(((15.2,3),(8.5,3)),0.5,1.0,4.2,5.6)  # barn loft window south
    s.win(((15.2,3),(8.5,3)),0.5,2.6,0.2,3.4,'door')  # barn door south
    for t in (0.3,0.7):  # ell south sash, two floors
        s.win(((6,-3),(0,-3)),t,0.95,1.4,3.8); s.win(((6,-3),(0,-3)),t,0.95,4.8,6.9)
    s.dormer(-2.2,-11.8,'S',9.2,w=2.2,h=1.9,depth=2.4)  # gable dormer SE (top 12.31<12.4)
    s.dormer(-6.2,-11.8,'S',9.6,w=1.7,h=1.7,depth=2.0)  # shed dormer centre
    # patterned brick chimney: stacked accent bands + cap
    s.chimney(-1.5,-6,10.2,12.4,1.0)  # stage-6: top at TOTAL (was 13.6)
    for z in (10.8,11.4,12.0): s.box(-2.08,-0.92,-6.58,-5.42,z,z+0.28,mat='accent')
    # wrap porch: deck, sloped roofs, brick piers, turned columns,
    # spindle frieze under the porch roof edge
    s.box(-10.8,1.8,-16.2,-14,0,0.7,mat='accent'); s.box(0,1.8,-14,-2,0,0.7,mat='accent')
    s.roof_shed_v(-10.8,1.8,-16.2,-14,3.5,4.15)
    s.roof_shed_u(0,1.8,-14,-2,4.15,3.5)
    for u in range(-10,2,2):
        s.box(u-0.28,u+0.28,-16.05,-15.5,0.7,1.25,mat='accent')  # brick pier
        s.column(u,-15.8,1.25,3.55,0.09)  # turned column
    for v in range(-13,-2,2):
        s.box(1.25,1.8,v-0.28,v+0.28,0.7,1.25,mat='accent')
        s.column(1.55,v,1.25,3.55,0.09)
    s.rail(((-10.8,-16.0),(1.8,-16.0)),3.05,3.5,n=26)  # spindle frieze, south
    s.rail(((1.65,-14),(1.65,-2)),3.05,3.5,n=24)  # spindle frieze, east
    s.rail(((-10.8,-16.0),(1.8,-16.0)),0.7,1.55,n=26)  # porch railing
    s.steps(((-10.5,-16.2),(0,-16.2)),0.14,w=2.6,top=0.7,n=4)
    s.band(-10.5,0,-14,-3,0,0.7,mat='accent',off=0.07)  # granite/brick foundation
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 12.4m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF / embedded nomination photos")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
