#!/usr/bin/env python3
"""Lordsburg--Hidalgo County Library (03001547), 208 E. Third St., Lordsburg.
Evidence read/viewed: 1936-37 Pueblo Revival single-story adobe library, 61x54.3ft, H plan: two N-S reading-room wings + smaller two-story foyer/circulation center, flat roof/parapet, projecting vigas frieze, carved corbels + shallow portal at north entrance, clerestory pair above, half-round log lintels, square paired 2/2 windows north/east, smaller casements west, enclosed south courtyard. Photo 1 viewed.
MATCH: Score 43.4, name-sim 0.88, dist 18.5m; area 279m2 vs nomination 3,057sf=284m2; nearer unnamed fragments rejected by name+area convergence. Anchor vertex-mean.
Frame: u axis -17.5 deg from east, v 90 deg CCW; coordinates in metres about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='03001547'; NAME='Lordsburg--Hidalgo County Library'; GERS='a501f774-fc53-4080-9977-0e215d22fd05'
ANG=-17.5; EAVE=4.2; TOTAL=6.8
WALL=[0.82, 0.7, 0.54, 1]; ROOF=[0.5, 0.44, 0.38, 1]; ACCENT=[0.16, 0.11, 0.07, 1]; TEXTURE='stucco'
ANCHOR=(-108.70767185,32.3480921)
FOOTPRINTS=[{"gersId": 'a501f774-fc53-4080-9977-0e215d22fd05', "version": 3, "outline": [[-108.7075634, 32.3481633], [-108.7077462, 32.3482114], [-108.7077966, 32.3480751], [-108.7076692, 32.3480415], [-108.707642, 32.3480344], [-108.7076137, 32.3480269], [-108.7075634, 32.3481633]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000002eb6ffb7482d5bc06f95719d902c404092b7b7b64b2d5bc0148cef30922c4040144e1c8a4c2d5bc0a68691b98d2c4040bc98c1734a2d5bc04d13b69f8c2c4040abd1ab014a2d5bc006f126648c2c4040e6ecf88a492d5bc06bd03c258c2c40402eb6ffb7482d5bc06f95719d902c4040',-108.70767185,32.3480921)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def flat(s,u0,u1,v0,v1,h): s.box(u0,u1,v0,v1,h,h+0.18,mat="roof")
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-10.6,-3.6,-5.3,10.6,0,4.2)
    flat(s,-10.6,-3.6,-5.3,10.6,4.2)
    s.walls(1.8,7.4,-5.3,10.6,0,4.2)
    flat(s,1.8,7.4,-5.3,10.6,4.2)
    s.walls(-3.6,1.8,2.0,10.6,0,6.8)
    flat(s,-3.6,1.8,2.0,10.6,6.8)
    # Stage 2: openings/features
    s.win(S(-3.6,10.6,1.8,10.6),.5,1.7,.1,2.9,'door')
    for t in (.3,.7): s.win(S(-3.6,10.6,1.8,10.6),t,.9,4.7,6.1)
    for t in (.3,.7): s.win(S(-10.6,10.6,-3.6,10.6),t,1.5,1.3,3.1); s.win(S(1.8,10.6,7.4,10.6),t,1.5,1.3,3.1)
    for t in (.2,.45,.7,.9): s.win(S(7.4,10.6,7.4,-5.3),t,1.4,1.3,3.1)
    for t in (.25,.5,.75): s.win(S(-10.6,-5.3,-10.6,10.6),t,1.0,1.5,2.9)
    # Stage 3: materials/refinement
    s.band(-10.6,7.4,-5.3,10.6,4.05,4.35,mat='wall',off=.1)
    s.band(-3.6,1.8,2.0,10.6,6.55,6.85,mat='wall',off=.1)
    s.chimney(5.8,-3.5,4.2,5.6,.7)
    # Stage 5 fix: reopen H-plan south courtyard (was filled); stepped parapets; bigger portal
    s.box(-3.6,1.8,-5.3,-4.85,0,2.2,mat='wall')
    s.win(S(-3.6,-5.32,1.8,-5.32),.5,1.3,0.1,2.0,'arch')
    for t in (.3,.7): s.win(S(-3.6,2.0,-3.6,-5.3),t,1.1,1.3,3.0); s.win(S(1.8,-5.3,1.8,2.0),t,1.1,1.3,3.0)
    s.band(-10.6,-3.6,-5.3,10.6,4.2,4.75,mat='wall',off=.12); s.band(1.8,7.4,-5.3,10.6,4.2,4.75,mat='wall',off=.12)
    s.band(-3.6,1.8,2.0,10.6,6.8,7.35,mat='wall',off=.12)
    for u,v in ((-10.6,10.6),(7.4,10.6),(-10.6,-5.3),(7.4,-5.3)): s.box(u-.45,u+.45,v-.45,v+.45,4.2,5.15,mat='wall')
    s.box(-3.9,2.1,10.6,12.1,3.32,3.5,mat='trim')
    s.column(-3.4,11.8,0,3.32,.14,mat='accent'); s.column(1.6,11.8,0,3.32,.14,mat='accent'); s.column(-0.9,11.8,0,3.32,.14,mat='accent')
    for u in range(-10,8,2): s.column(u,10.9,3.62,3.88,.085,mat='accent')
    for t in (.3,.7): s.win(S(-10.6,-5.3,-3.6,-5.3),t,1.3,1.3,3.1); s.win(S(7.4,-5.3,1.8,-5.3),t,1.3,1.3,3.1)
    # Stage 6 fix: true stepped parapets (ascending corner steps + caps), portal lightened above
    for u,v in ((-10.6,10.6),(-3.6,10.6),(1.8,10.6),(7.4,10.6),(-10.6,-5.3),(7.4,-5.3)):
        s.box(u-.55,u+.55,v-.55,v+.55,4.75,5.25,mat='wall'); s.box(u-.38,u+.38,v-.38,v+.38,5.25,5.62,mat='wall')
        s.box(u-.45,u+.45,v-.45,v+.45,5.62,5.78,mat='trim')
    for u,v in ((-3.6,10.6),(1.8,10.6),(-3.6,2.0),(1.8,2.0)):
        s.box(u-.5,u+.5,v-.5,v+.5,7.35,7.85,mat='wall'); s.box(u-.4,u+.4,v-.4,v+.4,7.85,8.02,mat='trim')
    s.band(-10.6,-3.6,-5.3,10.6,4.75,4.92,mat='trim',off=.14); s.band(1.8,7.4,-5.3,10.6,4.75,4.92,mat='trim',off=.14)
    s.band(-3.6,1.8,2.0,10.6,7.35,7.52,mat='trim',off=.14)
    for t in (.3,.7):
        u=-10.6+7*t; s.box(u-.95,u+.95,10.55,10.85,3.12,3.34,mat='accent')
        u=1.8+5.6*t; s.box(u-.95,u+.95,10.55,10.85,3.12,3.34,mat='accent')
    for v in range(-4,10,2): s.box(7.35,7.75,v-.09,v+.09,3.62,3.88,mat='accent'); s.box(-10.75,-10.35,v-.09,v+.09,3.62,3.88,mat='accent')
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2m/total 6.8m from nomination form, photo proportion and Overture height 4.864415645599365; see README.',photo_credit="NRHP nomination Text/Photos PDF (cache-nm1)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
