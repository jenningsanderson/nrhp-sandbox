#!/usr/bin/env python3
"""Lordsburg High School (15000606), 209 Penn St., Lordsburg.
Evidence read/viewed: Two-story (ground-over-basement) red brick T-plan high school, flat roofs/parapets cast-stone coping, east main facade with 4 banks of 4 windows flanking central entrance, rounded Mission Revival parapet over entry, dentil cornice, quoins, attic louvers/oculi, taller rear (west) auditorium stem with pilastered tall windows, side entries north/south. Text PDF figures; Photos PDF placeholder not digitized.
MATCH: Reassigned by exact name 'Lordsburg High School' + T-plan/area 2,422m2; NRHP point 278m east is a locator offset, score 25 from name only; nearest unnamed candidates rejected. Anchor vertex-mean, flagged unverified.
Frame: u axis -16.5 deg from east, v 90 deg CCW; coordinates in metres about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='15000606'; NAME='Lordsburg High School'; GERS='65a2fb11-1b8f-41f2-8b58-1daaba07987e'
ANG=-16.5; EAVE=8.2; TOTAL=11.5
WALL=[0.56, 0.3, 0.24, 1]; ROOF=[0.42, 0.4, 0.4, 1]; ACCENT=[0.07, 0.11, 0.15, 1]; TEXTURE='brick'
ANCHOR=(-108.714901278125,32.349844465625)
FOOTPRINTS=[{"gersId": '65a2fb11-1b8f-41f2-8b58-1daaba07987e', "version": 5, "outline": [[-108.715047, 32.3501116], [-108.7151423, 32.3501352], [-108.7151656, 32.3500682], [-108.71515, 32.3500643], [-108.7151621, 32.3500295], [-108.7151777, 32.3500334], [-108.7152316, 32.3498783], [-108.715216, 32.3498744], [-108.7152283, 32.3498388], [-108.715244, 32.3498427], [-108.7152687, 32.3497718], [-108.7151775, 32.3497492], [-108.7151711, 32.3497676], [-108.7149021, 32.349701], [-108.7149165, 32.3496595], [-108.7148867, 32.3496521], [-108.7148947, 32.3496289], [-108.7148363, 32.3496144], [-108.7148283, 32.3496376], [-108.7146669, 32.3495976], [-108.714653, 32.3496376], [-108.7146221, 32.3496299], [-108.7145834, 32.3497411], [-108.7145485, 32.3497325], [-108.7145129, 32.3498348], [-108.7145478, 32.3498435], [-108.7145108, 32.3499498], [-108.7145401, 32.3499571], [-108.7145318, 32.3499812], [-108.7146982, 32.3500225], [-108.7147146, 32.3499751], [-108.7150643, 32.3500617], [-108.715047, 32.3501116]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000002100000096067e54c32d5bc0a1f9f774d02c40401e9f35e4c42d5bc0d696f03ad12c40405aceef45c52d5bc04f2fe708cf2c4040006f8104c52d5bc0a2ff2fe8ce2c4040adb54137c52d5bc04f9143c4cd2c40400615b078c52d5bc0fcc0fae4cd2c404035c4c25ac62d5bc0400ae8cfc82c4040dc645419c62d5bc093da30afc82c40401e6beb4cc62d5bc09a6f8e84c72c4040412ac58ec62d5bc0479f45a5c72c40408e965ef6c62d5bc012088552c52c40407155d977c52d5bc0ade6ef94c42c4040d762015dc52d5bc0a799492fc52c4040dfd5bcf4c02d5bc073309b00c32c4040bbb72231c12d5bc02c9e7aa4c12c40401a3625b4c02d5bc0263d6766c12c40405c25b3d5c02d5bc0449ec9a3c02c4040989fc0e0bf2d5bc0f71a272ac02c404056b032bfbf2d5bc0d9b9c4ecc02c404028c23c1abd2d5bc04b61399dbf2c404040bfefdfbc2d5bc0d9b9c4ecc02c4040ed1f555ebc2d5bc0141a2dacc02c4040ed5003bcbb2d5bc09648fd50c42c4040fab9a129bb2d5bc096ecd808c42c40407d845094ba2d5bc058800063c72c4040711bb226bb2d5bc0ed9bfbabc72c4040e2a8818bba2d5bc0f11eb127cb2c40408e4b6606bb2d5bc062c0ed64cb2c4040ee3c96e3ba2d5bc0801b182fcc2c4040a5e0849dbd2d5bc09d2e8b89cd2c4040513e4ee2bd2d5bc00975ecfbcb2c404060c20d9dc32d5bc0848a60d2ce2c404096067e54c32d5bc0a1f9f774d02c4040',-108.714901278125,32.349844465625)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def flat(s,u0,u1,v0,v1,h): s.box(u0,u1,v0,v1,h,h+0.18,mat="roof")
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(18,35,-20,22,0,8.2)
    flat(s,18,35,-20,22,8.2)
    s.walls(-30,18,-9,12,0,10.2)
    flat(s,-30,18,-9,12,10.2)
    s.walls(-30,13,12,24,0,7.4)
    flat(s,-30,13,12,24,7.4)
    # Stage 2: openings/features
    s.win(S(35,22,35,-20),.5,2.4,.2,3.6,'door')
    for t in (.06,.14,.22,.3,.7,.78,.86,.94): s.win(S(35,22,35,-20),t,1.6,1.0,3.4); s.win(S(35,22,35,-20),t,1.6,4.8,7.4)
    for t in (.15,.35,.55,.75,.9): s.win(S(-30,12,18,12),t,1.6,5.6,9.2); s.win(S(18,-9,-30,-9),t,1.6,5.6,9.2); s.win(S(-30,12,18,12),t,1.4,1.2,3.6)
    for t in (.3,.7): s.win(S(-30,-9,-30,12),t,1.6,4.8,7.6)
    # Stage 3: materials/refinement
    s.band(18,35,-20,22,7.85,8.25,mat='trim',off=.1)
    s.band(-30,18,-9,12,9.85,10.25,mat='trim',off=.1)
    s.steps(S(35,22,35,-20),.5,w=4,top=.5,n=3)
    s.chimney(-24,16,7.4,9.4,.9)
    # Stage 5 fix: Mission parapet entry bay (was floating disc); 4+4 window banks; quoins/dentils
    s.box(34.7,35.7,-5.0,5.0,0,9.6,mat='wall')
    s.win(S(35.7,5.0,35.7,-5.0),.5,2.7,0.2,4.4,'arch'); s.win(S(35.7,5.0,35.7,-5.0),.5,1.5,8.3,9.8,'disc')
    for v in (-5.0,5.0): s.box(34.6,35.8,v-.35,v+.35,0,9.6,mat='trim')
    s.brackets(S(35,22,35,-20),7.85,n=18)
    for u,v in ((18,-20),(18,22),(35,-20),(35,22)): s.box(u-.35,u+.35,v-.35,v+.35,0,8.2,mat='trim')
    s.band(-30,18,-9,12,10.2,10.65,mat='wall',off=.12); s.band(18,35,-20,22,8.2,8.6,mat='wall',off=.12)
    s.win(S(18,22,35,22),.5,2.2,0.2,3.8,'arch'); s.win(S(35,-20,18,-20),.5,2.2,0.2,3.8,'arch')
    # Stage 6 fix: rounded Mission parapet (segmented arch profile) + auditorium tied to wings
    import math as _m
    for i in range(12):
        v0=-3.6+i*0.6; vc=v0+0.3
        top=9.6+1.9*_m.sqrt(max(0.0,1-(vc/3.6)**2))
        s.box(34.7,35.7,v0,v0+0.62,9.6,top,mat='wall')
    s.box(34.6,35.8,-0.55,0.55,11.35,11.75,mat='trim')
    s.win(S(35.72,5.0,35.72,-5.0),.5,1.1,9.85,10.95,'disc',mat='trim')
    for u in range(-27,16,6):
        s.box(u-.4,u+.4,11.85,12.35,0,10.2,mat='wall'); s.box(u-.4,u+.4,-9.35,-8.85,0,10.2,mat='wall')
    s.band(-30,18,-9,12,10.65,10.85,mat='trim',off=.14)
    s.box(13,18,-9,12,0,9.0,mat='wall'); s.band(13,18,-9,12,9.0,9.35,mat='wall',off=.12)
    for t in (.25,.5,.75): s.win(S(13,12,18,12),t,1.4,4.6,7.6); s.win(S(18,-9,13,-9),t,1.4,4.6,7.6)
    for t in (.2,.45,.7,.9): s.win(S(-30,24,13,24),t,1.4,1.4,4.6); s.win(S(13,24,13,12),t,1.3,1.4,4.6)
    s.band(-30,13,12,24,7.4,7.78,mat='wall',off=.12)
    for t in (.18,.5,.82): s.win(S(35,22,35,-20),t,.8,6.9,7.7,'disc',mat='trim')
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.2m/total 11.5m from nomination form, photo proportion and Overture height 6.586207866668701; see README.',photo_credit="NRHP nomination Text/Photos PDF (cache-nm1)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
