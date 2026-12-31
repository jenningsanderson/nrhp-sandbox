#!/usr/bin/env python3
"""Appleton--Hannaford House (83004007), Hancock Rd., Dublin.
Evidence read/viewed: NPS nomination Text Section 7/inventory description + Photos PDF. Inventory description + front-view photo facing northwest viewed: c.1785 Late Georgian frame four-square, large central chimney, five-bay facade, corniced projecting window frames 12/12 below and 12/8 second story, central doorway Tuscan pilasters/full entablature/triangular pediment, original clapboarding, small single-story porch NE and low gabled shed-ell set back NE, faces southeast toward Hancock Rd a few yards away.
MATCH: Chosen 3d8f02f5 v4 score20.6 dist19.4 area94.1: 9.0x10.6m four-square rectangle east/nearest road. REJECTED 486b3032 near-identical rectangle SW at 35.7m as adjoining farm/neighbour house. Assumptive <=25m, identity_held; shed-ell outside footprint omitted, NE porch inset in footprint strip. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, explicit extents in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='83004007'; NAME='Appleton--Hannaford House'; GERS='3d8f02f5-38b5-4936-b78a-7e3d2308c83a'
ANG=0.0; EAVE=5.8; TOTAL=8.6
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.16, 0.19, 0.23, 1]; TEXTURE='clapboard'
ANCHOR=(-72.00627589999999, 42.9104978)
FOOTPRINTS=[
 {'gersId': '3d8f02f5-38b5-4936-b78a-7e3d2308c83a', 'version': 4, 'outline': [[-72.0063325, 42.9104507], [-72.0062226, 42.9104487], [-72.0062193, 42.9105449], [-72.0063292, 42.9105469], [-72.0063325, 42.9104507]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000b9196ec0670052c0668f06a689744540c0df79f3650052c0c6973f9589744540a886a2e5650052c011853bbc8c744540a1c096b2670052c0b27c02cd8c744540b9196ec0670052c0668f06a689744540',-72.00627589999999,42.9104978)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: true four-square main block fills footprint width (9.0x10.6m);
    # porch no longer steals a strip. Low shed-ell added NE (rear-east, outside
    # footprint as documented) instead of omitted. Identity vs SW neighbour
    # remains assumptive/held - geometry cannot verify it.
    s.walls(-4.5,4.5,-5.3,5.3,0,5.8)
    s.roof_gable(-4.5,4.5,-5.3,5.3,5.8,8.6,axis="u",over=0.3)
    # NE low gabled shed-ell, set back from front (v from 0.6 to rear)
    s.walls(4.5,6.9,0.6,4.9,0,2.7)
    s.roof_gable(4.5,6.9,0.6,4.9,2.7,4.1,axis="v",over=0.25)
    s.win(((6.9,0.6),(6.9,4.9)),0.5,0.85,1.0,2.35)
    s.win(((4.5,4.9),(6.9,4.9)),0.5,0.85,1.0,2.35)
    # small NE porch: canopy + columns over ell east door
    s.win(((6.9,0.6),(6.9,4.9)),0.18,0.95,0.15,2.3,'door')
    s.box(6.9,7.9,0.2,1.9,0,0.3,mat='trim')
    s.roof_shed_u(6.85,8.0,0.1,2.0,3.0,2.65,over=0.08)
    for v in (0.35,1.75): s.column(7.75,v,0.3,2.65,0.09)
    # five-bay front (south), regular rhythm, centre door
    F=((4.5,-5.3),(-4.5,-5.3))
    for u in (-3.6,-1.8,1.8,3.6):
        s.win(F,(u+4.5)/9.0,0.9,1.0,3.1)   # 12/12 lower
    for u in (-3.6,-1.8,0,1.8,3.6):
        s.win(F,(u+4.5)/9.0,0.9,4.0,5.45)  # 12/8 upper
    s.win(F,0.5,1.15,0.3,2.8,'door')
    for v in (-2.6,2.6):
        s.win(((-4.5,5.3),(-4.5,-5.3)),(v+5.3)/10.6,0.85,1.1,3.0)
        s.win(((-4.5,5.3),(-4.5,-5.3)),(v+5.3)/10.6,0.85,4.0,5.45)
    s.win(((4.5,-5.3),(4.5,0.6)),0.5,0.85,1.1,3.0)
    s.win(((4.5,-5.3),(4.5,0.6)),0.5,0.85,4.0,5.45)
    for u in (-3.0,0,3.0):
        s.win(((-4.5,5.3),(4.5,5.3)),(u+4.5)/9.0,0.85,1.1,3.0)
        s.win(((-4.5,5.3),(4.5,5.3)),(u+4.5)/9.0,0.85,4.0,5.45)
    s.chimney(0,0,7.2,9.3,w=1.15,mat='accent')  # large central brick chimney
    for u in (-0.75,0.75): s.column(u,-5.55,0.3,2.9,0.11)  # Tuscan pilasters
    s.box(-0.95,0.95,-5.68,-5.32,2.9,3.25,mat='trim')
    s.pyramid(0,-5.5,1.05,0.28,3.25,3.85,mat='trim')
    s.band(-4.5,4.5,-5.3,5.3,5.5,5.8,mat='trim',off=0.09)
    s.steps(F,0.5,w=1.8,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.8m/total 8.6m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
