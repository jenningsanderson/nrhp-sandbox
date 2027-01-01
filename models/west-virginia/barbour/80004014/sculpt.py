#!/usr/bin/env python3
"""Barbour County Courthouse (Court Sq., Philippi).
Evidence: Romanesque Revival courthouse 1903-05, modified rectangle c.95x60 ft, 2.5 stories on raised basement, coursed quarry-faced striated sandstone with pinkish cast, colossal offset four-story tower with battered base, stringcourses, open belfry, pyramidal roof with chamfered corners and short spires, octagonal turret at south corner, steep wall dormers, hipped red pantile roof, arcuated openings, tripartite upper windows with colonettes, massive portal, rear demi-octagonal pavilion. Photos: stone front, tall tower left, wall gable centre, turret right, arched windows.
MATCH: Point-in-footprint score 90, 673.4 m2 irregular footprint incl. tower/turret projections; accepted.
Frame u at 55 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80004014"; NAME='Barbour County Courthouse'; GERS="68471ba1-79e4-4883-81c5-c65f9be20b6b"
ANG=55; EAVE=10.6; TOTAL=19.5
WALL=[0.66, 0.52, 0.42, 1]; ROOF=[0.52, 0.3, 0.24, 1]; ACCENT=[0.2, 0.23, 0.26, 1]; TEXTURE="ashlar"
ANCHOR=(-80.039245325, 39.15251740833333)
FOOTPRINTS=[
 {'gersId': '68471ba1-79e4-4883-81c5-c65f9be20b6b', 'version': 2, 'outline': [[-80.0391818, 39.1523501], [-80.0391469, 39.1523585], [-80.0390385, 39.1524811], [-80.0390973, 39.1525124], [-80.0391181, 39.1525878], [-80.0391784, 39.1526216], [-80.0392562, 39.1526159], [-80.0393264, 39.1526573], [-80.0393967, 39.1525856], [-80.0394643, 39.1525167], [-80.0394167, 39.1524887], [-80.0393226, 39.1524332], [-80.0391818, 39.1523501]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000004c6661f4810254c06b8544358093434059cfff61810254c04162bb7b809343403c32569b7f0254c00ae12c80849343402937f691800254c0031ebd8685934340a00b34e9800254c061623dff879343406aad1ee6810254c0e454c61a8993434093ca6f2c830254c0c0acf5ea88934340a477e052840254c0727f3f468a9343408084bc79850254c097ebc8ec8793434003774595860254c0034ccfaa85934340a45a9fcd850254c039c1edbf84934340993ff042840254c08d695cee829343404c6661f4810254c06b85443580934340",-80.039245325,39.15251740833333)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    # Stage 5 (judge fix): no window behind portal, tripartite upper windows
    # with colonettes, open belfry between corner piers, battered tower
    # base, steep wall dormers breaking the hip, rear demi-octagonal
    # pavilion, reduced roof overhang/smoothness.
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    def TRI(seg,ts,h0=6.2,h1=9.8):
        L=((seg[1][0]-seg[0][0])**2+(seg[1][1]-seg[0][1])**2)**0.5
        for t in ts:
            for d in (-0.85,0.0,0.85):
                s.win(seg,t+d/L,0.52,h0,h1,'arch')
    s.box(-12.1,8.7,-17.0,14.5,0,1.2,mat='trim')
    s.box(7.6,12.8,7.9,13.1,0,1.2,mat='trim')  # turret footing only
    s.walls(-11.5,8.7,-15.0,14.5,1.2,10.6)
    s.roof_hip(-11.5,8.7,-15.0,14.5,10.6,13.8,inset=5.5,over=0.25)
    # tower with battered (stepped, wider at foot) base
    s.box(-12.5,-7.2,-17.4,-12.1,0,2.6,mat='wall')
    s.box(-12.3,-7.4,-17.2,-12.3,2.6,4.6,mat='wall')
    s.walls(-12.1,-7.6,-17.0,-12.5,1.2,14.4)
    # open belfry: corner piers + dark arched voids on all four faces
    for cu,cv in ((-12.1,-17.0),(-7.6,-17.0),(-12.1,-12.5),(-7.6,-12.5)):
        s.box(cu-0.34,cu+0.34,cv-0.34,cv+0.34,14.4,16.2,mat='wall')
    s.band(-12.1,-7.6,-17.0,-12.5,14.4,14.75,mat='trim',off=0.1)
    s.band(-12.1,-7.6,-17.0,-12.5,15.85,16.2,mat='trim',off=0.1)
    for seg in [((-12.1,-17.0),(-7.6,-17.0)),((-7.6,-17.0),(-7.6,-12.5)),
                ((-7.6,-12.5),(-12.1,-12.5)),((-12.1,-12.5),(-12.1,-17.0))]:
        W(seg,[0.5],2.3,14.75,15.9,'arch')
    s.pyramid(-9.85,-14.75,2.6,2.6,16.2,19.5)  # chamfered pyramidal cap
    s.cyl(10.2,10.5,2.7,1.2,12.6,seg=8); s.cone(10.2,10.5,3.05,12.6,15.8,seg=8)
    s.roof_gable(-5.5,1.5,-16.2,-13.8,10.6,14.6,axis='v',over=0.2)
    # rear demi-octagonal pavilion
    s.cyl(-1.4,13.4,2.3,1.2,9.4,seg=8); s.cone(-1.4,13.4,2.6,9.4,11.6,seg=8)
    W(((-3.2,15.2),(0.4,15.2)),[0.3,0.7],0.9,2.2,5.2,'arch')
    W(((-3.2,15.2),(0.4,15.2)),[0.3,0.7],0.9,6.2,8.8,'arch')
    # front: portal clear of windows; upper tripartite
    W(((-11.5,-15.0),(8.7,-15.0)),[0.10,0.54,0.74,0.91],1.25,2.0,5.2,'arch')
    TRI(((-11.5,-15.0),(8.7,-15.0)),[0.10,0.30,0.54,0.74,0.91])
    W(((-11.5,-15.0),(8.7,-15.0)),[0.30],2.4,1.2,6.4,'arch')  # massive portal
    W(((8.7,-15.0),(8.7,14.5)),[0.16,0.36,0.56,0.76,0.92],1.2,2.0,5.2,'arch')
    TRI(((8.7,-15.0),(8.7,14.5)),[0.16,0.36,0.56,0.76,0.92])
    W(((-11.5,14.5),(-11.5,-15.0)),[0.2,0.45,0.7,0.9],1.2,2.0,5.2,'arch')
    TRI(((-11.5,14.5),(-11.5,-15.0)),[0.2,0.45,0.7,0.9])
    W(((8.7,14.5),(-11.5,14.5)),[0.18,0.82],1.2,2.0,5.2,'arch')
    TRI(((8.7,14.5),(-11.5,14.5)),[0.18,0.82])
    for h0,h1 in [(3.0,5.4),(7.0,9.6),(11.4,14.0)]:
        W(((-12.1,-17.0),(-7.6,-17.0)),[0.32,0.68],0.8,h0,h1,'arch')
        W(((-12.1,-12.5),(-12.1,-17.0)),[0.5],0.8,h0,h1,'arch')
    W(((-5.5,-15.2),(1.5,-15.2)),[0.28,0.5,0.72],0.85,11.2,13.2,'arch')
    # steep wall dormers breaking hip slopes (front + both sides)
    s.dormer(-8.6,-14.2,'S',10.4,w=1.5,h=2.3,depth=1.6)
    s.dormer(5.6,-14.2,'S',10.4,w=1.5,h=2.3,depth=1.6)
    s.dormer(7.9,-6.0,'E',10.4,w=1.5,h=2.3,depth=1.6)
    s.dormer(7.9,5.0,'E',10.4,w=1.5,h=2.3,depth=1.6)
    s.dormer(-10.7,2.0,'W',10.4,w=1.5,h=2.3,depth=1.6)
    for h in (5.6,10.2): s.band(-11.5,8.7,-15.0,14.5,h,h+0.35,mat='trim',off=0.09)
    for h in (6.2,10.8): s.band(-12.1,-7.6,-17.0,-12.5,h,h+0.32,mat='trim',off=0.09)
    for cu,cv in [(-12.0,-16.9),(-7.7,-16.9),(-12.0,-12.6),(-7.7,-12.6)]:
        s.cone(cu,cv,0.42,16.2,17.6,seg=6)
    s.steps(((-11.5,-15.0),(8.7,-15.0)),0.3,w=3.6,top=1.2,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.6 m / total 19.5 m from nomination description + photo proportion; Overture height 7.475900650024414 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
