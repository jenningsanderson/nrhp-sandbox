#!/usr/bin/env python3
"""Tucker County Courthouse and Jail (1st and Walnut Sts., Parsons).
Evidence: Tucker County Courthouse 1898-1900 red pressed brick Flemish Renaissance/Romanesque, massive rock-faced stone entrance portal flanked two towers: principal 4-story steeply pitched 4-sided roof Gothic wall dormers clock faces, subsidiary 2.5-story brick corbelled eaves conical roof hipped dormer vents, stone voussoirs/label moldings/belt courses/metal coping, curvilinear gables First/Walnut; adjacent west jail/jailor residence 1896 red brick 2-story modified rectangle hipped roof rear ell, stone entrance porch, stone cornice, hipped wall dormer, corbelled chimneys. Photo viewed SE front: clock tower, conical tower, arched portal, curvilinear gable.
MATCH: Top score 90 point-in-footprint, 809.6 m2 combined courthouse+jail polygon, 28.1x37.2 m frame. Modelled both contributing buildings in footprint; complex flagged.
Frame u at 28 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="84003680"; NAME='Tucker County Courthouse and Jail'; GERS="c2ad8cdf-a264-4971-9aba-fe2fbf791377"
ANG=28; EAVE=10.6; TOTAL=19.5
WALL=[0.54, 0.27, 0.2, 1]; ROOF=[0.34, 0.33, 0.35, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="brick"
ANCHOR=(-79.68067268, 39.09679058)
FOOTPRINTS=[
 {'gersId': 'c2ad8cdf-a264-4971-9aba-fe2fbf791377', 'version': 1, 'outline': [[-79.6805807, 39.096908], [-79.6806306, 39.096981], [-79.6808103, 39.096907], [-79.6807926, 39.0968811], [-79.6809004, 39.0968367], [-79.680727, 39.0965834], [-79.6805791, 39.0966443], [-79.6805741, 39.0966235], [-79.6804894, 39.0966583], [-79.6806426, 39.0968825], [-79.6805807, 39.096908]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000007b325aa28eeb53c0425c397b678c43400aeaa5738feb53c0acaa97df698c4340eb515d6592eb53c072e0d572678c4340f716201b92eb53c0dd0c9299668c4340557545df93eb53c0bac61d25658c434045a0fa0791eb53c0122b48d85c8c4340d535a49b8eeb53c023ec25d75e8c43404c80ab868eeb53c03543aa285e8c4340949169238deb53c088b1964c5f8c4340ecd0faa58feb53c0018750a5668c43407b325aa28eeb53c0425c397b678c4340",-79.68067268,39.09679058)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # MERGED FOOTPRINT (stage-5 flag): single 809.6 m2 polygon covers courthouse+jail+gap/grounds.
    # Sub-footprints modelled: courthouse ~15x19 m + towers/portal, jail ~10x14.5 m + rear ell,
    # ~2.5 m gap between; modelled area << polygon. Polygon is NOT traced; fit may stay <3 honestly.
    # massing: courthouse east (+u), jail residence west (-u), front +v
    s.walls(-2.0,13.0,-9.0,10.0,0,10.6)
    s.roof_hip(-2.0,13.0,-9.0,10.0,10.6,14.2,inset=6.0)
    s.walls(9.6,13.4,7.0,11.2,0,15.2)  # principal clock tower
    s.pyramid(11.5,9.1,2.25,2.45,15.2,19.5)
    s.cyl(-1.2,9.6,2.7,0,11.8,seg=12)  # subsidiary conical tower
    s.cone(-1.2,9.6,3.15,11.8,15.6,seg=12)
    s.walls(2.2,7.6,10.0,11.4,0,8.8,mat='trim')  # pale rock-faced stone entrance portal
    s.roof_gable(2.2,7.6,10.0,11.4,8.8,11.4,axis='v',over=0.25,gable='trim')  # curvilinear-gable read
    # curvilinear side gable (Walnut St, east): raised gable wall + stepped stone coping
    s.walls(12.0,13.05,-1.5,2.5,10.6,12.7,mat='wall')
    s.roof_gable(12.0,13.05,-1.5,2.5,12.7,13.9,axis='u',over=0.2)
    for (v0,v1,h) in [(-1.5,-0.5,12.7),(-0.5,0.5,13.35),(0.5,1.5,13.35),(1.5,2.5,12.7)]:
        s.box(12.95,13.28,v0,v1,h,h+0.28,mat='trim')
    s.walls(-14.5,-4.5,-7.0,7.5,0,7.8)  # jail/jailor residence
    s.roof_hip(-14.5,-4.5,-7.0,7.5,7.8,10.8,inset=4.2)
    s.walls(-11.5,-7.5,-11.5,-7.0,0,6.6); s.roof_hip(-11.5,-7.5,-11.5,-7.0,6.6,8.8,inset=2.4)  # rear ell
    # openings/features
    W(((2.2,11.4),(7.6,11.4)),[0.5],2.7,0,5.6,'arch')
    W(((-2.0,10.0),(2.2,10.0)),[0.5],1.15,1.6,4.4,'arch'); W(((-2.0,10.0),(2.2,10.0)),[0.5],1.15,5.6,8.8,'arch')
    W(((7.6,10.0),(9.6,10.0)),[0.5],1.1,1.6,4.4,'arch'); W(((7.6,10.0),(9.6,10.0)),[0.5],1.1,5.6,8.8,'arch')
    W(((9.6,11.2),(13.4,11.2)),[0.5],1.25,2.0,5.0,'arch'); W(((9.6,11.2),(13.4,11.2)),[0.5],1.25,6.4,9.6,'arch')
    W(((9.6,11.2),(13.4,11.2)),[0.5],1.5,11.4,13.6,'disc')  # clock face, front
    W(((13.4,7.0),(13.4,11.2)),[0.5],1.5,11.4,13.6,'disc')  # clock face, east
    # Gothic clock dormers breaking into steep pyramid roof, front + east faces
    s.dormer(11.5,11.15,'N',13.95,w=1.35,h=1.55,depth=1.15)
    s.dormer(13.35,9.1,'E',13.95,w=1.35,h=1.55,depth=1.15)
    # subsidiary tower hipped dormer vents in conical roof
    s.dormer(-1.2,11.95,'N',11.55,w=0.95,h=1.05,depth=0.95)
    s.dormer(-3.55,9.6,'W',11.55,w=0.95,h=1.05,depth=0.95)
    # stone voussoirs/label moldings: trim surround to portal arch + heads over front windows
    for u in (3.35,6.45): s.box(u-0.22,u+0.22,11.4,11.62,0,4.6,mat='trim')
    for (u,h) in [(3.6,5.0),(4.9,5.85),(6.2,5.0)]: s.box(u-0.65,u+0.65,11.4,11.62,h,h+0.4,mat='trim')
    for u in (0.1,8.6):
        s.box(u-0.85,u+0.85,10.0,10.2,4.4,4.68,mat='trim'); s.box(u-0.85,u+0.85,10.0,10.2,8.8,9.08,mat='trim')
    W(((-2.6,12.0),(0.2,12.0)),[0.5],1.05,2.0,4.8,'arch'); W(((-2.6,12.0),(0.2,12.0)),[0.5],1.05,6.2,9.2,'arch')
    for seg in [((13.0,-9.0),(13.0,7.0)),((13.0,-9.0),(-2.0,-9.0))]:
        W(seg,[0.2,0.42,0.64,0.86],1.15,1.6,4.4,'arch'); W(seg,[0.2,0.42,0.64,0.86],1.15,5.6,8.8,'arch')
    W(((-14.5,7.5),(-4.5,7.5)),[0.18,0.42,0.66,0.88],1.05,1.3,3.5); W(((-14.5,7.5),(-4.5,7.5)),[0.18,0.42,0.66,0.88],1.05,4.6,6.9)
    W(((-14.5,7.5),(-4.5,7.5)),[0.54],1.35,0,3.2,'door')
    for seg in [((-14.5,-7.0),(-14.5,7.5)),((-4.5,-11.5),(-14.5,-11.5))]:
        W(seg,[0.3,0.65],1.0,1.3,3.5); W(seg,[0.3,0.65],1.0,4.6,6.9)
    s.dormer(-9.5,7.5,'N',8.1,w=1.7,h=1.5)
    # materials/refinement
    s.band(-2.0,13.0,-9.0,10.0,10.15,10.6,mat='trim',off=0.1)
    s.band(-2.0,13.0,-9.0,10.0,5.05,5.35,mat='trim',off=0.08)
    s.band(-14.5,-4.5,-7.0,7.5,3.85,4.15,mat='trim',off=0.09)  # jail stone cornice
    s.box(-11.2,-7.8,7.5,9.0,3.3,3.55,mat='roof')  # jail entrance porch
    for u in (-10.9,-8.1): s.column(u,8.8,0,3.3,r=0.13)
    s.chimney(-12.5,3,9.6,12.0,w=0.85); s.chimney(-6.5,-3,9.6,12.0,w=0.85); s.chimney(5.5,-4,13.2,15.4,w=0.8)
    s.steps(((2.2,11.4),(7.6,11.4)),0.5,w=3.2,top=0.6,n=4)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.6/total 19.5 (clock tower) from 4-story tower/photo; Overture height null.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
