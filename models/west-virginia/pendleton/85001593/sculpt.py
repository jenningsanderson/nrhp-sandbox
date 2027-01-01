#!/usr/bin/env python3
"""Bowers House (Brandywine-Sugar Grove Rd., Sugar Grove).
Evidence: Queen Anne house c.1900: two asymmetrical polygonal towers with shingled conical/pyramidal caps and finials, contrasting herringbone wood siding, projecting gables and bays, large brackets, German siding, stone/brick foundation, standing-seam metal roofs, enclosed side/rear porches, wraparound front porch. Photos: white siding, tall octagonal tower with bell-shaped cap left-centre, smaller conical tower right, bay windows, porch across front.
MATCH: Dist 0.9 m score 39.1, 143.8 m2 irregular footprint with tower/bay projections; accepted.
Frame u at 56 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001593"; NAME='Bowers House'; GERS="9d550990-56fa-45db-9764-00cfb4f4605a"
ANG=56; EAVE=6.2; TOTAL=11.4
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.42, 0.44, 0.45, 1]; ACCENT=[0.18, 0.22, 0.25, 1]; TEXTURE="siding"
ANCHOR=(-79.31001271666666, 38.512162225000004)
FOOTPRINTS=[
 {'gersId': '9d550990-56fa-45db-9764-00cfb4f4605a', 'version': 1, 'outline': [[-79.3100891, 38.5121753], [-79.3100647, 38.5121626], [-79.3101093, 38.5121101], [-79.3100392, 38.5120736], [-79.309992, 38.5121291], [-79.3099664, 38.5121158], [-79.3099254, 38.5121641], [-79.309948, 38.5121758], [-79.3099398, 38.5121855], [-79.31001, 38.5122219], [-79.3100206, 38.5122093], [-79.3100481, 38.5122236], [-79.3100891, 38.5121753]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000026d6f37fd8d353c0d5a8d1f58e41434038899c19d8d353c0ff9d488b8e414340de6badd4d8d353c0c4b9e1d28c414340981ea8aed7d353c08f92b2a08b4143406281afe8d6d353c03bea43728d414340f7b64f7dd6d353c0e761b2028d414340c84c58d1d5d353c0b7d7dd978e4143407bdd2230d6d353c0bd6603fa8e414340a42ebe0dd6d353c022fe614b8f414340b6db2e34d7d353c0c265ba7c904143408685a460d7d353c0811a081390414340f76bfcd3d7d353c0a41efd8a9041434026d6f37fd8d353c0d5a8d1f58e414340",-79.31001271666666,38.512162225000004)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    # Stage-5: towers pulled into footprint corners, wraparound porch,
    # bay glazing, herringbone-contrast panels, enclosed rear porch;
    # unevidenced chimney removed.
    s.box(-9.5,5.7,-6.2,3.8,0,0.7,mat='trim')
    s.walls(-9.5,-2.0,-3.5,3.8,0.7,6.2)
    s.roof_gable(-9.5,-2.0,-3.5,3.8,6.2,8.7,axis='u',over=0.35)
    s.walls(-2.0,5.7,-6.2,3.5,0.7,6.2)
    s.roof_hip(-2.0,5.7,-6.2,3.5,6.2,8.35,inset=2.9,over=0.3)
    # Stage-6: tall tower per photos = full-height shaft protruding at
    # the front corner, flared shingled skirt at eave level, glazed
    # upper drum, cap seated on the drum (no floating mushroom flare).
    s.cyl(5.35,3.55,1.6,0.7,6.25,seg=8)               # shaft, proud of walls
    s.cyl(5.35,3.55,1.72,5.95,6.25,mat='trim',seg=8)  # shaft cornice ring
    for h,r in ((6.25,1.95),(6.5,1.78),(6.75,1.58),(7.0,1.42)):
        s.cyl(5.35,3.55,r,h,h+0.27,mat='roof',seg=8)  # stepped bell skirt
    s.cyl(5.35,3.55,1.34,7.25,8.75,seg=8)             # glazed upper drum
    s.cyl(5.35,3.55,1.5,8.6,8.82,mat='trim',seg=8)    # cap seat / eave ring
    s.cone(5.35,3.55,1.52,8.8,11.25,seg=8)            # cap seated on drum
    # small tower, same skirt+drum+seated-cap language, smaller
    s.cyl(-8.2,-2.6,1.35,0.7,6.0,seg=8)
    s.cyl(-8.2,-2.6,1.46,5.75,6.0,mat='trim',seg=8)
    for h,r in ((6.0,1.62),(6.22,1.46),(6.44,1.28)):
        s.cyl(-8.2,-2.6,r,h,h+0.24,mat='roof',seg=8)
    s.cyl(-8.2,-2.6,1.08,6.66,7.85,seg=8)
    s.cyl(-8.2,-2.6,1.22,7.72,7.92,mat='trim',seg=8)
    s.cone(-8.2,-2.6,1.24,7.9,9.75,seg=8)
    # shingle banding following the seated caps
    for h,r in ((9.35,1.22),(10.0,0.84),(10.6,0.48)): s.cyl(5.35,3.55,r,h,h+0.08,mat='accent',seg=8)
    for h,r in ((8.35,0.96),(8.9,0.62)): s.cyl(-8.2,-2.6,r,h,h+0.08,mat='accent',seg=8)
    # wraparound porch: front run + west return, columns and rail
    s.box(-9.5,2.6,3.8,5.6,0.7,1.05,mat='trim'); s.roof_shed_v(-9.5,2.6,3.7,5.7,3.9,3.45,over=0.15)
    s.box(-11.2,-9.5,-0.5,5.6,0.7,1.05,mat='trim'); s.roof_shed_u(-11.3,-9.4,-0.5,5.7,3.45,3.9,over=0.12)
    for u in (-10.9,-9.2,-7.5,-5.8,-4.1,-2.4,-0.7,1.0,2.3): s.column(u,5.4,1.05,3.5,r=0.1)
    for v in (0.0,1.8,3.6): s.column(-11.0,v,1.05,3.5,r=0.1)
    s.rail(((-10.9,5.45),(2.4,5.45)),1.05,1.9,n=22)
    s.rail(((-11.05,-0.3),(-11.05,5.45)),1.05,1.9,n=10)
    # enclosed rear porch
    s.walls(-1.0,4.0,-7.6,-6.2,0.7,3.5); s.box(-1.2,4.2,-7.8,-6.0,3.5,3.75,mat='roof')
    W(((-1.0,-7.6),(4.0,-7.6)),[0.25,0.55,0.85],0.85,1.4,3.1)
    W(((-9.5,3.8),(-2.0,3.8)),[0.25,0.6],0.95,1.3,3.6); W(((-9.5,3.8),(-2.0,3.8)),[0.25,0.6],0.9,4.3,5.9)
    W(((-2.0,3.5),(2.6,3.5)),[0.3,0.75],0.95,1.3,3.6); W(((-2.0,3.5),(2.6,3.5)),[0.3,0.75],0.9,4.3,5.9)
    W(((-9.5,-0.5),(-9.5,3.8)),[0.55],1.05,1.05,3.4,'door')
    W(((5.7,-6.2),(5.7,1.2)),[0.3,0.7],0.95,1.3,3.6); W(((5.7,-6.2),(5.7,1.2)),[0.3,0.7],0.9,4.3,5.9)
    W(((-2.0,-6.2),(5.7,-6.2)),[0.85],0.95,1.3,3.6); W(((-2.0,-6.2),(5.7,-6.2)),[0.3,0.7],0.9,4.3,5.9)
    # tower windows aligned to tower facets (front + side tangents)
    W(((4.45,5.07),(6.25,5.07)),[0.5],0.8,1.8,3.8); W(((4.45,5.07),(6.25,5.07)),[0.5],0.75,4.35,5.85)
    W(((4.7,4.83),(6.0,4.83)),[0.5],0.6,7.45,8.5,'arch')  # drum window
    W(((6.87,2.65),(6.87,4.45)),[0.5],0.7,4.35,5.85); W(((6.63,2.9),(6.63,4.2)),[0.5],0.55,7.45,8.5)
    W(((-9.5,-3.5),(-2.0,-3.5)),[0.3,0.7],0.9,1.5,3.6); W(((-9.5,-3.5),(-2.0,-3.5)),[0.3,0.7],0.9,4.3,5.9)
    W(((-9.0,-3.75),(-7.4,-3.75)),[0.5],0.7,1.8,3.6); W(((-9.0,-3.75),(-7.4,-3.75)),[0.5],0.65,4.4,6.2)
    W(((-9.35,-3.3),(-9.35,-1.9)),[0.5],0.65,4.4,6.2)
    # projecting bay with glazing on front-left block
    s.box(-7.6,-5.6,3.8,4.55,1.05,3.9,mat='wall'); s.box(-7.75,-5.45,3.75,4.7,3.9,4.12,mat='roof')
    W(((-7.6,4.55),(-5.6,4.55)),[0.28,0.72],0.7,1.5,3.6)
    W(((-7.6,4.55),(-7.6,3.8)),[0.5],0.55,1.5,3.6); W(((-5.6,3.8),(-5.6,4.55)),[0.5],0.55,1.5,3.6)
    # herringbone-contrast siding panels: dark banded panels between floors
    for u0,u1,v in ((-9.5,-2.0,3.8),(-2.0,2.6,3.5)):
        for h in (3.85,4.05,4.25): s.seg((u0,v),(u1,v),h,h+0.1,mat='accent',off=0.05)
    s.band(-9.5,-2.0,-3.5,3.8,5.85,6.2,mat='trim',off=0.07); s.band(-2.0,5.7,-6.2,3.5,5.85,6.2,mat='trim',off=0.07)
    s.brackets(((-9.5,3.9),(-2.0,3.9)),5.85,n=8); s.brackets(((-2.0,3.6),(2.6,3.6)),5.85,n=6)
    s.cyl(5.35,3.55,0.08,11.25,11.85,mat='accent',seg=6); s.cyl(-8.2,-2.6,0.07,9.75,10.3,mat='accent',seg=6)
    s.steps(((-9.5,5.6),(-5.5,5.6)),0.5,w=2.0,top=1.05,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2 m / total 11.4 m from nomination description + photo proportion; Overture height None not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
