#!/usr/bin/env python3
"""Mt. Carmel School and Church (Off UT 89, Mt. Carmel).
Evidence: Mt Carmel School and Church: 1-story T-shaped limestone building, hip roof, crowning bell tower; stem c.1890 random ashlar, rebuilt 1923-24 with rear crosswing random rubble, hip roof over both, concrete sills/lintels, symmetrical openings, door in each of three ends, 6/6 double-hung sash side walls. Text Section 7 + Photos pp.1-4 (east facade, southwest corner) viewed.
MATCH: Point-in-footprint top candidate d56d21bf named 'Old Rock Church' (score 90, 212 m2), T outline rotated c.45deg matching stem+crosswing; name convergence.
Frame u at -45 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF='87002061'; NAME='Mt. Carmel School and Church'; GERS='d56d21bf-0dd0-4849-812d-d7dc461f7c31'
ANG=-45; EAVE=4.4; TOTAL=10.3
WALL=[0.72, 0.64, 0.52, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.2, 0.23, 0.21, 1]; TEXTURE='ashlar'
ANCHOR=(-112.6661886625, 37.246654625000005)
FOOTPRINTS=[
 {'gersId': 'd56d21bf-0dd0-4849-812d-d7dc461f7c31', 'version': 1, 'outline': [[-112.6660909, 37.2466403], [-112.666154, 37.2466865], [-112.6661112, 37.2467235], [-112.6661688, 37.2467656], [-112.6663273, 37.2466284], [-112.6662706, 37.2465869], [-112.6662252, 37.2466263], [-112.6661613, 37.2465795], [-112.6660909, 37.2466403]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
# Panelised walls: single-quad walls overpaint openings in painter renders and read as blank.
install_panelization(Builder,[True,1.6])
PTS=footprint_from_wkb('0103000000010000000900000072eab93ba12a5cc01530cbe8919f424060066344a22a5cc0afee586c939f4240f5dfde90a12a5cc0ccd3b9a2949f424065677682a22a5cc090e3e203969f4240a67b421ba52a5cc0e521f884919f42405352712da42a5cc09e8fd728909f42405971056fa32a5cc0b06a5a73919f424018570163a22a5cc0992ec4ea8f9f424072eab93ba12a5cc01530cbe8919f4240',-112.6661886625,37.246654625000005)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)

    s.box(-0.6,7.9,-4.8,5.3,0,0.45,mat='trim'); s.box(-7.7,0.5,-11.0,10.5,0,0.45,mat='trim')
    s.walls(-0.3,7.6,-4.5,5.0,0.45,4.4)
    s.roof_hip(-0.3,7.6,-4.5,5.0,4.4,6.4,2.6,over=0.45)
    s.walls(-7.4,0.2,-10.7,10.2,0.45,4.4)
    s.roof_hip(-7.4,0.2,-10.7,10.2,4.4,6.6,3.0,over=0.45)
 
    W((7.6,-4.5),(7.6,5.0),[0.5],1.2,0.45,3.2,'door')
    W((-0.3,-4.5),(7.6,-4.5),[0.35,0.7],1.05,1.2,3.4)
    W((-0.3,5.0),(7.6,5.0),[0.35,0.7],1.05,1.2,3.4)
    W((-7.4,-10.7),(0.2,-10.7),[0.5],1.2,0.45,3.2,'door')
    W((-7.4,10.2),(0.2,10.2),[0.5],1.2,0.45,3.2,'door')
    W((-7.4,-10.7),(-7.4,10.2),[0.2,0.45,0.7,0.9],1.05,1.2,3.4)
    W((-1.1,-1.1),(1.1,-1.1),[0.5],0.9,6.45,7.45,'arch')
    W((1.1,-1.1),(1.1,1.1),[0.5],0.9,6.45,7.45,'arch')
 
    s.band(-0.3,7.6,-4.5,5.0,4.05,4.42,mat='trim',off=0.08)
    s.chimney(-3.6,6.5,5.6,7.2,0.7,mat='trim')
    s.steps(((7.6,-4.5),(7.6,5.0)),0.5,w=1.8,top=0.45,n=3)
    for v in (-3.2,0,3.2): s.box(7.55,7.8,v-0.55,v+0.55,3.45,3.72,mat='trim')

    # stage-5: crowning bell tower at documented prominence, arched openings all sides
    s.box(-1.55,1.55,-1.55,1.55,5.7,8.2,mat='wall'); s.band(-1.55,1.55,-1.55,1.55,7.85,8.22,mat='trim',off=0.09)
    W((-1.55,-1.55),(1.55,-1.55),[0.5],1.1,6.3,7.7,'arch'); W((-1.55,1.55),(1.55,1.55),[0.5],1.1,6.3,7.7,'arch')
    W((1.55,-1.55),(1.55,1.55),[0.5],1.1,6.3,7.7,'arch'); W((-1.55,-1.55),(-1.55,1.55),[0.5],1.1,6.3,7.7,'arch')
    s.pyramid(0,0,1.9,1.9,8.2,9.85); s.cone(0,0,0.18,9.8,10.35,mat='roof',seg=8)
    # T-plan legibility: regular 6/6 sash on stem + crosswing long sides, concrete lintels/sills
    W((-0.3,-4.5),(7.6,-4.5),[0.12,0.52,0.88],1.05,1.2,3.4); W((-0.3,5.0),(7.6,5.0),[0.12,0.52,0.88],1.05,1.2,3.4)
    W((0.2,-10.7),(0.2,-4.5),[0.3,0.7],1.05,1.2,3.4); W((0.2,5.0),(0.2,10.2),[0.3,0.7],1.05,1.2,3.4)
    W((-7.4,-10.7),(-7.4,10.2),[0.32,0.58,0.82],1.05,1.2,3.4)
    for u in (0.65,3.8,6.65):
        s.box(u-0.65,u+0.65,-4.68,-4.42,3.42,3.68,mat='trim'); s.box(u-0.65,u+0.65,4.92,5.18,3.42,3.68,mat='trim')
    # doors in three ends with surrounds/steps; ashlar stem vs rubble crosswing coursing
    for seg in (((7.6,-4.5),(7.6,5.0)),((-7.4,-10.7),(0.2,-10.7)),((-7.4,10.2),(0.2,10.2))):
        s.steps(seg,0.5,w=1.9,top=0.45,n=3)
    for h in (1.45,2.35,3.25): s.band(-7.4,0.2,-10.7,10.2,h,h+0.09,mat='trim',off=0.05)
    s.band(-0.3,7.6,-4.5,5.0,0.45,0.85,mat='trim',off=0.07)
    for u,v in ((7.6,-4.5),(7.6,5.0),(-7.4,-10.7),(-7.4,10.2)):
        s.box(u-0.24,u+0.24,v-0.24,v+0.24,0.45,4.4,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4/hip ridge 6.4, bell tower total 8.6 m from photos (1 story stone + tower); no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
