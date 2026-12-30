#!/usr/bin/env python3
"""Wahpeton Hospital, 720-722 Dakota Ave., Wahpeton.
Evidence: Wahpeton Hospital (1911), 720-722 Dakota Ave. Section 7 + Photos 1-3: two-story masonry, approx 50x100ft, raised brick basement, red-orange face brick, stone water table/sills, brick quoins, two belt courses, bell-cast deeply overhung hipped roof, continuous hip dormers east/west, projecting two-story front portico south under pedimented gable with columns/balustrades. Chosen footprint south portico protrusion matches; larger east footprint rejected. Assumptive nearest 8.8m.
Match: assumptive nearest 8.8m (score 31.2); south portico protrusion in footprint converges. GERS 6efe9538-9cd0-4688-a0c4-9ecadf1c18fa v2, score 31.2, 8.8m from NRHP point, 298.2m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-96.61088352, 46.26424366), never the NRHP point. Frame u at 0deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='83001940'; NAME='Wahpeton Hospital'; GERS='6efe9538-9cd0-4688-a0c4-9ecadf1c18fa'
ANG=0; EAVE=8.6; TOTAL=11.6
WALL=[0.58, 0.34, 0.26, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.18, 0.24, 0.3, 1]; TEXTURE='brick'
ANCHOR=(-96.61088352,46.26424366)
FOOTPRINTS=[
 {"gersId": '6efe9538-9cd0-4688-a0c4-9ecadf1c18fa', "version": 2, "outline": [[-96.610788, 46.2641761], [-96.6107864, 46.2643665], [-96.6109021, 46.264367], [-96.6109023, 46.2643463], [-96.6109674, 46.2643465], [-96.6109688, 46.2641768], [-96.6109154, 46.2641765], [-96.6109156, 46.2641524], [-96.6108447, 46.2641522], [-96.6108445, 46.2641763], [-96.610788, 46.2641761]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b00000083328d26172758c042f1be85d0214740dc35d71f172758c039d4efc2d6214740b2231f05192758c0219221c7d621474047e3f505192758c0c8a87c19d6214740057b02171a2758c0f2272a1bd621474016b8e11c1a2758c0542e9e8bd0214740dbe7e73c192758c095ef1989d021474070a7be3d192758c07894efbecf214740d65b5e14182758c04e1542bdcf214740419c8713182758c06c706c87d021474083328d26172758c042f1be85d0214740',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-6.6,7.5,-7.4,13.6,0,8.6)
    s.roof_hip(-6.6,7.5,-7.4,13.6,8.6,11.6,7)
    s.walls(-2.5,3.0,-10.1,-7.4,0,8.2)
    s.roof_gable(-2.5,3.0,-10.1,-7.4,8.2,10.2,axis="v",over=0.3)

def identity(s):
    row(s,((-6.6,-7.4),(7.5,-7.4)),[0.12,0.3,0.72,0.9],1.2,1.8,4.4)
    row(s,((-6.6,-7.4),(7.5,-7.4)),[0.12,0.3,0.72,0.9],1.2,5.4,7.8)
    s.win(((-2.5,-10.1),(3.0,-10.1)),0.5,1.9,0.4,3.6,"door")
    row(s,((-2.5,-10.1),(3.0,-10.1)),[0.22,0.78],1.1,5.2,7.6)
    for seg in [((7.5,-7.4),(7.5,13.6)),((-6.6,13.6),(-6.6,-7.4))]:
        row(s,seg,[0.15,0.35,0.55,0.75,0.92],1.2,1.8,4.4)
        row(s,seg,[0.15,0.35,0.55,0.75,0.92],1.2,5.4,7.8)
    row(s,((7.5,13.6),(-6.6,13.6)),[0.2,0.45,0.7,0.9],1.2,5.4,7.8)

def finish(s):
    s.band(-6.6,7.5,-7.4,13.6,8.25,8.65,mat="trim",off=0.14)
    s.band(-6.6,7.5,-7.4,13.6,4.85,5.15,mat="wall",off=0.08)
    for u in (-2.2,2.7): s.column(u,-10.4,0.4,8.2,0.2)
    s.rail(((-2.5,-10.35),(3.0,-10.35)),4.7,5.6,n=11)
    s.dormer(7.0,3,face="E",h_base=8.9,w=4.5,h=1.5,depth=1.8)
    s.dormer(-6.1,3,face="W",h_base=8.9,w=4.5,h=1.5,depth=1.8)
    s.chimney(5.5,10,10.2,12.4,0.8,mat="wall")
    s.steps(((-2.5,-10.1),(3.0,-10.1)),0.5,w=2.6,top=0.55,n=3)

def refine(s):
    # Dark glazing, bell-cast overhang, continuous dormers, quoins/belt courses, portico
    s.band(-7.0,7.9,-7.8,14.0,8.35,8.85,mat="roof",off=0.42)
    s.band(-6.9,7.8,-7.7,13.9,8.0,8.45,mat="trim",off=0.3)
    for u0,u1 in ((6.45,7.7),(-6.85,-5.6)):
        s.box(u0,u1,-1.5,7.5,8.8,9.95,mat="wall")
        s.roof_hip(u0,u1,-1.5,7.5,9.95,10.75,1.6,over=0.22)
    row(s,((7.75,-1.5),(7.75,7.5)),[0.18,0.42,0.66,0.9],1.05,8.95,9.85)
    row(s,((-6.9,7.5),(-6.9,-1.5)),[0.18,0.42,0.66,0.9],1.05,8.95,9.85)
    for h in (4.8,8.05): s.band(-6.6,7.5,-7.4,13.6,h,h+0.38,mat="trim",off=0.13)
    s.band(-6.6,7.5,-7.4,13.6,0.1,1.15,mat="accent",off=0.11)
    for u,v in ((-6.6,-7.4),(7.5,-7.4),(-6.6,13.6),(7.5,13.6)):
        for i in range(6): s.box(u-0.4,u+0.4,v-0.4,v+0.4,0.5+i*1.35,1.12+i*1.35,mat="trim")
    for u in (-2.35,2.85):
        s.column(u,-10.45,0.35,8.25,0.27)
        s.box(u-0.38,u+0.38,-10.8,-10.1,7.7,8.25,mat="trim")
    s.box(-2.85,3.35,-10.75,-9.95,8.15,8.6,mat="trim")
    s.rail(((-2.5,-10.4),(3.0,-10.4)),0.55,1.35,n=13)

def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6m raised basement + 2 stories, hip ridge 11.6m; Overture height 6.27m mean.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
