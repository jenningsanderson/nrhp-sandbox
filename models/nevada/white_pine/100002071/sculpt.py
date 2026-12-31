#!/usr/bin/env python3
"""Ely City Hall and Fire Station (501 Mill St., Ely).
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache tranche2-1).
1928 Classical Revival 2-story blond-red brick city hall, patterned quoins 1st floor, metal belt bands, projected eave/parapet, 1.5-story garage/fire addition N, 4/1 sash upper, siren NE roof corner.
MATCH: score 134.5 point-in-footprint name Ely City Hall polygon-overlap 0.98. Chosen GERS 3f61f9a7-17be-4bb5-a9d9-a725dfa26346 v1, 390.8 m2,
dist 0.0 m, score 134.5, sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m', 'polygon-overlap 0.98 of footprint', "name-sim 0.60 'Ely City Hall'"].
Anchor = footprint ring vertex-mean (-114.8951023375, 39.2469283375), never NRHP point.
Frame u at 96 deg (footprint long axis), front -v. Heights eave 7.6 /
total 8.2 m from text/photos/Overture height None.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; sign lettering not modelled. Stage-5 fix applied 2026-12-30 per JUDGE.md; pending independent re-judge."""
import math, sys
from pathlib import Path
REF="100002071"; NAME="Ely City Hall and Fire Station"; GERS="3f61f9a7-17be-4bb5-a9d9-a725dfa26346"
ANG=96; EAVE=7.6; TOTAL=8.2
WALL=[0.68, 0.42, 0.30, 1]; ROOF=[0.34, 0.31, 0.28, 1]; ACCENT=[0.24, 0.30, 0.34, 1]; TEXTURE="brick"
ANCHOR=(-114.8951023375, 39.2469283375)
FOOTPRINTS=[
 {'gersId': '3f61f9a7-17be-4bb5-a9d9-a725dfa26346', 'version': 1, 'outline': [[-114.8950306, 39.2470457], [-114.8952115, 39.2470351], [-114.8951973, 39.2469277], [-114.8951755, 39.2469296], [-114.8951582, 39.2467895], [-114.8950052, 39.2468025], [-114.895024, 39.2469477], [-114.8950164, 39.2469489], [-114.8950306, 39.2470457]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000d5fa6c2e48b95cc0080f89319f9f434033e02c254bb95cc067bb9dd89e9f4340ecbd9de94ab95cc0fefcad539b9f43408c2b2e8e4ab95cc00a359e639b9f4340c26f9e454ab95cc083bf5fcc969f4340ffefe3c347b95cc018096d39979f4340a648be1248b95cc045a973fb9b9f43408ed8ddf247b95cc03fa484059c9f4340d5fa6c2e48b95cc0080f89319f9f4340",-114.8951023375,39.2469283375)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def fr(v,u,w,a,b,k='rect',m='accent'): s.win(((30,v),(-30,v)),(30-u)/60,w,a,b,k,m)
    def bk(v,u,w,a,b,k='rect',m='accent'): s.win(((-30,v),(30,v)),(u+30)/60,w,a,b,k,m)
    def lf(u,v,w,a,b,k='rect',m='accent'): s.win(((u,-30),(u,30)),(v+30)/60,w,a,b,k,m)
    def rt(u,v,w,a,b,k='rect',m='accent'): s.win(((u,30),(u,-30)),(30-v)/60,w,a,b,k,m)

    # Stage-5: fire addition moved to north (+u) end inside footprint, unmasking
    # east front; 3 sliding garage doors on addition, original garage in main.
    s.box(-14.65,12.55,-7.45,8.0,0,0.38,mat='trim')  # concrete base band
    s.walls(-14.5,2.0,-7.3,7.85,0.38,7.60)  # 2-story main hall (south)
    s.walls(2.0,12.4,-7.3,7.85,0.38,5.35)  # 1.5-story 1950 fire addition (north)
    s.box(-14.85,2.35,-7.65,8.2,7.60,7.88,mat='roof')  # projected metal eave
    s.band(-14.5,2.0,-7.3,7.85,7.38,7.60,mat='trim',off=0.16)
    s.box(-14.5,2.0,-7.3,7.85,7.88,8.20,mat='roof'); s.box(2.0,12.4,-7.3,7.85,5.35,5.68,mat='roof')
    s.band(-14.5,2.0,-7.3,7.85,3.58,3.84,mat='trim',off=0.09)  # metal belt bands
    s.band(-14.5,2.0,-7.3,7.85,7.02,7.28,mat='trim',off=0.09)
    s.band(2.0,12.4,-7.3,7.85,4.02,4.28,mat='trim',off=0.09)
    for cu in (-14.5,2.0,12.4):  # patterned quoins, 1st floor front corners
        for i in range(6): s.box(cu-0.34,cu+0.34,-7.58,-7.30,0.42+i*0.53,0.82+i*0.53,mat='trim' if i%2 else 'wall')
    for u in (-12.6,-10.1,-7.6,-5.1): fr(-7.32,u,0.95,4.35,6.75); fr(-7.32,u,0.95,1.05,3.15)  # 4/1 sash
    fr(-7.32,-2.4,0.95,4.35,6.75)
    fr(-7.32,-6.35,1.7,0.38,3.05,'door'); s.box(-7.55,-5.15,-7.55,-7.30,3.12,3.52,mat='trim')  # entry entablature
    s.steps(((12,-7.35),(-15,-7.35)),(12+6.35)/27,w=3.0,top=0.55,n=3)
    fr(-7.32,-0.6,3.1,0.38,3.35,'door')  # original 1928 firehouse garage, N of entry
    s.box(-2.5,1.3,-7.55,-7.30,3.42,3.80,mat='trim')
    for u in (4.1,7.2,10.3): fr(-7.32,u,2.65,0.38,3.85,'door')  # 3 sliding garage doors
    s.box(5.4,9.0,-7.55,-7.30,4.35,4.78,mat='trim')  # FIRE DEPARTMENT entablature
    for u in (-11,-7,-3): bk(7.87,u,0.95,4.35,6.75); bk(7.87,u,0.95,1.05,3.15)
    for v in (-4,0,4): lf(-14.52,v,0.95,4.35,6.75); lf(-14.52,v,0.95,1.05,3.15)
    rt(12.42,0,1.1,1.2,3.2); bk(7.87,7.2,1.0,1.4,3.4)
    s.column(11.9,-6.8,5.68,6.25,0.09)  # roof siren, NE corner of addition
    s.cone(11.9,-6.8,0.34,6.25,6.85,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6/total 8.2 m from Section 7/photos; Overture height None. Match: score 134.5 point-in-footprint name Ely City Hall polygon-overlap 0.98",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
