#!/usr/bin/env python3
"""Luna County Courthouse and Park (77000925), 700 S. Silver Ave., Deming.
Evidence read/viewed: 1910 imposing 100x50ft red brick 2.5-story courthouse, north front with Greek portico: two Ionic columns, triangular pediment dentil frieze, balcony iron railing, arched entry, eight arcaded second-story + eight first-story windows with brown sandstone surrounds, central clock tower with double arched window, octagonal clock stage, silver scalloped metal pitched roof, gabled dormers each end + beside tower, high brick foundation/steps; 20x75ft addition. Photo 1 viewed.
MATCH: Score 110.4 point-in-footprint name-sim 0.81; footprint 49.6x29.4m merges historic 30.5x15.2m block + addition south/east; modelled historic block west/center + lower east addition. Anchor vertex-mean.
Frame: u axis 8.0 deg from east, v 90 deg CCW; coordinates in metres about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='77000925'; NAME='Luna County Courthouse and Park'; GERS='dec6e0a4-49e6-43f5-b6ee-d907af919861'
ANG=8; EAVE=9.2; TOTAL=20.5
WALL=[0.56, 0.32, 0.26, 1]; ROOF=[0.68, 0.7, 0.72, 1]; ACCENT=[0.07, 0.11, 0.15, 1]; TEXTURE='brick'
ANCHOR=(-107.75622723125,32.2621324375)
FOOTPRINTS=[{"gersId": 'dec6e0a4-49e6-43f5-b6ee-d907af919861', "version": 2, "outline": [[-107.7561049, 32.2620993], [-107.7559873, 32.2621139], [-107.7560155, 32.2622763], [-107.7561247, 32.2622628], [-107.7561214, 32.2622436], [-107.756213, 32.2622322], [-107.7562174, 32.2622573], [-107.7565366, 32.2622176], [-107.7565127, 32.2620798], [-107.756472, 32.2620849], [-107.7564601, 32.2620162], [-107.7562084, 32.2620475], [-107.7562162, 32.2620925], [-107.7561873, 32.2620961], [-107.7561697, 32.2619945], [-107.7560885, 32.2620045], [-107.7561049, 32.2620993]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000110000001a76ce0564f05ac0fae648788c2140403f6c8e1862f05ac0dc29c2f28c21404039f1d58e62f05ac00982114592214040a98cda5864f05ac08c7ad2d3912140409133034b64f05ac0ebcac23291214040d8f335cb65f05ac0a47a21d390214040a26aaadd65f05ac09251afa59121404088ce7c186bf05ac0c237a858902140408e603eb46af05ac09bf8b4d48b214040be1589096af05ac041237dff8b214040a68e9fd769f05ac0d70231bf8921404079bdeab765f05ac0d13fc1c58a21404025eda1d865f05ac071033e3f8c214040a2c96a5f65f05ac05ff4705d8c21404079ee981565f05ac0ae9d2809892140406e1805c163f05ac0d2730b5d892140401a76ce0564f05ac0fae648788c214040',-107.75622723125,32.2621324375)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def flat(s,u0,u1,v0,v1,h): s.box(u0,u1,v0,v1,h,h+0.18,mat="roof")
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-27.5,3,-2,13.4,0,9.2)
    s.roof_gable(-27.5,3,-2,13.4,9.2,12.6,axis='u',over=.45)
    s.walls(3,22,-5.2,13,0,6.4)
    flat(s,3,22,-5.2,13,6.4)
    s.walls(-15.0,-9.5,6.8,13.4,0,17.4)
    # Stage 2: openings/features
    s.win(S(-27.5,13.4,3,13.4),.6,2.2,1.4,4.6,'arch')
    for t in (.06,.14,.22,.3,.7,.78,.86,.94): s.win(S(-27.5,13.4,3,13.4),t,1.35,1.8,4.4,'arch'); s.win(S(-27.5,13.4,3,13.4),t,1.35,5.6,8.4,'arch')
    for t in (.2,.45,.7,.9): s.win(S(3,-2,-27.5,-2),t,1.3,1.8,8.2,'arch')
    s.win(S(-16,13.4,-8.5,13.4),.5,1.8,11.2,14.2,'arch')
    for t in (.25,.55,.85): s.win(S(3,13,22,13),t,1.5,1.6,4.8)
    # Stage 3: materials/refinement
    s.box(-17.5,-7,13.4,16.2,8.6,9.0,mat='trim'); s.roof_gable(-17.5,-7,13.4,16.4,9.0,11.0,axis='v',over=.15,mat='trim',gable='trim')
    s.column(-16.8,15.8,1.4,8.6,.44,mat='trim'); s.column(-7.7,15.8,1.4,8.6,.44,mat='trim')
    s.box(-16.8,-7.7,15.55,15.85,5.6,5.85,mat='trim'); s.rail(((-16.8,15.8),(-7.7,15.8)),5.85,6.8,n=11)
    s.steps(S(-27.5,13.4,3,13.4),.6,w=6,top=1.4,n=6)
    s.cyl(-12.25,10.1,2.3,17.4,20.1,mat='wall',seg=8); s.cone(-12.25,10.1,2.7,20.1,23.6,mat='roof',seg=8)
    for u in (-23,-19,-5.5,-1.5): s.dormer(u,10.2,'N',10.4,w=1.6,h=1.6,depth=1.8)
    s.band(-27.5,3,-2,13.4,8.8,9.2,mat='trim',off=.1)
    # Stage 5 fix: tall square clock tower + octagonal stage + steep spire (was squat dome on slab)
    s.win(S(-15.0,13.4,-9.5,13.4),.5,2.2,11.4,15.6,'arch')
    s.win(S(-15.0,13.4,-9.5,13.4),.5,1.9,15.9,17.15,'disc',mat='trim')
    s.band(-15.0,-9.5,6.8,13.4,16.95,17.45,mat='trim',off=.18)
    s.brackets(S(-17.5,16.25,-7,16.25),8.6,n=12)
    s.cyl(-12.25,10.1,0.09,23.6,24.5,mat='accent',seg=8)
    for t in (.15,.35,.55,.75,.92): s.win(S(22,13,3,13),t,1.5,1.6,4.8); s.win(S(22,-5.2,3,-5.2),t,1.5,1.6,4.8)
    s.band(3,22,-5.2,13,6.4,6.85,mat='wall',off=.12)
    s.band(-27.5,3,-2,13.4,5.15,5.45,mat='trim',off=.08)
    # Stage 6 fix: tower raised/narrowed above, clock on octagon, balcony + dentil frieze at scale
    s.win(S(-14.3,12.45,-10.2,12.45),.5,1.7,18.15,19.7,'disc',mat='trim')
    s.box(-12.32,-12.18,12.5,12.62,18.92,19.5,mat='accent'); s.box(-12.25,-11.7,12.5,12.62,18.85,18.99,mat='accent')
    for u in (-15.0,-9.5): s.box(u-.32,u+.32,13.05,13.65,9.2,17.4,mat='trim')
    s.box(-17.5,-7,13.4,16.3,5.35,5.68,mat='trim')
    s.brackets(S(-17.5,16.3,-7,16.3),8.6,n=16); s.band(-17.5,-7,13.4,16.3,8.28,8.6,mat='trim',off=.1)
    for u in (-16.8,-7.7): s.box(u-.55,u+.55,15.25,16.35,8.05,8.6,mat='trim'); s.box(u-.55,u+.55,15.25,16.35,1.4,1.95,mat='trim')
    s.rail(((-16.8,15.8),(-7.7,15.8)),5.68,6.75,n=15)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.2m/total 20.5m from nomination form, photo proportion and Overture height 6.753669738769531; see README.',photo_credit="NRHP nomination Text/Photos PDF (cache-nm1)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
