#!/usr/bin/env python3
"""Stonehenge (83004079), Windmill Hill Rd. Dublin.
Evidence read/viewed: NPS nomination Text (Dublin MRA inventory description/history) + Photos PDF viewed in cache-cheshire-8. Stonehenge c.1889: 2-1/2-story gambrel-roofed house, first story and end chimneys of massive random boulder construction, shingle-covered upper stories, full porch across front, 8/8 windows ground floor, 6/6 above, three Richardsonian eyebrow dormers rear; above front porch two shingled shed dormers flanking centre dormer with door to railed balcony, low triple shed dormer above. Rear gambrel wing removed 1953, barn taken down c.1970. Photos: front with porch/balcony/dormers, stone end chimney elevation.
MATCH: ASSUMPTIVE identity_held: nearest 2540a50c 189.9m2 dist44.4m score0, next 103m irregular 240.6m2 rejected by distance/form; near-square rectangle converges with main+full front porch. 25-50m band justified by isolation + size/form, no name in footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 11.2deg from east, front facade at -v unless noted in build comments.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004079"; NAME='Stonehenge'; GERS="2540a50c-a68b-464c-9548-3f33cca99cdc"
ANG=11.2; EAVE=6.4; TOTAL=9.2
WALL=[0.54, 0.43, 0.32, 1]; ROOF=[0.24, 0.22, 0.2, 1]; ACCENT=[0.36, 0.34, 0.31, 1]; TEXTURE="shingle"
ANCHOR=(-72.0504618,42.8951049)
FOOTPRINTS=[
 {'gersId': '2540a50c-a68b-464c-9548-3f33cca99cdc', 'version': 4, 'outline': [[-72.0505242, 42.8950292], [-72.0503571, 42.8950609], [-72.0503994, 42.8951806], [-72.0505665, 42.8951489], [-72.0505242, 42.8950292]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import P, UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000005aadac93b0352c0877b1b5190724540c567fc0c390352c0d3b6065b917245403caf67be390352c0c0812447957245407cf1457b3c0352c07346393d9472454005aadac93b0352c0877b1b5190724540",-72.0504618,42.8951049)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: true gambrel (steep lower + shallow upper slopes, no gaps), boulder/shingle contrast, glazed dormers
    s.walls(-6.5,6.5,-3,5.5,0,5.0)  # shingle upper walls (wall mat); boulder band below
    # gambrel slopes: front lower/upper, back upper/lower (ridge v=1.25)
    s.roof_shed_v(-6.5,6.5,-3.35,-1.2,5.0,7.6,over=0.0)
    s.roof_shed_v(-6.5,6.5,-1.2,1.25,7.6,9.2,over=0.0)
    s.roof_shed_v(-6.5,6.5,1.25,3.7,9.2,7.6,over=0.0)
    s.roof_shed_v(-6.5,6.5,3.7,5.85,7.6,5.0,over=0.0)
    for u in (-6.5,6.5):  # gambrel end profile fill
        prof=[(-3,5.0),(-1.2,7.6),(1.25,9.2),(3.7,7.6),(5.5,5.0)]
        for i in range(len(prof)-1):
            s.B.g.triangle('wall',P(s.T(u,1.25),5.0),P(s.T(u,prof[i][0]),prof[i][1]),P(s.T(u,prof[i+1][0]),prof[i+1][1]))
        s.win(((u,-1),(u,3.5)),0.5,0.8,6.2,7.5)  # gable-end attic window
    s.box(-6.5,6.5,-7.0,-3,0,0.4,mat='accent')  # full front porch deck, stone
    F=((-6.5,-3),(6.5,-3)); Bk=((6.5,5.5),(-6.5,5.5))
    for u in (-4.5,-1.5,1.5,4.5): s.win(F,(u+6.5)/13,1.05,0.9,2.9); s.win(F,(u+6.5)/13,0.95,3.7,4.85); s.win(Bk,(u+6.5)/13,0.95,3.7,4.85)
    s.win(F,0.5,1.1,0.4,2.9,'door')
    for t in (0.3,0.7): s.win(((-6.5,5.5),(-6.5,-3)),t,1.0,0.9,2.9); s.win(((6.5,-3),(6.5,5.5)),t,1.0,0.9,2.9); s.win(((6.5,-3),(6.5,5.5)),t,0.9,3.7,4.85)
    s.band(-6.5,6.5,-3,5.5,0,3.2,mat='accent',off=0.09)  # massive random-boulder first story (dark stone accent)
    for row,h in enumerate((0.35,1.15,1.95,2.7)):  # protruding boulders between front openings, coursed
        for u in (-6.0,-3.0,0.9,3.0,6.0):
            uu=u+(0.35 if row%2 else -0.2)
            s.box(uu-0.42,uu+0.42,-3.22,-3.08,h,h+0.55,mat='roof' if (row+int(u))%2 else 'accent')
    s.roof_shed_v(-6.5,6.5,-7.1,-3,3.15,3.6,over=0.15)  # porch roof
    for u in (-6.2,-3.1,0,3.1,6.2): s.column(u,-6.8,0.4,3.15,0.11)
    s.rail(((-6.5,-6.9),(6.5,-6.9)),0.4,1.25,n=18)
    s.chimney(-6.7,1.2,0,10.0,w=1.5,mat='accent'); s.chimney(6.7,1.2,0,10.0,w=1.5,mat='accent')
    for u in (-3.6,3.6):  # glazed shingled shed dormers flanking centre, with shed caps
        s.box(u-1.0,u+1.0,-3.15,-1.1,5.6,7.15,mat='wall')
        s.roof_shed_v(u-1.05,u+1.05,-3.25,-1.0,7.15,7.65,over=0.05)
        s.win(((u-1.0,-3.15),(u+1.0,-3.15)),0.5,1.25,5.85,7.0)
    s.box(-0.85,0.85,-3.15,-1.1,5.6,7.35,mat='wall')
    s.roof_shed_v(-0.9,0.9,-3.25,-1.0,7.35,7.85,over=0.05)
    s.win(((-0.85,-3.15),(0.85,-3.15)),0.5,0.85,5.8,7.2,'door')  # centre dormer door to balcony
    s.rail(((-1.6,-3.3),(1.6,-3.3)),3.6,4.45,n=7)
    s.box(-2.2,2.2,-1.5,0.3,7.85,8.45,mat='wall')  # low triple shed dormer, glazed
    s.roof_shed_v(-2.25,2.25,-1.6,0.4,8.45,8.8,over=0.05)
    for u in (-1.4,0,1.4): s.win(((-2.2,-1.5),(2.2,-1.5)),(u+2.2)/4.4,0.85,7.95,8.4)
    for u in (-3.5,0,3.5):  # rear eyebrow dormers, glazed
        s.box(u-0.8,u+0.8,4.9,5.8,5.7,6.45,mat='wall')
        s.roof_shed_v(u-0.85,u+0.85,4.8,5.9,6.75,6.45,over=0.05)
        s.win(((u+0.8,5.8),(u-0.8,5.8)),0.5,0.95,5.85,6.35)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.2m from nomination storeys + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
