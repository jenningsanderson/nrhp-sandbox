#!/usr/bin/env python3
"""Lea County Courthouse (87000880), 100 blk. Main St., Lovington.
Evidence read/viewed: Art Deco blond brick courthouse (now Lovington City Hall): central three-story section + two-story wing surrounding, stepped symmetrical west facade with five wall planes/roof levels, flat roofs, metal windows in vertical bands with Indian-motif spandrels, third-story bas-relief panels, stylized diagonal piers at entry, thunderbird/Zia ornament, Deco light standards. Photo 1 viewed. Exact-name Lea County Courthouse footprint 294m NE is the later courthouse, rejected.
MATCH: Score 90 point-in-footprint, named Lovington City Hall (historic courthouse reuse); L footprint 35.2x40.9m incl. wings. Anchor vertex-mean.
Frame: u axis 0.0 deg from east, v 90 deg CCW; coordinates in metres about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='87000880'; NAME='Lea County Courthouse'; GERS='2d321740-5f44-470b-b195-6b9fd3786858'
ANG=0; EAVE=10.8; TOTAL=12.2
WALL=[0.8, 0.68, 0.5, 1]; ROOF=[0.48, 0.46, 0.44, 1]; ACCENT=[0.07, 0.11, 0.15, 1]; TEXTURE='brick'
ANCHOR=(-103.3477698625,32.9463451125)
FOOTPRINTS=[{"gersId": '2d321740-5f44-470b-b195-6b9fd3786858', "version": 2, "outline": [[-103.3478376, 32.9462915], [-103.3479487, 32.9462919], [-103.3479494, 32.9461658], [-103.3475751, 32.9461643], [-103.347573, 32.9465341], [-103.3477186, 32.9465347], [-103.3477194, 32.9463891], [-103.3478371, 32.9463895], [-103.3478376, 32.9462915]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000090000006d14a3f842d659c0cc7d721420794040e3cb9fca44d659c01f7ccd17207940406c6a8fcd44d659c0fecbfff51b794040dad9a1ab3ed659c045926ae91b7940403ffed2a23ed659c03f068607287940407fcd830541d659c0bc838e0c28794040d3cbde0841d659c03be52c472379404079358af642d659c08fe3874a237940406d14a3f842d659c0cc7d721420794040',-103.3477698625,32.9463451125)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def flat(s,u0,u1,v0,v1,h): s.box(u0,u1,v0,v1,h,h+0.18,mat="roof")
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-7,11,-13,13,0,10.8)
    flat(s,-7,11,-13,13,10.8)
    s.walls(-16.8,-7,-19.9,5,0,7.4)
    flat(s,-16.8,-7,-19.9,5,7.4)
    s.walls(11,18.4,-20,21,0,7.4)
    flat(s,11,18.4,-20,21,7.4)
    s.walls(-7,11,13,21,0,7.4)
    flat(s,-7,11,13,21,7.4)
    # Stage 2: openings/features
    s.win(S(-7,-13,-7,13),.5,2.2,.2,3.8,'door')
    for t in (.1,.24,.38,.62,.76,.9): s.win(S(-7,-13,-7,13),t,1.55,1.2,9.8)
    for t in (.18,.42,.66,.88): s.win(S(-16.8,-19.9,-16.8,5),t,1.55,1.2,6.4); s.win(S(18.4,21,18.4,-20),t,1.55,1.2,6.4)
    for t in (.2,.5,.8): s.win(S(-7,21,11,21),t,1.55,1.2,6.4); s.win(S(11,-20,-7,-20),t,1.55,1.2,6.4)
    # Stage 3: materials/refinement
    s.band(-7,11,-13,13,10.35,10.85,mat='trim',off=.1)
    s.steps(S(-7,-13,-7,13),.5,w=4.2,top=.5,n=3)
    s.column(-9.2,-4.6,0,4.6,.09,mat='accent'); s.column(-9.2,4.6,0,4.6,.09,mat='accent')
    # Stage 5 fix: stepped west facade planes + roof-level parapets (floating band removed)
    s.box(-8.0,-7.0,-13,13,0,8.6,mat='wall'); s.box(-8.7,-8.0,-9.5,9.5,0,10.0,mat='wall'); s.box(-9.4,-8.7,-5.5,5.5,0,11.4,mat='wall')
    for t in (.12,.28,.72,.88): s.win(S(-8.7,-9.5,-8.7,9.5),t,1.85,1.0,9.5)
    for t in (.2,.8): s.win(S(-9.4,-5.5,-9.4,5.5),t,1.85,1.0,10.9)
    s.win(S(-9.4,-5.5,-9.4,5.5),.5,2.6,0.2,4.2,'door')
    s.box(-10.0,-9.4,-2.7,-1.8,0,5.4,mat='trim'); s.box(-10.0,-9.4,1.8,2.7,0,5.4,mat='trim')
    s.box(-9.8,-9.4,-1.8,1.8,5.4,5.9,mat='trim'); s.win(S(-9.82,-1.8,-9.82,1.8),.5,2.3,6.2,8.5,'disc')
    for v in (-7.5,7.5): s.box(-8.85,-8.65,v-1.25,v+1.25,7.4,9.6,mat='trim')
    s.band(-7,11,-13,13,10.8,11.25,mat='wall',off=.12)
    s.band(-16.8,-7,-19.9,5,7.4,7.8,mat='wall',off=.12); s.band(11,18.4,-20,21,7.4,7.8,mat='wall',off=.12); s.band(-7,11,13,21,7.4,7.8,mat='wall',off=.12)
    s.steps(S(-9.4,-5.5,-9.4,5.5),.5,w=5.0,top=.5,n=3)
    # Stage 6 fix: five ascending west planes to a tall centre; dense vertical bands + spandrels; Zia cross
    s.box(-9.9,-9.4,-1.5,1.5,0,12.6,mat='wall'); s.box(-10.05,-9.35,-1.65,1.65,12.6,12.95,mat='trim')
    for t in (.08,.92): s.win(S(-8.0,-13,-8.0,13),t,1.85,1.0,8.1)
    for v in (-11.9,-7.6,-3.8,3.8,7.6,11.9):
        u=-8.12 if abs(v)>9.5 else -8.82
        for h in (3.4,6.6): s.box(u-.1,u+.1,v-.95,v+.95,h,h+0.55,mat='trim')
    s.box(-10.02,-9.88,-0.14,0.14,9.2,11.6,mat='trim'); s.box(-10.02,-9.88,-1.2,1.2,10.26,10.54,mat='trim')
    s.win(S(-10.04,-1.5,-10.04,1.5),.5,1.15,9.85,11.0,'disc',mat='accent')
    for v in (-4.6,4.6):
        s.box(-10.15,-9.85,v-.55,v-.25,0,4.9,mat='trim'); s.box(-10.15,-9.85,v+.25,v+.55,0,4.9,mat='trim')
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.8m/total 12.2m from nomination form, photo proportion and Overture height 4.458800315856934; see README.',photo_credit="NRHP nomination Text/Photos PDF (cache-nm1)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
