#!/usr/bin/env python3
"""Pyburn House (95001429), 203 Fourth St., Lovington.
Evidence read/viewed: Folk-architecture masonry house ~7,000sf two stories, uncut rock/dressed stone/brick patterned walls with manos/metates/fossils, slate roof with numerous projections/multiple gables, 9'2in ceilings, 18in walls, two shaded porches, main door east off 8ft porch, metal casements with bi-color brick surrounds, irregular multi-stage plan, large boulder at north wall chimney. Photos 1-3 viewed.
MATCH: Two candidates tie 30.9 at 9.1m: 95m2 west fragment rejected as too small for 7,000sf house; chosen 592m2 east/main fragment, still split/merged with wings/garage and north arm; identity assumptive, flagged. Anchor vertex-mean.
Frame: u axis 0.0 deg from east, v 90 deg CCW; coordinates in metres about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='95001429'; NAME='Pyburn House'; GERS='27fc1667-fde7-42da-93e1-0617306bde98'
ANG=0; EAVE=6.4; TOTAL=9.0
WALL=[0.52, 0.44, 0.36, 1]; ROOF=[0.34, 0.36, 0.4, 1]; ACCENT=[0.1, 0.09, 0.08, 1]; TEXTURE='stone'
ANCHOR=(-103.35393224166667,32.94939605)
FOOTPRINTS=[{"gersId": '27fc1667-fde7-42da-93e1-0617306bde98', "version": 4, "outline": [[-103.3537817, 32.9494442], [-103.3539129, 32.9494483], [-103.3539035, 32.9496596], [-103.354, 32.9496626], [-103.3540132, 32.9493637], [-103.3540695, 32.9493655], [-103.354072, 32.9493093], [-103.3539756, 32.9493063], [-103.3539763, 32.9492905], [-103.3538477, 32.9492865], [-103.3538467, 32.949309], [-103.3537878, 32.9493071], [-103.3537817, 32.9494442]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d00000017dbff5ba4d659c03e303663877940407bc84a82a6d659c014df9a8587794040289cdd5aa6d659c08d2a1e728e7940402db29defa7d659c0ff9d488b8e7940408c16fb26a8d659c039c1edbf84794040b5c01e13a9d659c0b03907cf847940407a1b9b1da9d659c0f3a496f7827940403f654689a7d659c082316cde82794040c803368ca7d659c0a5f3e15982794040f3d0d270a5d659c064045438827940400b13a16ca5d659c0346612f58279404053ae9575a4d659c0282e22e58279404017dbff5ba4d659c03e30366387794040',-103.35393224166667,32.94939605)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def flat(s,u0,u1,v0,v1,h): s.box(u0,u1,v0,v1,h,h+0.18,mat="roof")
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-1,14,-10,6,0,6.0)
    s.roof_gable(-1,14,-10,6,6.0,9.0,axis='u',over=.45)
    s.walls(-13,-1,-10,-3,0,4.6)
    s.roof_gable(-13,-1,-10,-3,4.6,7.0,axis='u',over=.4)
    s.walls(-6,3,6,24,0,4.2)
    s.roof_gable(-6,3,6,24,4.2,6.4,axis='v',over=.4)
    # Stage 2: openings/features
    s.win(S(14,6,14,-10),.5,1.5,.15,2.9,'door')
    for t in (.18,.38,.68,.88): s.win(S(14,6,14,-10),t,1.2,1.2,3.2); s.win(S(14,6,14,-10),t,1.1,4.2,5.8)
    for t in (.15,.35,.55,.75,.9): s.win(S(-1,-10,14,-10),t,1.2,1.2,3.2); s.win(S(14,6,-1,6),t,1.2,1.2,3.2)
    for t in (.25,.6,.88): s.win(S(-13,-10,-1,-10),t,1.1,1.1,2.9); s.win(S(3,24,3,6),t,1.1,1.1,2.9)
    # Stage 3: materials/refinement
    s.box(14,16.4,-6.5,2.5,3.1,3.35,mat='roof')
    for v in (-6,0,2.2): s.column(16.1,v,0,3.1,.2,mat='wall')
    s.dormer(4,-6.8,'S',6.4,w=2.1,h=1.9,depth=1.9); s.dormer(9,-6.8,'S',6.4,w=2.1,h=1.9,depth=1.9)
    s.chimney(6,5.2,6.8,9.6,.9,mat='wall')
    # Stage 5 fix: patterned stone/brick wall banding + boulder chimney; porches at scale; dark casements
    s.cyl(6.5,6.6,1.25,0,7.6,mat='wall',seg=9); s.cyl(6.5,6.6,0.85,7.6,9.4,mat='wall',seg=9)
    s.box(14,16.6,-6.8,2.8,0,0.4,mat='wall'); s.roof_shed_u(14,16.6,-6.8,2.8,3.7,3.15,over=.2)
    for v in (-6.2,-2.0,2.2): s.column(16.3,v,0.4,3.2,.27,mat='wall')
    s.box(-10,-3,-12.2,-10,0,0.4,mat='wall'); s.box(-10.2,-2.8,-12.4,-9.9,2.95,3.2,mat='roof')
    for u in (-9.5,-6.5,-3.5): s.column(u,-11.9,0.4,2.95,.24,mat='wall')
    for u,v in ((-1,-10),(14,-10),(14,6),(-13,-10)): s.box(u-.45,u+.45,v-.45,v+.45,0,4.6,mat='trim')
    # Stage 6 fix: patterned stonework -- irregular uncut/dressed/brick stones, mano discs, bi-color surrounds
    _stones=[(-0.2,0.7,1.1,0.55,'trim'),(1.3,1.5,0.8,0.45,'roof'),(2.6,0.6,1.3,0.6,'accent'),(4.4,1.7,0.9,0.5,'trim'),
             (6.0,0.8,1.2,0.55,'roof'),(7.8,1.6,0.75,0.42,'trim'),(9.3,0.65,1.25,0.58,'accent'),(11.1,1.55,0.85,0.48,'roof'),
             (12.6,0.75,1.05,0.52,'trim'),(0.6,2.55,0.95,0.5,'roof'),(3.4,2.7,1.15,0.55,'trim'),(6.8,2.6,0.8,0.45,'accent'),
             (10.2,2.65,1.2,0.52,'trim'),(12.9,2.5,0.8,0.46,'roof'),(1.8,4.0,1.0,0.5,'trim'),(5.2,4.15,0.85,0.46,'roof'),
             (8.6,4.05,1.15,0.54,'accent'),(12.0,4.1,0.9,0.48,'trim')]
    for u,h,w,hh,m in _stones:
        s.box(u,u+w,-10.14,-9.94,h,h+hh,mat=m); s.box(u,u+w,5.94,6.14,h,h+hh,mat=m)
    for v,h,w,hh,m in [(-8.8,0.8,1.1,0.55,'roof'),(-6.9,1.7,0.85,0.46,'trim'),(-4.6,0.7,1.25,0.58,'accent'),
                       (-2.2,1.65,0.9,0.48,'trim'),(0.2,0.75,1.15,0.54,'roof'),(2.8,1.7,0.8,0.44,'trim'),(4.6,0.8,1.0,0.5,'accent')]:
        s.box(13.94,14.14,v,v+w,h,h+hh,mat=m)
    for u in (2.2,6.5,10.8): s.win(S(u-.45,-10.16,u+.45,-10.16),.5,.72,3.55,4.27,'disc',mat='trim')
    for u in (4.3,8.7): s.win(S(u-.45,6.16,u+.45,6.16),.5,.72,3.55,4.27,'disc',mat='roof')
    for t in (.18,.38,.68,.88):
        v=-10+16*t
        s.box(13.96,14.16,v-.78,v+.78,3.28,3.52,mat='accent'); s.box(13.96,14.16,v-.78,v+.78,1.02,1.24,mat='trim')
    for u in (-0.6,13.6):
        for h in (6.35,7.05,7.7): s.box(u-.16,u+.16,-3.4,1.4,h,h+0.3,mat='trim')
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/total 9.0m from nomination form, photo proportion and Overture height 3.521045207977295; see README.',photo_credit="NRHP nomination Text/Photos PDF (cache-nm1)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
