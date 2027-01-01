#!/usr/bin/env python3
"""Putnam County Courthouse (3389 Winfield Rd., Winfield).
Evidence: Romanesque Revival brick courthouse 1900: 2-story rectangular block, hip roof, 4 octagonal corner towers with 8-sided conical roofs (west clock tower higher), segmental-arch windows, stringcourses, flat portico 4 square brick columns, semicircular-arch entry + paired window, triangular wall gable, 1900 panel; 3 two-story NE additions 1953/63/74 matching materials doubling size. Photo: corner tower, portico, arched paired window, wall gable.
MATCH: Name-sim 1.00 dist 1.8 m score 63.2, 1210 m2 merged original + 3 additions (flagged merged complex); original block and additions modelled as distinct volumes.
Frame u at 40 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="00000775"; NAME='Putnam County Courthouse'; GERS="82115da3-5971-46d7-b660-7425562aed87"
ANG=40; EAVE=8.6; TOTAL=15.0
WALL=[0.54, 0.3, 0.22, 1]; ROOF=[0.26, 0.26, 0.28, 1]; ACCENT=[0.86, 0.82, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-81.89204151470588, 38.533569402941175)
FOOTPRINTS=[
 {'gersId': '82115da3-5971-46d7-b660-7425562aed87', 'version': 2, 'outline': [[-81.8919371, 38.5335241], [-81.891695, 38.533682], [-81.8916804, 38.5336683], [-81.8915735, 38.533738], [-81.8917429, 38.5338969], [-81.8918498, 38.5338272], [-81.8918372, 38.5338153], [-81.8920763, 38.5336594], [-81.8920919, 38.5336714], [-81.8921171, 38.5336712], [-81.8921347, 38.5336572], [-81.8921345, 38.5336375], [-81.8921232, 38.5336288], [-81.8922129, 38.5335703], [-81.8922294, 38.533583], [-81.8922546, 38.5335828], [-81.8922722, 38.5335688], [-81.892272, 38.5335491], [-81.8922541, 38.5335353], [-81.8922289, 38.5335354], [-81.8922213, 38.5335415], [-81.8921097, 38.5334368], [-81.89212, 38.5334287], [-81.8921198, 38.533409], [-81.8921018, 38.5333952], [-81.8920766, 38.5333954], [-81.892059, 38.5334094], [-81.8920592, 38.5334291], [-81.89207, 38.5334374], [-81.891984, 38.5334935], [-81.8919708, 38.5334834], [-81.8919456, 38.5334835], [-81.8919279, 38.5334976], [-81.8919281, 38.5335172], [-81.8919371, 38.5335241]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000023000000b4a5587f157954c05d9088844a4443406ec0e787117954c0603b18b14f444340fd1eab4a117954c0bab42b3e4f444340bd1e4c8a0f7954c0f450db86514443402cfccf50127954c0c877cebb564443406dfc2e11147954c08ddb1e7354444340ccd655dc137954c05ecd4b0f54444340598231c7177954c0fb1983f34e444340b2e19f08187954c0c0e72c584f444340f32c5272187954c096687f564f4443401d0824bc187954c031a30ee14e44434088484dbb187954c0a835cd3b4e4443402f00e88b187954c0141ad2f24d44434070a422041a7954c0f74e16084c444340e76157491a7954c0cd599f724c44434028ad09b31a7954c0a3daf1704c4443405188dbfc1a7954c03e1581fb4b444340bdc804fc1a7954c0b6a73f564b44434034cef0b01a7954c07a617ce24a444340f3823e471a7954c00f2153e34a444340db125e271a7954c086c77e164b444340717c4853187954c0cf3d35a847444340e2067c7e187954c0b89f4264474443404d47a57d187954c02f3201bf46444340faec2532187954c0f4eb3d4b46444340b8a173c8177954c01e6beb4c464443408fc6a17e177954c082305cc2464443402486787f177954c00b9e9d674744434089efc4ac177954c04cbb3dad4744434089230f44167954c07590d783494443402abfb10c167954c0bdfa1d2f49444340e973ffa2157954c052baf42f49444340f538c258157954c04b3f3ca6494443408af89859157954c03feda64a4a444340b4a5587f157954c05d9088844a444340",-81.89204151470588,38.533569402941175)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-14.0,43.2,-11.9,11.1,0,0.9,mat='trim')
    s.walls(-14.0,4.0,-9.6,9.6,0.9,8.6)  # 1900 block, front v=9.6 NW
    s.roof_hip(-14.0,4.0,-9.6,9.6,8.6,11.8,inset=6.5,over=0.4)
    for (cu,cv,top) in [(-14.0,9.6,15.0),(4.0,9.6,13.6),(-14.0,-9.6,13.6),(4.0,-9.6,13.6)]:
        s.cyl(cu,cv,2.7,0.9,top-3.4,seg=8); s.cone(cu,cv,3.1,top-3.4,top,seg=8)  # octagonal towers
    s.walls(4.0,17.0,-9.9,9.6,0.9,8.2); s.roof_hip(4.0,17.0,-9.9,9.6,8.2,10.8,inset=6.0,over=0.35)  # 1953 addition
    s.walls(17.0,31.1,-9.9,11.1,0.9,8.2); s.roof_hip(17.0,31.1,-9.9,11.1,8.2,10.8,inset=6.5,over=0.35)  # 1963
    s.walls(31.1,43.2,-11.9,11.0,0.9,8.2); s.roof_hip(31.1,43.2,-11.9,11.0,8.2,10.8,inset=6.5,over=0.35)  # 1974
    s.box(-8.0,-2.0,9.6,12.4,0.9,1.4,mat='trim')
    for u in (-7.4,-5.6,-3.8,-2.6): s.box(u-0.35,u+0.35,11.7,12.4,1.4,5.2,mat='wall')
    s.box(-8.2,-1.8,9.5,12.6,5.2,5.7,mat='trim')  # flat portico
    s.roof_gable(-7.6,-2.4,8.6,9.7,8.6,10.6,axis='v',over=0.1)  # triangular wall gable
    W(((-11.0,9.6),(1.0,9.6)),[0.14,0.86],1.05,1.6,4.4,'arch'); W(((-11.0,9.6),(1.0,9.6)),[0.14,0.86],1.05,5.4,8.0,'arch')
    W(((-11.0,9.6),(1.0,9.6)),[0.5],1.9,0.9,4.6,'door')
    W(((-11.0,9.65),(1.0,9.65)),[0.455,0.545],0.85,5.6,8.2,'arch')  # paired window under semicircular arch, stage 5
    W(((-14.0,-9.6),(-14.0,9.6)),[0.22,0.5,0.78],1.05,1.6,4.4,'arch'); W(((-14.0,-9.6),(-14.0,9.6)),[0.22,0.5,0.78],1.05,5.4,8.0,'arch')
    for seg in [((4.0,9.6),(17.0,9.6)),((17.0,11.1),(31.1,11.1)),((31.1,11.0),(43.2,11.0))]:
        W(seg,[0.18,0.42,0.66,0.88],1.05,1.6,4.2,'arch'); W(seg,[0.18,0.42,0.66,0.88],1.05,5.2,7.8,'arch')
    for seg in [((4.0,-9.9),(17.0,-9.9)),((17.0,-9.9),(31.1,-9.9)),((31.1,-11.9),(43.2,-11.9))]:
        W(seg,[0.18,0.42,0.66,0.88],1.05,1.6,4.2,'arch'); W(seg,[0.18,0.42,0.66,0.88],1.05,5.2,7.8,'arch')
    # clock disc added stage 5 below (misplaced arch removed)
    for h in (3.0,5.0,7.0): s.band(-14.0,4.0,-9.6,9.6,h,h+0.28,mat='trim',off=0.07)
    s.band(-14.0,4.0,-9.6,9.6,8.25,8.6,mat='trim',off=0.09)
    s.steps(((-8.0,12.4),(-2.0,12.4)),0.5,w=3.0,top=1.4,n=5)
    # Stage-5 judge fixes: tower openings/fire-doors, clock, panels, SW
    # mirror-front, chimney, corbelling, bell, dog-tooth strips
    for cu in (-14.0,4.0):  # front towers: fire-door 1st, offset sash 2nd
        W(((cu-2.2,12.15),(cu+2.2,12.15)),[0.5],1.05,0.9,3.6,'door')
        W(((cu-2.2,12.15),(cu+2.2,12.15)),[0.58],0.95,5.3,7.9,'arch')
        s.steps(((cu-1.4,12.6),(cu+1.4,12.6)),0.5,w=1.6,top=0.9,n=4)
    for cu in (-14.0,4.0):  # rear towers, one opening/floor
        W(((cu-2.2,-12.15),(cu+2.2,-12.15)),[0.5],1.0,1.6,4.2,'arch')
        W(((cu-2.2,-12.15),(cu+2.2,-12.15)),[0.42],0.95,5.3,7.9,'arch')
    W(((-16.9,7.4),(-11.1,7.4)),[0.5],1.45,9.7,11.15,'disc')  # clock, west (higher) tower front
    s.box(-6.1,-3.9,9.55,9.85,8.55,9.15,mat='trim')  # 1900 panel (lettering not modelled)
    s.box(-6.3,-3.7,9.5,9.8,9.45,10.05,mat='trim')  # commissioners panel
    # southwest side mirrors front: paired windows in place of entry, wall gable
    W(((-14.0,-3.2),(-14.0,3.2)),[0.38,0.62],0.9,1.6,4.4,'arch')
    W(((-14.0,-3.2),(-14.0,3.2)),[0.38,0.62],0.9,5.4,8.0,'arch')
    s.roof_gable(-14.7,-13.5,-2.6,2.6,8.6,10.6,axis='u',over=0.08)  # SW triangular wall gable
    s.chimney(-12.6,4.6,8.2,12.0,w=1.0,mat='wall')  # surviving SW chimney (mate removed per Sec.7)
    s.chimney(-12.6,-5.2,8.2,11.4,w=0.9,mat='wall')  # rear chimney read
    s.brackets(((-13.8,9.75),(3.8,9.75)),8.25,n=24)  # corbelled cornice, front
    s.brackets(((-14.15,-9.4),(-14.15,9.4)),8.25,n=20)  # corbelling, SW side
    for cu,cv in [(-11.6,9.6),(1.6,9.6),(-11.6,-9.6),(1.6,-9.6)]:
        s.box(cu-0.16,cu+0.16,cv-0.16,cv+0.16,0.9,8.6,mat='accent')  # dog-tooth vertical strip
    s.cyl(-5.0,11.0,0.34,4.55,5.2,mat='accent',seg=10); s.cone(-5.0,11.0,0.42,4.25,4.6,mat='accent',seg=10)  # portico bell
    for h in (4.1,6.1): s.band(-14.0,4.0,-9.6,9.6,h,h+0.18,mat='accent',off=0.05)  # alternating stringcourses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6 m / total 15.0 m from nomination description + photo proportion; Overture height 7.465011119842529 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
