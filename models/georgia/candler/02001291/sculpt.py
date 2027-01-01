#!/usr/bin/env python3
"""Candler County Jail (02001291), 349 N. Rountree St., Metter.
Evidence: 1916 two-story five-bay painted-brick Colonial Revival jail, flat roof, pedimented parapet on east front, single-story shed-roof front porch on four columns on brick piers, 6/6 sash, original front door with transom, north/south five bays, rear three bays + one-story SW addition, three string courses. Photos 1-2 viewed.
MATCH: Chosen score 90 point-in-footprint, dist 0, area 162.3m2, margin 62.9. L-outline = main block less SW notch/addition. Anchor = footprint ring vertex-mean, never NRHP point [-82.06110664299996, 32.401180356000054].
Frame: u at 87.7deg (front-facade direction), v depth; main rect u -4.4..6.8, v -7.1..9.4 m from outline.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="02001291"; NAME='Candler County Jail'; GERS="b056bc1b-fb79-42dd-9af5-6b35b2d214c3"
ANG=87.7; EAVE=7.2; TOTAL=8.85
WALL=[0.86, 0.82, 0.74, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.28, 0.3, 0.32, 1]; TEXTURE="brick"
ANCHOR=(-82.06106635,32.40116445)
FOOTPRINTS=[{'gersId': 'b056bc1b-fb79-42dd-9af5-6b35b2d214c3', 'version': 4, 'outline': [[-82.0610446, 32.4011237], [-82.0609925, 32.4011219], [-82.0609876, 32.4012236], [-82.0611628, 32.4012297], [-82.0611669, 32.401146], [-82.0610437, 32.4011418], [-82.0610446, 32.4011237]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000003c269c27e88354c044937a05583340404833164de78354c0cd1a61f6573340408add8838e78354c01331804b5b334040d66e6017ea8354c08ad7ab7e5b33404041c69228ea8354c0ea758bc0583340401ec8d523e88354c07f07509d583340403c269c27e88354c044937a0558334040",-82.06106635,32.40116445)
T,_th=uv_transform(ANG)
F=((-4.4, -7.1), (6.8, -7.1)); Bk=((6.8, 9.4), (-4.4, 9.4)); Lf=((-4.4, -7.1), (-4.4, 9.4)); Rt=((6.8, 9.4), (6.8, -7.1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-4.4,6.8,-7.1,-2.2,0,EAVE); s.walls(-2.4,6.8,-2.2,9.4,0,EAVE)
    s.box(-4.25,6.65,-6.95,-2.35,EAVE,7.42,mat='roof'); s.box(-2.25,6.65,-2.05,9.25,EAVE,7.42,mat='roof')  # flat roof
    s.walls(-4.4,-2.4,-2.2,3.5,0,3.4); s.roof_shed_u(-4.4,-2.4,-2.2,3.5,3.4,3.9)
    # Stage 2: openings/features
    for t in (0.12,0.31,0.69,0.88): s.win(F,t,1.05,1.15,3.15); s.win(F,t,1.05,4.35,6.35)
    s.win(F,0.5,1.35,0.35,3.25,'door')
    for t in (0.12,0.31,0.5,0.69,0.88): s.win(Lf,t,1.05,1.15,3.15); s.win(Lf,t,1.05,4.35,6.35); s.win(Rt,t,1.05,1.15,3.15); s.win(Rt,t,1.05,4.35,6.35)
    for t in (0.25,0.5,0.75): s.win(Bk,t,1.05,4.35,6.35)
    # Stage 3: materials/refinement
    for h in (3.55,5.0,6.65):  # string courses on actual L-plan walls only (stage-5, no floating rails)
        for seg in (F,Bk,Rt,((-4.4,-7.1),(-4.4,-2.2)),((-4.4,-2.2),(-2.4,-2.2)),((-2.4,-2.2),(-2.4,9.4))):
            s.seg(seg[0],seg[1],h,h+0.20,mat='trim',off=0.035)
    s.box(-4.6,7.0,-9.3,-7.0,3.15,3.42,mat='roof')
    for u in (-3.8,-0.6,2.8,6.1): s.box(u-0.35,u+0.35,-9.15,-8.55,0,0.85,mat='wall'); s.column(u,-8.85,0.85,3.15,0.14)
    s.seg((-4.4,-7.1),(6.8,-7.1),7.42,7.72,mat='wall',off=0.03); s.seg((-4.4,-7.1),(6.8,-7.1),7.72,7.84,mat='trim',off=0.08)
    s.box(-2.3,4.7,-7.42,-7.02,7.42,8.18,mat='wall'); s.roof_gable(-2.3,4.7,-7.42,-7.02,8.18,8.85,axis='v',over=0.06)  # pedimented front parapet
    s.win(F,0.5,1.5,3.28,3.85)  # front transom
    s.steps(F,0.5,w=2.4,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 8.85m from nomination form, photo proportion and footprint height 3.6369996070861816; see README.",photo_credit="NRHP nomination Photos PDF" if "02001291" not in ("80000965","80000984") else "NRHP nomination Text PDF (photos not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
