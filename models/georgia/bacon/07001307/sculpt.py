#!/usr/bin/env python3
"""Bacon County School (07001307), 504 N Pierce St., Alma.
Evidence: 1933-34 T-shaped brick Colonial Revival school, five-part plan: central two-story gable main block 3 bays entry portico 3 arched openings concrete keystone surrounds, 3 double doors fanlights, quoins/string courses/dentil cornice; one-story flat-roof classroom wings 3 bays x4 windows quoins; hip-roof end pavilions arched windows concrete keystones; large hip-roof auditorium stem rear arched windows. Photo 1 viewed (long front, central gable, chimney).
MATCH: score90 point-in-footprint margin89.6 area1815.1m2 T/five-part footprint matches. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -99deg, footprint u -44.1..41.5m v -19.2..17.5m.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="07001307"; NAME='Bacon County School'; GERS="72fc4186-0720-4161-ad7a-95bb9d273f9b"
ANG=-99; EAVE=4.4; TOTAL=10.6; W=85.6; D=36.7
U0=-44.14; U1=41.48; V0=-19.20; V1=17.52
WALL=[0.5, 0.28, 0.2, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.86, 0.82, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-82.46243721,31.54504233)
FOOTPRINTS=[
 {'gersId': '72fc4186-0720-4161-ad7a-95bb9d273f9b', 'version': 2, 'outline': [[-82.4624079, 31.5453762], [-82.4624539, 31.5451327], [-82.4626205, 31.5451556], [-82.4626472, 31.5450147], [-82.462519, 31.5449971], [-82.4625265, 31.5449576], [-82.4625003, 31.544954], [-82.4625402, 31.5447433], [-82.4625711, 31.5447475], [-82.4625834, 31.5446825], [-82.4623482, 31.5446503], [-82.4623368, 31.5447107], [-82.4623546, 31.5447131], [-82.4622345, 31.5453486], [-82.462195, 31.5453432], [-82.4621821, 31.5454116], [-82.4624182, 31.545444], [-82.4624304, 31.5453793], [-82.4624079, 31.5453762]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000130000005ffa4d17989d54c04a044fc69d8b3f40171a3ed8989d54c0ed7a0ed18d8b3f40637d03939b9d54c0343b41518f8b3f40816500039c9d54c0d9565815868b3f40d5b14ae9999d54c033ea10ee848b3f4022c2bf089a9d54c0e7b45d57828b3f40f9b8db9a999d54c00bd3f71a828b3f40760536429a9d54c01237024c748b3f40c9a4d0c39a9d54c0e8137992748b3f400aab67f79a9d54c01a34f44f708b3f405397e71c979d54c0b041ba336e8b3f4030ef16ed969d54c001481229728b3f40ee89bf37979d54c0e9335651728b3f404e250340959d54c05deb41f79b8b3f40fb57569a949d54c09318a99c9b8b3f40fc123b64949d54c0eadb3818a08b3f40d0848142989d54c0a7cccd37a28b3f40472bad75989d54c0566a51fa9d8b3f405ffa4d17989d54c04a044fc69d8b3f40",-82.46243721,31.54504233)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: five-part front + auditorium stem
    s.walls(-36,-10,6,15,0,4.4); s.box(-36,-10,6,15,4.4,4.75,mat='roof')
    s.walls(10,35,6,15,0,4.4); s.box(10,35,6,15,4.4,4.75,mat='roof')
    s.walls(-44,-36,4,16,0,5.0); s.roof_hip(-44,-36,4,16,5.0,7.2,3.0,over=0.45)
    s.walls(35,41.5,4,16,0,5.0); s.roof_hip(35,41.5,4,16,5.0,7.2,3.0,over=0.45)
    s.walls(-10,10,2,16,0,8.0); s.roof_gable(-10,10,2,16,8.0,10.6,axis='v',over=0.5)
    s.walls(-9,6,-19,2,0,6.2); s.roof_hip(-9,6,-19,2,6.2,8.6,5.0,over=0.5)
    s.box(-4.5,4.5,15.5,17.6,4.0,4.45,mat='trim')
    for u in (-4.2,-1.4,1.4,4.2): s.column(u,17.2,0.6,4.0,0.26)
    # Stage 2: openings
    F=((-44,15),(41.5,15)); M=((-10,16),(10,16))
    for t in (0.36,0.5,0.64): s.win(M,t,1.6,0.6,3.9,'arch')
    for t in (0.2,0.5,0.8): s.win(M,t,1.15,5.0,7.4)
    for u0 in (-34,-25,-16,12,20,28):
        seg=((u0,15),(u0+7,15))
        for t in (0.14,0.38,0.62,0.86): s.win(seg,t,1.05,1.1,3.6)
    for seg in (((-44,16),(-36,16)),((35,16),(41.5,16))):
        for t in (0.3,0.7): s.win(seg,t,1.25,1.2,3.9,'arch')
    for seg in (((-9,2),(-9,-19)),((6,-19),(6,2))):
        for t in (0.22,0.5,0.78): s.win(seg,t,1.35,1.6,4.9,'arch')
    # Stage 3: string courses/quoins/chimney/steps
    s.band(-36,35,6,15,3.85,4.15,mat='trim',off=0.08); s.band(-10,10,2,16,7.55,8.0,mat='trim',off=0.1)
    for u in (-36,-27,-18,-10,10,18,27,35): s.box(u-0.4,u+0.4,14.8,15.35,0,4.4,mat='trim')
    s.chimney(6,8,9.2,11.4,0.95)
    s.steps(M,0.5,w=5.0,top=0.6,n=3)
    # Stage 5 fix: wing fenestration + portico arches at legible scale, rear rhythm
    for (a,b) in ((-35.5,-10.5),(10.5,34.5)):
        s.box(a,b,14.96,15.04,0.7,3.95,mat='trim')  # continuous classroom window band backing
    for u0 in (-34,-25,-16,12,20,28):
        seg=((u0,15),(u0+7,15))
        for t in (0.14,0.38,0.62,0.86): s.win(seg,t,1.4,0.85,3.8)
    Bk2=((35,6),(-36,6))
    for i in range(18): s.win(Bk2,(i+0.5)/18,1.35,0.85,3.8)  # rear classroom rhythm
    for seg in (((-44,16),(-36,16)),((35,16),(41.5,16))):
        for t in (0.3,0.7): s.win(seg,t,1.6,1.0,4.15,'arch')  # pavilion arched windows
    for t in (0.36,0.5,0.64):
        s.win(M,t,2.1,0.35,4.25,'arch'); s.win(M,t,1.7,0.35,3.55,'door'); s.win(M,t,1.15,3.55,4.2,'disc')  # arches, double doors, fanlights
    s.box(-5.0,5.0,15.4,17.9,4.0,4.6,mat='trim')  # deeper portico entablature
    for u in (-4.2,-1.4,1.4,4.2): s.column(u,17.45,0.6,4.0,0.34)
    s.band(-36,35,6,15,3.8,4.2,mat='trim',off=0.13); s.band(-10,10,2,16,4.3,4.6,mat='trim',off=0.1)  # string courses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 10.6m from nomination form, photo proportion and footprint scale; Overture ML height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
