#!/usr/bin/env python3
"""Post, William, Mansion (8 Island Ave., Buckhannon).
Evidence: 2.5-story brick/stone Neo-Classical mansion: stone-veneered south front, 5 first-floor sash + doors, portico porch with Doric columns, second-floor Palladian window and porch with balusters, truncated hip roof, bracketed cornice, 2 dormers (gabled-hip fan + plain hip), 3-story battlemented stone tower SW, porte-cochere/gymnasium east. Photo1/2: rusticated stone front, 2-story portico right of centre, tower left, sleeping porch right.
MATCH: Dist 0.8 m score 39.2, 129 m2 rectangle = main block only; tower and porte-cochere are in adjacent footprints (fragmented match, flagged), modelled as attached volumes at footprint edges.
Frame u at 89 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="93000619"; NAME='Post, William, Mansion'; GERS="b0ec72c6-4ff5-4794-8db4-94136c55e917"
ANG=89; EAVE=7.6; TOTAL=11.2
WALL=[0.62, 0.58, 0.52, 1]; ROOF=[0.28, 0.28, 0.3, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-80.22652825, 38.995966125)
FOOTPRINTS=[
 {'gersId': 'b0ec72c6-4ff5-4794-8db4-94136c55e917', 'version': 1, 'outline': [[-80.2264706, 38.9960252], [-80.2265834, 38.9960267], [-80.2265859, 38.995907], [-80.2264731, 38.9959056], [-80.2264706, 38.9960252]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, P, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005a208b7e7e0e54c0f5fef5c07d7f43404134a957800e54c0ae388bcd7d7f4340068f2562800e54c0c26d6de1797f43401f7b07897e0e54c09ef3aed5797f43405a208b7e7e0e54c0f5fef5c07d7f4340",-80.22652825,38.995966125)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-5 fix: readable east porte-cochere/gymnasium + sleeping porch,
    # both dormers enlarged, tower openings 4/5/6, Palladian legible,
    # blank side wall populated
    s.box(-6.7,6.7,-5.0,5.0,0,0.6,mat='trim')
    s.walls(-6.6,6.6,-4.9,4.9,0.6,7.6)
    s.roof_hip(-6.6,6.6,-4.9,4.9,7.6,10.4,inset=3.2,over=0.35)
    s.walls(-6.6,-3.4,-7.6,-4.9,0.6,10.2)  # SW battlemented stone tower
    s.box(-6.85,-3.15,-7.85,-4.65,10.2,10.9,mat='wall')
    for cu in (-6.4,-5.0,-3.6):
        s.box(cu-0.35,cu+0.35,-7.85,-7.3,10.9,11.2,mat='wall'); s.box(cu-0.35,cu+0.35,-5.2,-4.65,10.9,11.2,mat='wall')
    for cv in (-7.3,-6.25,-5.2):
        s.box(-6.85,-6.3,cv-0.32,cv+0.32,10.9,11.2,mat='wall')
    s.box(-7.8,-6.6,-2.6,2.6,0.5,0.9,mat='trim')  # 2-story portico, south front
    s.box(-7.8,-6.6,-2.6,2.6,4.1,4.45,mat='trim')
    for v in (-2.3,-0.8,0.8,2.3): s.column(-7.55,v,0.9,4.1,r=0.17); s.column(-7.55,v,4.45,7.3,r=0.14)
    s.box(-7.85,-6.55,-2.75,2.75,7.3,7.65,mat='trim')
    s.walls(-4.5,1.5,4.9,7.3,0.6,6.8)  # east porte-cochere + gymnasium above
    s.roof_hip(-4.5,1.5,4.9,7.3,6.8,8.4,inset=1.5,over=0.3)
    s.band(-4.5,1.5,4.9,7.3,3.85,4.1,mat='trim',off=0.08)  # gymnasium floor line
    s.prism([(-4.5,7.3),(1.5,7.3),(1.5,7.95),(-4.5,7.95)],3.9,4.12,mat='trim',cap='trim')  # sleeping-porch deck
    for u in (-4.2,-2.4,-0.6,1.2): s.column(u,7.82,0.6,3.9,r=0.13)
    s.rail(((-4.45,7.9),(1.45,7.9)),4.12,5.0,n=16)
    W(((-4.5,7.3),(1.5,7.3)),[0.28,0.72],2.1,0.6,3.6,'arch')  # porte-cochere arches
    W(((-4.5,7.3),(1.5,7.3)),[0.18,0.5,0.82],1.05,4.5,6.5)  # gymnasium/sleeping porch sash
    W(((1.5,4.9),(1.5,7.3)),[0.5],1.9,0.6,3.6,'arch'); W(((1.5,4.9),(1.5,7.3)),[0.5],1.0,4.5,6.5)
    W(((-4.5,4.9),(-4.5,7.3)),[0.5],1.0,4.5,6.5)
    W(((-6.6,-4.9),(-6.6,4.9)),[0.14,0.32,0.68,0.86],1.0,1.1,3.6)
    W(((-6.6,-4.9),(-6.6,4.9)),[0.5],1.7,0.6,3.7,'door')
    W(((-6.6,-4.9),(-6.6,4.9)),[0.12,0.3,0.7,0.88],1.0,4.7,7.1)
    W(((-6.6,-4.9),(-6.6,4.9)),[0.5],1.35,4.6,7.35,'arch')  # Palladian centre
    W(((-6.6,-4.9),(-6.6,4.9)),[0.393,0.607],0.52,4.7,6.85)  # Palladian flankers v=+-1.05
    W(((6.6,-4.9),(6.6,4.9)),[0.25,0.5,0.75],1.0,1.1,3.6); W(((6.6,-4.9),(6.6,4.9)),[0.25,0.5,0.75],1.0,4.7,7.1)
    W(((-6.6,4.9),(6.6,4.9)),[0.82,0.94],1.0,1.1,3.6); W(((-6.6,4.9),(6.6,4.9)),[0.82,0.94],1.0,4.7,7.1)
    W(((-6.6,-4.9),(6.6,-4.9)),[0.42,0.62,0.82],1.05,1.1,3.6)  # formerly blank side wall
    W(((-6.6,-4.9),(6.6,-4.9)),[0.42,0.62,0.82],1.05,4.7,7.1)
    W(((-6.6,-4.9),(6.6,-4.9)),[0.52],1.1,0.6,3.4,'door')
    # tower openings to documented counts: floor1=4, floor2=5, floor3=6 arched
    W(((-6.6,-7.6),(-6.6,-4.9)),[0.5],0.85,1.2,3.4)
    W(((-6.6,-7.6),(-3.4,-7.6)),[0.3,0.7],0.85,1.2,3.4)
    W(((-3.4,-7.6),(-3.4,-4.9)),[0.5],0.85,1.2,3.4)
    W(((-6.6,-7.6),(-6.6,-4.9)),[0.3,0.7],0.8,4.4,6.6)
    W(((-6.6,-7.6),(-3.4,-7.6)),[0.3,0.7],0.85,4.4,6.6)
    W(((-3.4,-7.6),(-3.4,-4.9)),[0.5],0.85,4.4,6.6)
    W(((-6.6,-7.6),(-6.6,-4.9)),[0.3,0.7],0.8,7.6,9.7,'arch')
    W(((-6.6,-7.6),(-3.4,-7.6)),[0.3,0.7],0.85,7.6,9.7,'arch')
    W(((-3.4,-7.6),(-3.4,-4.9)),[0.3,0.7],0.8,7.6,9.7,'arch')
    s.dormer(-2.4,-4.8,'S',7.5,w=1.8,h=2.1,depth=2.4)  # gabled-hip dormer w/ fan, proud of eave
    W(((-3.3,-4.8),(-1.5,-4.8)),[0.5],0.95,9.05,10.0,'disc')
    s.band(-3.3,-1.5,-4.85,-2.4,7.5,7.75,mat='trim',off=0.07)
    s.dormer(2.6,-4.8,'S',7.5,w=2.1,h=2.1,depth=2.4)  # plain hip dormer (larger, 1890s)
    s.pyramid(2.6,-3.6,1.2,1.2,9.6,10.3)
    s.band(1.55,3.65,-4.85,-2.4,7.5,7.75,mat='trim',off=0.07)
    s.band(-6.6,6.6,-4.9,4.9,7.25,7.6,mat='trim',off=0.09)  # bracketed cornice
    s.brackets(((-6.75,-4.9),(-6.75,4.9)),7.25,n=10)
    s.brackets(((-6.6,-5.05),(6.6,-5.05)),7.25,n=12)
    s.rail(((-7.7,-2.6),(-7.7,2.6)),4.45,5.35,n=14)
    s.steps(((-7.8,-2.6),(-7.8,2.6)),0.5,w=2.4,top=0.9,n=4)
    s.chimney(4.8,3.8,8.0,10.6,w=0.65)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6 m / total 11.2 m from nomination description + photo proportion; Overture height None not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
