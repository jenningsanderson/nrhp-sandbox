#!/usr/bin/env python3
"""Taylor County Courthouse (95000719), Main St., Butler.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ga14). 1935 Neoclassical/Colonial Revival, two-story brick, cross plan and cross-gable asphalt roof, identical west/east monumental pedimented porticos with round plain-capital columns and pilasters, quoins, central second-story windows with semi-elliptical fanlights, keystones, limestone pedimented entrances, north/south side wings pedimented with paired pilasters, 6/6 sash with lintels besides arched windows, beltcourses below first-story and above second-story windows, Colonial Revival cupola/clock tower (Photos 1-4 viewed).
MATCH: score 115.0 point-in-footprint + exact name, margin 90 over Butler Post Office; outline is an exact cross (E-W arm 26.0x13.1m, N-S arm 12.2x30.6m) matching cross plan. Identity certain. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -15deg from east, v 90deg CCW; dimensions in metres from footprint outline.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="95000719"; NAME='Taylor County Courthouse'; GERS="dc47b7d5-386a-4bd9-af71-6f6786f05c3d"
ANG=-15; EAVE=7.6; TOTAL=16.2
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.28, 0.28, 0.3, 1]; ACCENT=[0.18, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-84.23739096470588,32.55720324705882)
FOOTPRINTS=[
 {'gersId': 'dc47b7d5-386a-4bd9-af71-6f6786f05c3d', 'version': 4, 'outline': [[-84.2374946, 32.5571675], [-84.2374628, 32.5571603], [-84.2374863, 32.5570879], [-84.23741, 32.5570703], [-84.2373655, 32.5570601], [-84.2373419, 32.557133], [-84.2372793, 32.5571189], [-84.2372627, 32.5571713], [-84.2372429, 32.5572335], [-84.2373037, 32.5572472], [-84.237277, 32.5573242], [-84.2373178, 32.5573342], [-84.2373972, 32.5573537], [-84.2374246, 32.5572745], [-84.2375095, 32.5572937], [-84.2375247, 32.5572458], [-84.2375459, 32.5571791], [-84.2374946, 32.5571675]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001200000081fe8c1c330f55c07172bf435147404010012c97320f55c09590590751474040e0efbcf9320f55c0a8bf03a84e474040936fb6b9310f55c0550960144e474040b7ec10ff300f55c008b4cfbe4d4740401d9e149c300f55c0dd42572250474040236184952f0f55c0e3bd0fac4f474040e243e44f2f0f55c089e29f6351474040532dd8fc2e0f55c0295e656d5347404011aedbfb2f0f55c0cfe451e053474040f4c5de8b2f0f55c07a223e66564740408e70ff36300f55c09ef820ba564740405e8a0684310f55c0fde6b45d574740400411f3f6310f55c0873254c55447404051bf0b5b330f55c028e2636655474040809fcc9a330f55c0ab6a93d45347404021f3b7f3330f55c0e2410ea55147404081fe8c1c330f55c07172bf4351474040",-84.23739096470588,32.55720324705882)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # Stage 1: cross-plan arms, cross gables, portico pediments, cupola massing
    s.walls(-13.4,12.6,-6.3,6.8,0,7.6); s.walls(-5.3,6.9,-14.7,15.9,0,7.6)
    s.roof_gable(-13.4,12.6,-6.3,6.8,7.6,10.2,axis='u',over=0.35)
    s.roof_gable(-5.3,6.9,-14.7,15.9,7.6,10.2,axis='v',over=0.35)
    s.roof_gable(-15.7,-10.6,-4.3,4.8,8.05,10.05,axis='u',over=0.25)  # west pediment, projecting (stage-5)
    s.roof_gable(9.9,14.9,-4.3,4.8,8.05,10.05,axis='u',over=0.25)  # east pediment, projecting (stage-5)
    s.roof_gable(-3.6,5.2,-15.3,-11.8,8.05,9.9,axis='v',over=0.25)  # south wing pediment
    s.roof_gable(-3.6,5.2,12.4,16.5,8.05,9.9,axis='v',over=0.25)  # north wing pediment
    s.box(-1.0,2.4,-1.1,2.3,9.7,12.1,mat='wall'); s.box(-0.6,2.0,-0.7,1.9,12.1,14.5,mat='trim')
    s.pyramid(0.7,0.6,1.7,1.7,14.5,16.2); s.column(0.7,0.6,16.0,16.7,0.06,mat='accent')
    W=((-13.4,-6.3),(-13.4,6.8)); E=((12.6,6.8),(12.6,-6.3))
    for seg in (W,E):
        s.win(seg,0.5,1.7,0.3,3.4,'door'); s.win(seg,0.5,1.5,4.4,7.0,'arch')
        for t in (0.16,0.32,0.68,0.84): s.win(seg,t,1.05,1.2,3.3); s.win(seg,t,1.05,4.6,6.9)
        s.win(seg,0.5,0.8,8.55,9.25,'disc')  # pediment oculus
    N=((-5.3,15.9),(6.9,15.9)); S=((6.9,-14.7),(-5.3,-14.7))
    for seg in (N,S):
        s.win(seg,0.5,1.5,0.3,3.3,'door'); s.win(seg,0.5,1.4,4.5,7.0,'arch')
        for t in (0.18,0.82): s.win(seg,t,1.05,1.2,3.3); s.win(seg,t,1.05,4.6,6.9)
    for seg in (((-13.4,6.8),(-5.3,6.8)),((6.9,6.8),(12.6,6.8)),((12.6,-6.3),(6.9,-6.3)),((-5.3,-6.3),(-13.4,-6.3)),
                ((-5.3,-14.7),(-5.3,-6.3)),((-5.3,6.8),(-5.3,15.9)),((6.9,15.9),(6.9,6.8)),((6.9,-6.3),(6.9,-14.7))):
        for t in (0.28,0.55,0.82): s.win(seg,t,1.0,1.2,3.3); s.win(seg,t,1.0,4.6,6.9)
    # Stage 5 fix: monumental porticos project ~1.8m from facade (Photos 1-3)
    s.box(-15.6,-13.4,-4.3,4.8,0,0.55,mat='trim'); s.box(12.6,14.8,-4.3,4.8,0,0.55,mat='trim')  # porch floors
    for u in (-15.25,14.45):
        s.box(u-0.4,u+0.4,-4.3,4.8,7.65,8.05,mat='trim')  # portico entablature
        s.box(min(u,-13.4) if u<0 else 12.6,max(u,-13.4) if u<0 else 14.8,-4.3,4.8,7.85,8.05,mat='trim')
        for v in (-3.55,-1.2,1.25,3.65): s.column(u,v,0.55,7.65,0.33)
    s.steps(W,0.5,w=3.4,top=0.55,n=3); s.steps(E,0.5,w=3.4,top=0.55,n=3)
    s.band(-13.4,12.6,-6.3,6.8,3.95,4.2,mat='trim',off=0.07); s.band(-5.3,6.9,-14.7,15.9,3.95,4.2,mat='trim',off=0.07)
    s.band(-13.4,12.6,-6.3,6.8,7.05,7.3,mat='trim',off=0.07); s.band(-5.3,6.9,-14.7,15.9,7.05,7.3,mat='trim',off=0.07)
    for u,v in ((-13.4,-6.3),(-13.4,6.8),(12.6,-6.3),(12.6,6.8),(-5.3,-14.7),(6.9,-14.7),(-5.3,15.9),(6.9,15.9)):
        s.box(u-0.32,u+0.32,v-0.32,v+0.32,0,7.6,mat='trim')  # quoin piers
    for seg in (((-0.6,-0.7),(2.0,-0.7)),((2.0,1.9),(-0.6,1.9)),((-0.6,1.9),(-0.6,-0.7)),((2.0,-0.7),(2.0,1.9))):
        s.win(seg,0.5,1.15,12.75,13.9,'disc')  # clock faces
    for u,v in ((-0.6,-0.7),(2.0,-0.7),(-0.6,1.9),(2.0,1.9)): s.column(u,v,12.1,14.5,0.14)  # cupola corner pilasters (stage-5)
    s.band(-0.6,2.0,-0.7,1.9,14.25,14.5,mat='trim',off=0.1)
    s.chimney(4.8,10.5,8.6,10.9,0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 16.2m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
