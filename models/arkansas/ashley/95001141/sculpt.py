#!/usr/bin/env python3
"""Fisher, John P., House (95001141), Jct. of AR 278 and Co. Rd. 50, W of Bayou Bartholomew Bridge, Portland.
Evidence: c.1850 Greek Revival two-story I-house, braced cypress frame 42ft sills, brick piers, cypress weatherboard now vinyl siding same width, green composition gable roof, brick chimney centred each gable end. East front two-story projecting-gable porch, four tapered square columns each story separate, stick balustrades, wide entrance double doors/transom/sidelights (now single door), upstairs double porch doors sidelights, boxed cornice pediment flush siding, four-rank symmetrical fenestration taller first story 1/1 (orig 9/9 + 6/6), green shutters first story. Gable ends four windows flanking chimney per floor, rear west single-story enclosed shed. Photo detail porch columns/balustrade viewed. Photos PDF placeholder; plates in Text viewed.
MATCH: score 32.5, dist 7.5m, area 166.6m2, margin 32.5; nearest <=25m, diagonal footprint fits 12.8m I-house + porch/rear shed; assumptive identity_held=true. Frame u along facade SSE, v toward east front. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -80deg from east, v 90deg CCW. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="95001141"; NAME='Fisher, John P., House'; GERS="3006f177-1e50-499c-b540-6cab7fa2f90b"
ANG=-80; EAVE=6.4; TOTAL=9.2
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.22, 0.38, 0.28, 1]; ACCENT=[0.18, 0.32, 0.24, 1]; TEXTURE="wood"
ANCHOR=(-91.53787688,33.23851495)
FOOTPRINTS=[{'gersId': '3006f177-1e50-499c-b540-6cab7fa2f90b', 'version': 4, 'outline': [[-91.5378587, 33.2385505], [-91.5378754, 33.2385852], [-91.5379685, 33.2385538], [-91.5379332, 33.2384805], [-91.5379493, 33.238475], [-91.5379251, 33.2384248], [-91.5378098, 33.2384637], [-91.5378303, 33.2385062], [-91.5378072, 33.238514], [-91.5378295, 33.2385603], [-91.5378587, 33.2385505]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000009f97e5466ce256c0e4f8a1d2889e4040ab14f18c6ce256c0a2a7b7f5899e4040ce716e136ee256c013ab50ee889e4040b05b5f7f6de256c0eb1d6e87869e4040fd99e6c26de256c0f1f44a59869e4040a40c665d6de256c015472fb4849e4040f99dcb796be256c03e6480fa859e40401053c7cf6be256c05672045f879e40406ae3e36e6be256c0afd172a0879e4040bd546ccc6be256c0de4fd724899e40409f97e5466ce256c0e4f8a1d2889e4040",-91.53787688,33.23851495)
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-6.4,6.4,-3.2,2.8,0,EAVE)
    s.roof_gable(-6.4,6.4,-3.2,2.8,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(-6.4,6.4,-5.2,-3.2,0,3.1)  # rear enclosed shed
    s.roof_shed_v(-6.4,6.4,-5.2,-3.2,2.9,3.6,over=0.3)
    s.box(-2.1,2.1,2.8,5.0,3.25,3.5,mat='trim')  # porch deck second story
    s.roof_gable(-2.1,2.1,2.8,5.0,6.55,8.15,axis='v',over=0.35)  # projecting porch gable
def openings(s):
    F=((-6.4,2.8),(6.4,2.8)); Bk=((6.4,-5.2),(-6.4,-5.2)); Lf=((-6.4,-3.2),(-6.4,2.8)); Rt=((6.4,2.8),(6.4,-3.2))
    s.win(F,0.5,1.6,0.3,2.95,'door'); s.win(F,0.5,1.5,3.6,6.05,'door')
    for t in (0.14,0.32,0.68,0.86): s.win(F,t,1.0,0.95,3.0); s.win(F,t,1.0,4.0,5.95)
    for seg in (Lf,Rt):
        for t in (0.28,0.72): s.win(seg,t,0.9,0.95,3.0); s.win(seg,t,0.9,4.0,5.95)
    for t in (0.2,0.4,0.65,0.85): s.win(Bk,t,0.95,0.95,2.7)
    for u in (-1.9,-0.65,0.65,1.9):
        s.box(u-0.14,u+0.14,4.75,5.03,0.3,3.25,mat='trim')
        s.box(u-0.14,u+0.14,4.75,5.03,3.5,6.55,mat='trim')
def refine(s):
    s.rail(((-2.1,5.0),(2.1,5.0)),3.5,4.35,n=9); s.rail(((-2.1,5.0),(-0.8,5.0)),0.35,1.15,n=4); s.rail(((0.8,5.0),(2.1,5.0)),0.35,1.15,n=4)
    s.chimney(-6.55,0,5.5,9.7,0.95); s.chimney(6.55,0,5.5,9.7,0.95)
    s.steps(((-1.2,5.0),(1.2,5.0)),0.5,w=2.0,top=0.35,n=3)
    s.band(-6.4,6.4,-3.2,2.8,6.05,6.4,mat='trim',off=0.08)
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refine(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.2m from nomination form, story count and photo proportion; Overture height 5.714732646942139 not used as eave.",photo_credit="NRHP nomination Text PDF photo plates")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
