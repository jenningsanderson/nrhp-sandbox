#!/usr/bin/env python3
"""Allison, Capt. Samuel, House (83004005), Keene Rd., Dublin.
Evidence read/viewed: NPS nomination Text Section 7/inventory description + Photos PDF. Inventory description + side-view photo facing west viewed: c.1825-30 two-story frame Federal house, five-bay facade, central doorway elliptical fanlight/sidelights, 6/6 windows, later full-length front porch, single-story rear ell, asbestos siding over clapboards, overlooking Howe Reservoir; 3-stall garage and horse shed separate.
MATCH: Chosen 844afad6 v4 score33.1 dist6.9 area60.4: 8.4x7.4m main-house rectangle SW of NRHP point, facade SW toward Keene Rd/reservoir. REJECTED ec5bdde6 similar rectangle immediately north as rear ell/garage fragment (perpendicular axis), and 13560dcc 149.5m2 SW at 27.4m as barn/garage-scale. Assumptive, identity_held; ell/garage not in footprint, not modelled. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 118.0deg, explicit extents in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='83004005'; NAME='Allison, Capt. Samuel, House'; GERS='844afad6-0b13-47e0-a861-c0a62d0b0cef'
ANG=118.0; EAVE=5.5; TOTAL=8.0
WALL=[0.9, 0.89, 0.84, 1]; ROOF=[0.42, 0.44, 0.46, 1]; ACCENT=[0.17, 0.2, 0.24, 1]; TEXTURE='clapboard'
ANCHOR=(-72.118855, 42.91272425)
FOOTPRINTS=[
 {'gersId': '844afad6-0b13-47e0-a861-c0a62d0b0cef', 'version': 4, 'outline': [[-72.118791, 42.912706], [-72.118839, 42.912773], [-72.118919, 42.912742], [-72.118871, 42.912676], [-72.118791, 42.912706]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000c90391459a0752c0766eda8cd3744540519fe40e9b0752c0fed5e3bed5744540e0f76f5e9c0752c0c3d7d7bad4744540575c1c959b0752c00bec3191d2744540c90391459a0752c0766eda8cd3744540',-72.118855,42.91272425)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # u NW along facade, +v SW front; main v[-3.7,2.5], porch v[2.5,3.7] inside footprint
    s.walls(-4.2,4.2,-3.7,2.5,0,5.5)
    s.roof_gable(-4.2,4.2,-3.7,2.5,5.5,8.0,axis="u",over=0.3)
    s.walls(-2.6,1.8,-8.2,-3.7,0,3.1)  # documented single-storey rear ell (extends beyond fragment footprint toward rejected northern rectangle; noted)
    s.roof_gable(-2.6,1.8,-8.2,-3.7,3.1,4.6,axis="v",over=0.25)
    s.box(-4.2,4.2,2.5,3.7,0,0.35,mat='trim')  # porch deck
    s.roof_shed_v(-4.2,4.2,2.5,3.85,3.55,3.15,over=0.1)  # full-length porch roof
    # === STAGE2 ===
    for u in (-3.2,-1.6,1.6,3.2):
        s.win(((-4.2,2.5),(4.2,2.5)),(u+4.2)/8.4,0.85,1.1,3.0,'rect')
    for u in (-3.2,-1.6,0,1.6,3.2):
        s.win(((-4.2,2.5),(4.2,2.5)),(u+4.2)/8.4,0.85,3.9,5.25,'rect')
    s.win(((-4.2,2.5),(4.2,2.5)),0.5,1.15,0.35,2.75,'door')
    s.win(((-4.2,2.5),(4.2,2.5)),0.5,1.0,2.8,3.35,'disc')  # elliptical fanlight approximated
    for u in (-0.88,0.88): s.win(((u-0.2,2.5),(u+0.2,2.5)),0.5,0.34,0.6,2.6,'rect')  # sidelights
    for t in (0.3,0.7):  # rear-ell sash: rear + both sides, regular rhythm
        s.win(((1.8,-8.2),(-2.6,-8.2)),t,0.8,1.1,2.6)
        s.win(((1.8,-8.2),(1.8,-3.7)),t,0.8,1.1,2.6)
        s.win(((-2.6,-3.7),(-2.6,-8.2)),t,0.8,1.1,2.6)
    s.win(((1.8,-8.2),(-2.6,-8.2)),0.5,0.9,0.2,2.45,'door')
    for v in (-2.2,0.8):
        s.win(((4.2,-3.7),(4.2,2.5)),(v+3.7)/6.2,0.8,1.1,3.0,'rect')
        s.win(((4.2,-3.7),(4.2,2.5)),(v+3.7)/6.2,0.8,3.9,5.25,'rect')
        s.win(((-4.2,2.5),(-4.2,-3.7)),(v+3.7)/6.2,0.8,1.1,3.0,'rect')
        s.win(((-4.2,2.5),(-4.2,-3.7)),(v+3.7)/6.2,0.8,3.9,5.25,'rect')
    # === STAGE3 ===
    for u in (-4.0,-2.0,0,2.0,4.0): s.column(u,3.55,0.35,3.2,0.09)
    s.chimney(0.6,-0.6,6.8,8.7,w=0.85,mat='wall')
    s.chimney(-0.4,-6.0,3.9,5.4,w=0.7,mat='wall')  # rear-ell chimney
    s.band(-4.2,4.2,-3.7,2.5,5.25,5.5,mat='trim',off=0.08)
    s.steps(((-4.2,3.7),(4.2,3.7)),0.5,w=1.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.5m/total 8.0m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
