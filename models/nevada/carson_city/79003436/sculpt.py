#!/usr/bin/env python3
"""Sadler, Gov. Reinhold, House (310 Mountain St., Carson City).
Evidence: Gov. Reinhold Sadler House, 310 Mountain. NPS Text Section 7 + Photos viewed. 1.5-story 17-room frame L, shiplap painted white, two front bays (one beneath front gable off-centre S, one near SE corner) trimmed in black with ornament, wide wood porch across E front 16x35 ft restored with railing/heavy balusters, side porch S enclosed, single brick chimney E-W ridge + two metal, transoms, 1/1 double-hung, moderate gable roof step-down front-to-rear, asbestos over wood shingle, no dormers, boxed cornice/plain frieze. Stable moved to rear family room; garage SW separate, NOT modelled.
MATCH: Assumptive flagged: top score 30.3, dist 9.7 m (<=25 m), margin 11.9, ML-only footprint 314 m2. Accepted.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79003436"; NAME="Sadler, Gov. Reinhold, House"; GERS="70a3cf8d-0dbb-48ac-ae8b-f238742696b3"
ANG=0; EAVE=4.9; TOTAL=7.6
WALL=[0.93, 0.92, 0.89, 1]; ROOF=[0.44, 0.4, 0.36, 1]; ACCENT=[0.16, 0.16, 0.16, 1]; TEXTURE="clapboard"
ANCHOR=(-119.77332178333334,39.16509035)
FOOTPRINTS=[
 {'gersId': '70a3cf8d-0dbb-48ac-ae8b-f238742696b3', 'version': 4, 'outline': [[-119.7732868, 39.1650225], [-119.7732886, 39.1650682], [-119.7732259, 39.1650697], [-119.7732302, 39.1651839], [-119.7734526, 39.1651789], [-119.7734466, 39.1650189], [-119.7732868, 39.1650225]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000006c1beb877df15dc0554d10751f954340a8d7778f7df15dc0074e6cf420954340e43a7c887cf15dc0bf87010121954340e451859a7cf15dc0b229fcbe249543406580553f80f15dc0a0be0a9524954340f40c2b2680f15dc0675cdd561f9543406c1beb877df15dc0554d10751f954340",-119.77332178333334,39.16509035)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # Round 1: footprint lock + massing
    s.box(-9.8,9.8,-9.2,9.2,0,0.6,mat='trim')
    s.walls(-5,5,-8.6,8.6,0.6,4.9)  # main bar, E front at u=5
    s.walls(-9.5,-5,-8.6,1.0,0.6,4.3)  # rear L wing W
    s.roof_gable(-5,5,-7.2,-2.8,4.9,7.8,axis='u',over=0.45)  # off-centre front gable over bay (stage 5)
    s.roof_gable(-5,5,-2.8,8.6,4.9,7.0,axis='v',over=0.45)  # step-down main roof
    s.roof_gable(-9.5,-5,-8.6,1.0,4.3,6.4,axis='u',over=0.45)
    s.walls(5.0,6.6,-6.5,-3.5,0.6,4.4,sides='NES')  # front bay under gable
    s.walls(5.0,6.6,-8.6,-6.8,0.6,4.4,sides='NES')  # SE corner bay
    # Round 2: openings / identity features
    for v in (-5.0,-2.5,0,2.5,5.0): s.column(9.4,v,0.6,3.7,0.16)  # E porch 16x35 ft = 4.9x10.7 m
    s.roof_shed_u(5.0,9.8,-5.6,5.6,4.15,3.78,over=0.25)  # reduced porch roof pitch/depth
    W((5,-8.6),(5,8.6),[0.5],1.5,0.7,3.5,'door'); W((5,-8.6),(5,8.6),[0.18,0.82],1.05,1.3,3.8)
    W((6.6,-6.5),(6.6,-3.5),[0.25,0.5,0.75],0.8,1.2,3.7); W((6.6,-8.6),(6.6,-6.8),[0.5],0.9,1.2,3.7)
    W((-5,-8.6),(5,-8.6),[0.2,0.55,0.85],1.05,1.3,3.8); W((5,8.6),(-5,8.6),[0.2,0.5,0.8],1.05,1.3,3.8)
    W((-9.5,-8.6),(-9.5,1.0),[0.3,0.7],1.0,1.3,3.6)
    s.rail(((9.4,-5.4),(9.4,5.4)),0.6,1.6,n=16)
    s.steps(((9.8,-5.6),(9.8,5.6)),0.5,w=2.6,top=0.6,n=3)
    # Round 3: materials / refinement (candidate, pending judge)
    s.band(-5,5,-8.6,8.6,4.5,4.9,mat='accent',off=0.1)  # black trim
    s.chimney(0,-4.8,6.8,8.4,0.8,mat='accent')
    s.box(5.0,6.7,-6.6,-3.4,4.4,4.65,mat='accent'); s.box(5.0,6.7,-8.7,-6.7,4.4,4.65,mat='accent')
    # Stage 5: black bay trim, heavy balusters, two metal chimneys
    for v0,v1 in ((-6.5,-3.5),(-8.6,-6.8)):
        s.box(6.55,6.72,v0,v1,3.82,4.05,mat='accent'); s.box(6.55,6.72,v0,v1,1.02,1.22,mat='accent')
        for v in (v0,v1): s.box(6.45,6.72,v-0.11,v+0.11,0.6,4.4,mat='accent')
    for i in range(13): s.box(9.32,9.48,-5.0+i*0.83,-4.88+i*0.83,0.6,1.58,mat='trim')  # heavy balusters
    s.cyl(-2,3.5,0.17,6.4,7.9,mat='accent',seg=8); s.cyl(-7,-4,0.17,5.9,7.3,mat='accent',seg=8)  # metal chimneys
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.9 m / ridge 7.6 m 1.5-story photo proportion; Overture 5.03 m ML ~ eave.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
