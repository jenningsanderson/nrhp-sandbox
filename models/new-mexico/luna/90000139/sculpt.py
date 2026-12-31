#!/usr/bin/env python3
"""US Post Office--Deming Main (90000139), 201 W. Spruce St., Deming.
Evidence read/viewed: Single-story red brick Classical Revival post office on raised basement, original five flat-arched bays south facade, centered entry double doors/three-light transom, limestone surrounds + airplane relief panel, entry stairs square brick buttresses cast-stone caps, 1967 wings east (26ft, projects 2ft) and west (37ft, projects 18ft, two-story) plain brick with cast-stone water/belt/coping, flat built-up roof. Photo 1 viewed.
MATCH: Score 103.6 point-in-footprint name Deming Post Office; footprint shape matches original + projecting wings. Anchor vertex-mean.
Frame: u axis 7.5 deg from east, v 90 deg CCW; coordinates in metres about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='90000139'; NAME='US Post Office--Deming Main'; GERS='b013778d-a45b-4aec-9bf8-aa6604143def'
ANG=7.5; EAVE=6.2; TOTAL=7.4
WALL=[0.56, 0.3, 0.24, 1]; ROOF=[0.45, 0.43, 0.41, 1]; ACCENT=[0.07, 0.11, 0.15, 1]; TEXTURE='brick'
ANCHOR=(-107.76022218235295,32.2676327)
FOOTPRINTS=[{"gersId": 'b013778d-a45b-4aec-9bf8-aa6604143def', "version": 2, "outline": [[-107.7604429, 32.2676353], [-107.760419, 32.2674746], [-107.7603089, 32.2674862], [-107.7603166, 32.2675379], [-107.7601806, 32.2675524], [-107.7601007, 32.2675608], [-107.7600987, 32.2675473], [-107.7600142, 32.2675563], [-107.7600408, 32.2677355], [-107.7601337, 32.2677257], [-107.7601311, 32.2677087], [-107.7601778, 32.2677037], [-107.7601859, 32.2677564], [-107.7602897, 32.2677446], [-107.7602815, 32.2676939], [-107.7603305, 32.2676887], [-107.7603245, 32.2676479], [-107.7604429, 32.2676353]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000120000006d7eb218abf05ac0a9609edf41224040731074b4aaf05ac05ec1919b3c224040e516a9e6a8f05ac0cf90e0fc3c224040c7e6f406a9f05ac0637891ae3e2240406f0388cca6f05ac0b0fb33283f224040ab0a687da5f05ac086d8aa6e3f224040db8e0475a5f05ac009d16bfd3e224040b85f9912a4f05ac05d2beb483f2240400be82a82a4f05ac0363d2828452240409985d107a6f05ac03ce6f2d5442240400acbe9fca5f05ac066ad5747442240404b89c9c0a6f05ac05442661d4422404057d8c2e2a6f05ac0b9a57ad745224040153f2196a8f05ac01e577e74452240403f90bc73a8f05ac05aeb30cb43224040afe94141a9f05ac01f01929f432240403e761728a9f05ac0eaab5049422240406d7eb218abf05ac0a9609edf41224040',-107.76022218235295,32.2676327)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def flat(s,u0,u1,v0,v1,h): s.box(u0,u1,v0,v1,h,h+0.18,mat="roof")
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-10.2,10.3,-9.3,13.1,0,6.2)
    flat(s,-10.2,10.3,-9.3,13.1,6.2)
    s.walls(-20.6,-10.2,-15,3,0,7.4)
    flat(s,-20.6,-10.2,-15,3,7.4)
    s.walls(10.3,18.4,-10.9,9,0,5.8)
    flat(s,10.3,18.4,-10.9,9,5.8)
    # Stage 2: openings/features
    s.win(S(-10.2,-9.3,10.3,-9.3),.5,2.2,1.1,4.7,'door')
    for t in (.12,.31,.69,.88): s.win(S(-10.2,-9.3,10.3,-9.3),t,2.25,1.7,5.1)
    for t in (.25,.55,.85): s.win(S(-20.6,-15,-10.2,-15),t,1.7,4.6,6.6); s.win(S(10.3,-10.9,18.4,-10.9),t,1.6,1.7,4.8)
    s.win(S(-10.2,-15,-10.2,3),.25,2.0,.2,3.2,'door')
    # Stage 3: materials/refinement
    s.box(-3.6,3.7,-11.4,-9.3,0,1.1,mat='trim'); s.steps(S(-10.2,-9.3,10.3,-9.3),.5,w=5,top=1.1,n=5)
    s.box(-4.3,-3.4,-11.2,-10.2,1.1,3.1,mat='wall'); s.box(3.5,4.4,-11.2,-10.2,1.1,3.1,mat='wall')
    # Stage 5 fix: per-volume parapets (floating wireframe bands removed); five-bay limestone framing
    s.band(-10.2,10.3,-9.3,13.1,6.2,6.62,mat='trim',off=.15); s.band(-10.2,10.3,-9.3,13.1,1.0,1.32,mat='trim',off=.08)
    s.band(-20.6,-10.2,-15,3,7.4,7.82,mat='trim',off=.14); s.band(10.3,18.4,-10.9,9,5.8,6.2,mat='trim',off=.14)
    for u in (-9.6,-5.7,-1.8,1.9,5.8,9.7): s.box(u-.32,u+.32,-9.62,-9.25,1.35,5.55,mat='trim')
    s.box(-9.9,10.0,-9.64,-9.25,5.3,5.7,mat='trim')
    s.box(-1.7,1.8,-9.68,-9.28,5.8,6.3,mat='trim'); s.win(S(-1.7,-9.7,1.8,-9.7),.5,1.05,5.85,6.25,'disc',mat='wall')
    s.box(-4.6,-3.2,-11.5,-9.9,3.1,3.45,mat='trim'); s.box(3.3,4.7,-11.5,-9.9,3.1,3.45,mat='trim')
    for t in (.2,.5,.8): s.win(S(-20.6,-15,-10.2,-15),t,1.6,1.4,3.8); s.win(S(18.4,9,18.4,-10.9),t,1.6,1.7,4.8)
    s.steps(S(-10.2,-9.3,10.3,-9.3),.5,w=6.5,top=1.1,n=6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m/total 7.4m from nomination form, photo proportion and Overture height 4.230957984924316; see README.',photo_credit="NRHP nomination Text/Photos PDF (cache-nm1)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
