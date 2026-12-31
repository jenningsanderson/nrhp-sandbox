#!/usr/bin/env python3
"""Old Stone House (310 W. Myles Ave., Pennsburo).
Evidence: 2.5-story uncoursed field-stone house, gable roof, 5-bay front x 2-bay depth, 5 openings each front level, 2 front dormers, 1-story porch across stone front, interior end chimneys; long 2-story frame rear addition, hip roof, ~6x2 bays, random fenestration, side porches, 2 corbelled chimneys. Photo: stone gable end to street, long front with porch, dormers, frame ell behind.
MATCH: Point-in-footprint + name-sim 0.81 score 110.3, 476 m2 merged stone+frame trace (flagged merged); both sections modelled distinctly.
Frame u at 79 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78002811"; NAME='Old Stone House'; GERS="06529ef2-0fb4-45b6-870e-a2117f4f678b"
ANG=79; EAVE=6.4; TOTAL=9.8
WALL=[0.58, 0.54, 0.48, 1]; ROOF=[0.34, 0.34, 0.36, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="stone"
ANCHOR=(-80.9720187125, 39.2847454375)
FOOTPRINTS=[
 {'gersId': '06529ef2-0fb4-45b6-870e-a2117f4f678b', 'version': 2, 'outline': [[-80.9721048, 39.2849411], [-80.9721757, 39.2846542], [-80.9720032, 39.2846287], [-80.9719961, 39.2846573], [-80.971972, 39.2846537], [-80.971948, 39.2847513], [-80.9719948, 39.2847582], [-80.9719551, 39.284919], [-80.9721048, 39.2849411]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000037120df7363e54c0a4e430f378a44340d15d6d20383e54c0a3d57f8c6fa44340dfe6e84c353e54c0620097b66ea44340bb55212f353e54c0a90881a66fa443402c280cca343e54c0bb174e886fa44340685a6265343e54c02b7f08bb72a443407478ad29353e54c04822eaf472a443408ceb2983343e54c02881cd3978a4434037120df7363e54c0a4e430f378a44340",-80.9720187125,39.2847454375)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(-12.5,6.0,1.8,11.4,0,6.4)  # stone section, front v=11.4
    s.roof_gable(-12.5,6.0,1.8,11.4,6.4,9.8,axis='u',over=0.35)
    s.walls(-9.2,19.9,-5.9,1.8,0,5.8,mat='trim')  # frame rear addition: light clapboard, distinct from stone (stage 5)
    s.roof_hip(-9.2,19.9,-5.9,1.8,5.8,8.6,inset=3.4,over=0.35)
    s.box(-12.5,6.0,11.4,13.6,0,0.5,mat='trim'); s.roof_shed_v(-12.5,6.0,11.4,13.7,3.5,3.0,over=0.15)
    for u in (-11.5,-7.5,-3.5,0.5,4.5): s.column(u,13.4,0.5,3.05,r=0.1)
    W(((-12.5,11.4),(6.0,11.4)),[0.14,0.32,0.68,0.86],1.05,1.1,3.3); W(((-12.5,11.4),(6.0,11.4)),[0.14,0.32,0.5,0.68,0.86],1.05,4.0,6.0)
    W(((-12.5,11.4),(6.0,11.4)),[0.5],1.2,0.5,3.1,'door')
    W(((6.0,1.8),(6.0,11.4)),[0.3,0.7],1.0,4.0,6.0)
    # frame fenestration: documented random, adjoining series in some rooms
    W(((-9.2,-5.9),(19.9,-5.9)),[0.08,0.24,0.29,0.52,0.71,0.76,0.93],0.95,1.15,3.15)
    W(((-9.2,-5.9),(19.9,-5.9)),[0.15,0.4,0.45,0.63,0.88],0.9,3.95,5.45)
    W(((19.9,-5.9),(19.9,1.8)),[0.5],1.0,1.1,3.2); W(((19.9,-5.9),(19.9,1.8)),[0.5],1.0,3.9,5.5)
    s.dormer(-7.0,9.6,'N',7.2,w=1.2,h=1.4,depth=1.8); s.dormer(1.0,9.6,'N',7.2,w=1.2,h=1.4,depth=1.8)
    s.chimney(-11.8,6.6,7.8,10.6,w=1.0); s.chimney(5.3,6.6,7.8,10.6,w=1.0)
    s.chimney(2.0,-2.0,6.8,9.4,w=0.85); s.chimney(13.0,-2.0,6.8,9.4,w=0.85)
    s.steps(((-12.5,13.6),(6.0,13.6)),0.5,w=2.2,top=0.5,n=3)
    # Stage-5 judge fixes
    for h in (0.9,1.7,2.5,3.3,4.1,4.9): s.band(-9.2,19.9,-5.9,1.8,h,h+0.07,mat='accent',off=0.04)  # clapboard shadow lines on frame ell only
    s.box(-12.7,6.2,1.6,11.6,0,0.55,mat='accent')  # stone foundation distinction
    s.box(-9.4,20.1,-6.1,2.0,0,0.4,mat='accent')  # frame foundation
    # frame side porches (portions of sides)
    s.box(0.0,10.0,-7.7,-5.9,0,0.4,mat='trim'); s.roof_shed_v(0.0,10.0,-7.8,-5.8,2.9,3.35,over=0.12)
    for u in (0.4,3.4,6.4,9.6): s.column(u,-7.5,0.4,2.95,r=0.09)
    s.box(8.0,17.0,1.8,3.6,0,0.4,mat='trim'); s.roof_shed_v(8.0,17.0,1.7,3.7,3.35,2.9,over=0.12)
    for u in (8.4,11.4,14.4,16.6): s.column(u,3.4,0.4,2.95,r=0.09)
    s.dormer(-3.0,3.6,'S',7.2,w=1.2,h=1.4,depth=1.8)  # rear dormer (1 rear, 2 front)
    W(((-12.5,1.8),(-12.5,11.4)),[0.3,0.7],1.0,1.1,3.3)  # gable-end ground openings
    W(((-12.5,1.8),(-12.5,11.4)),[0.5],0.85,6.9,8.4); W(((6.0,1.8),(6.0,11.4)),[0.5],0.85,6.9,8.4)
    W(((6.0,1.8),(6.0,11.4)),[0.5],1.0,1.1,3.3)  # opposite gable ground opening
    for cu in (2.0,13.0):  # corbelled chimney caps, stepped
        s.box(cu-0.62,cu+0.62,-2.62,-1.38,8.95,9.25,mat='wall'); s.box(cu-0.5,cu+0.5,-2.5,-1.5,9.25,9.55,mat='accent')
    s.cyl(-9.2,1.8,0.45,0,5.8,mat='trim',seg=4)  # chamfered frame corner suggestion
    s.box(4.0,6.4,-8.6,-7.9,0,1.5,mat='trim'); s.rail(((4.0,-8.55),(6.4,-8.55)),0.2,1.5,n=7)  # well lattice, south side
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4 m / total 9.8 m from nomination description + photo proportion; Overture height 5.548062801361084 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
