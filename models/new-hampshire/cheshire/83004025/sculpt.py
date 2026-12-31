#!/usr/bin/env python3
"""Foothill Farm (83004025), Old Troy Rd., Dublin.
Evidence read/viewed: NPS nomination Text (Section 7 inventory form) + Photos PDF, cache-cheshire-4. c.1914 white frame 2.5-story gambrel-roofed Dutch Colonial Revival house, enclosed verandah, balconied dormer above central bay window, 2/2 windows; attached at right angles gambrel barn of similar size/style via short 1.5-story gabled ell with double shed dormer; all white clapboard, broad gambrel ends, two house chimneys. Photo viewed: house left with verandah/bay/balcony dormer, ell centre, gambrel barn right. Gambrel approximated with steep gable + shed dormers (no gambrel primitive).
MATCH: assumptive identity_held: nearest 11.2m, score 28.8, 394.3m2 L-shaped complex outline converges with house+ell+barn at right angles; next candidate 80.5m rejected by distance. GERS a5c5911b-22c6-4f04-8efc-c18794abb9bf v4, score 28.8, dist 11.2m, area 394.3m2, Overture 2026-12-16.0. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 15deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004025"; NAME="Foothill Farm"; GERS="a5c5911b-22c6-4f04-8efc-c18794abb9bf"
ANG=15; EAVE=6.5; TOTAL=9.5
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.32, 0.31, 0.3, 1]; ACCENT=[0.48, 0.27, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-72.1042462875, 42.896561500000004)
FOOTPRINTS=[
 {'gersId': 'a5c5911b-22c6-4f04-8efc-c18794abb9bf', 'version': 4, 'outline': [[-72.1042602, 42.8966552], [-72.1042438, 42.8966113], [-72.1044259, 42.8965747], [-72.1043643, 42.8964102], [-72.1042271, 42.8964378], [-72.1042652, 42.8965395], [-72.1040719, 42.8965783], [-72.1041119, 42.896685], [-72.1042602, 42.8966552]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000009051f932ac0652c0e8e4fb98c5724540e4f32feeab0652c0ae5cb928c4724540be56f8e9ae0652c0e475b3f5c2724540add799e7ad0652c08166c691bd724540d87624a8ab0652c0f8f24c79be7245401907f247ac0652c03e096ccec1724540afbb2f1da90652c0d266e613c3724540f767f5c4a90652c029e8f692c67245409051f932ac0652c0e8e4fb98c5724540",-72.1042462875,42.896561500000004)
T,_th=uv_transform(ANG)

def _gambrel_u(s,u0,u1,v0,v1,wall_top,break_h,ridge,inset):
    # true gambrel, ridge along u: steep lower slopes + shallow upper gable,
    # gambrel-profile end walls (fan triangles)
    s.walls(u0,u1,v0,v1,0,wall_top)
    s.roof_shed_v(u0,u1,v0,v0+inset,wall_top,break_h,over=0.25)
    s.roof_shed_v(u0,u1,v1-inset,v1,break_h,wall_top,over=0.25)
    s.roof_gable(u0,u1,v0+inset,v1-inset,break_h,ridge,axis="u",over=0.15)
    prof=[(v0,wall_top),(v0+inset,break_h),((v0+v1)/2,ridge),(v1-inset,break_h),(v1,wall_top)]
    for u in (u0,u1):
        for i in range(len(prof)-1):
            s.B.g.triangle("wall",P(s.T(u,prof[0][0]),prof[0][1]),
                           P(s.T(u,prof[i][0]),prof[i][1]),P(s.T(u,prof[i+1][0]),prof[i+1][1]))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: true gambrel profiles for house AND barn (steep lower slope,
    # break, shallow upper slope, profiled ends) replacing steep gables.
    _gambrel_u(s,-13.8,-2.0,-13.7,-2.0,4.6,7.5,9.5,2.0)   # house
    s.walls(-13.8,-2.0,-2.0,5.2,0,3.6)  # 1.5-storey ell
    s.roof_gable(-13.8,-2.0,-2.0,5.2,3.6,5.8,axis="v",over=0.3)
    _gambrel_u(s,-2.0,14.2,-1.9,10.4,3.9,6.7,8.6,2.1)     # barn, right angle
    F=((-13.8,-13.7),(-2.0,-13.7)); BF=((-2.0,-1.9),(14.2,-1.9))
    for t in (0.16,0.84): s.win(F,t,1.0,1.0,2.9); s.win(F,t,0.95,3.4,4.5)
    # projecting central bay window, two storeys into gambrel break
    s.walls(-9.0,-6.8,-14.6,-13.7,0,5.6)
    s.roof_hip(-9.0,-6.8,-14.6,-13.7,5.6,6.3,0.6,over=0.18)
    for t in (0.25,0.5,0.75):
        s.win(((-9.0,-14.6),(-6.8,-14.6)),t,0.7,1.0,2.9)
        s.win(((-9.0,-14.6),(-6.8,-14.6)),t,0.7,3.6,5.3)
    s.win(F,0.34,1.05,0.15,2.85,'door')
    for t in (0.18,0.42,0.66): s.win(BF,t,0.95,1.1,2.7)
    s.win(BF,0.88,1.4,0.15,2.9,'door')  # barn door
    for t in (0.35,0.65):
        s.win(((14.2,-1.9),(14.2,10.4)),t,0.95,1.4,3.1)
        s.win(((14.2,-1.9),(14.2,10.4)),t,0.85,4.6,6.2)
    # balconied dormer on house lower gambrel slope above bay
    s.dormer(-7.9,-12.9,'S',5.4,w=1.8,h=1.7,depth=1.7)
    s.box(-8.9,-6.9,-14.75,-14.55,5.15,5.35,mat='trim')
    s.rail(((-8.9,-14.7),(-6.9,-14.7)),5.35,6.05,n=7)
    # enclosed verandah front (glazed strip, not just roof+columns)
    s.walls(-13.8,-9.2,-14.6,-13.7,0,3.1); s.walls(-6.6,-2.0,-14.6,-13.7,0,3.1)
    s.roof_shed_v(-13.9,-1.9,-14.7,-13.6,3.1,3.55,over=0.12)
    for u in (-12.6,-11.2,-5.4,-3.6): s.win(((u-0.5,-14.6),(u+0.5,-14.6)),0.5,0.85,0.9,2.7)
    s.chimney(-11.5,-7.8,8.0,10.3,w=0.85,mat='accent')
    s.chimney(-4.2,-7.8,8.0,10.3,w=0.85,mat='accent')
    s.dormer(-7.9,0.8,'W',3.9,w=2.2,h=1.2,depth=1.6)
    s.band(-13.8,-2.0,-13.7,-2.0,0,0.5,mat='roof',off=0.05)
    s.steps(F,0.34,w=1.9,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"House eave 6.5m/total 9.5m, barn eave 5.0/total 8.5m from 2.5-story forms+photo; Overture height 4.25m rejected as ML underestimate.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
