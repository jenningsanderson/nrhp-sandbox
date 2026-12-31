#!/usr/bin/env python3
"""Wesleyan Methodist Church (96000387), Weybridge, Addison County, VT.
Evidence: Wesleyan Methodist Church / Weybridge Town Hall 1847: one-story 3x3-bay Greek Revival clapboard gable-front, 16/16 windows, green slate roof (Sec.7).
Evidence: Pediment sunburst tympanum, paneled corner pilasters with palmette appliques, paneled door surround paired doors.
Evidence: Ogee-capped belfry: clapboard box, hexagonal louvered stage, denticulated entablature, weathervane, original bell.
Match: confident by name (named Weybridge Town Hall, score 29.8 weak, 4.1m). Chosen f622cdd6-d197-4279-ab0e-b4055ed0fc01 score 32.3 dist 7.7m.
Footprint problem: weak score but named footprint at point
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 6.5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="96000387"; NAME='Wesleyan Methodist Church'; GERS="f622cdd6-d197-4279-ab0e-b4055ed0fc01"
ANG=6.5; EAVE=5.2; TOTAL=14.6
WALL=[0.92, 0.9, 0.85]; ROOF=[0.32, 0.45, 0.38]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-73.21561427500001, 44.06474885)
FOOTPRINTS=[
 {'gersId': 'f622cdd6-d197-4279-ab0e-b4055ed0fc01', 'version': 2, 'outline': [[-73.2155018, 44.0647069], [-73.2155178, 44.064808], [-73.2157268, 44.0647908], [-73.2157107, 44.0646897], [-73.2155018, 44.0647069]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000aace0fc8ca4d52c0aba9d150480846402dad2b0bcb4d52c07442e8a04b084640bab7c777ce4d52c0748a9f104b0846406d794034ce4d52c0acf188c047084640aace0fc8ca4d52c0aba9d15048084640",-73.21561427500001,44.06474885)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-8.3,8.3,-5.2,5.2,0,5.2)
    s.roof_gable(-8.3,8.3,-5.2,5.2,5.2,8.4,axis='u')
    # stage-2 identity/openings
    W(((-8.3,-5.2),(8.3,-5.2)),[0.167, 0.5, 0.833],1.05,1.5,4.6,'rect')
    W(((8.3,5.2),(-8.3,5.2)),[0.167, 0.5, 0.833],1.05,1.5,4.6,'rect')
    W(((-8.3,5.2),(-8.3,-5.2)),[0.167, 0.5, 0.833],1.05,1.5,4.6,'rect')
    W(((8.3,-5.2),(8.3,5.2)),[0.167, 0.5, 0.833],1.05,1.5,4.6,'rect')
    s.win(((8.3,-5.2),(8.3,5.2)),0.5,1.35,0.2,2.9,'door')
    # stage-5: clapboard box + hexagonal louvered stage + ogee cap
    s.box(5.6,8.0,-1.5,1.5,8.0,10.0,mat='trim'); s.box(5.45,8.15,-1.65,1.65,10.0,10.3,mat='trim')
    s.cyl(6.8,0,1.25,10.3,12.3,mat='trim',seg=6); s.cone(6.8,0,1.3,12.3,13.6,mat='roof',seg=6)
    s.cone(6.8,0,0.55,13.6,14.6,mat='roof',seg=6)
    pass  # stage-5: sunburst tympanum below
    for v in (-4.9,4.9): s.box(8.1,8.6,v-0.3,v+0.3,0,5.2,mat='trim')
    # stage-3 materials/refinement
    s.band(-8.3,8.3,-5.2,5.2,4.75,5.2,mat='trim',off=0.12); s.band(-8.3,8.3,-5.2,5.2,0,0.6,mat='accent',off=0.08)
    def POLY(seg,t,w,pts,mat='accent'): s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,pts,mat,0.10)

    # stage-5 fix: sunburst tympanum, palmette pilasters, paired doors, belfry louvers
    seg=((8.3,-5.2),(8.3,5.2))
    POLY(seg,0.5,4.2,[(-.5,5.55),(.5,5.55),(0,7.9)],'trim')
    POLY(seg,0.5,3.6,[(-.5,5.7),(.5,5.7),(0,7.65)],'accent')
    for dt in (-0.13,-0.065,0.0,0.065,0.13):
        POLY(seg,0.5+dt,0.13,[(-.5,5.7),(.5,5.7),(.5,7.2),(-.5,7.2)],'trim')
    for t in (0.035,0.965):
        for z in (1.6,2.9,4.2): s.win(seg,t,0.55,z,z+0.75,'disc',mat='trim')
    for t in (0.44,0.56): s.win(seg,t,1.05,0.2,2.95,'door')
    POLY(seg,0.5,3.0,[(-.5,0.05),(.5,0.05),(.5,3.25),(-.5,3.25)],'trim')
    for t in (0.44,0.56): s.win(seg,t,0.95,0.25,2.9,'door')
    for bseg in [((6.8,-1.25),(6.8,1.25)),((5.55,0),(8.05,0))]:
        pass
    s.win(((8.05,-1.1),(8.05,1.1)),0.5,0.9,10.65,12.0,'arch')
    s.win(((5.55,-1.1),(5.55,1.1)),0.5,0.9,10.65,12.0,'arch')
    for i in range(9):
        v=-1.44+i*0.36; s.box(8.02,8.2,v,v+0.18,9.72,10.0,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2m/ridge 8.4m/belfry 14.6m; Overture height 10.0m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
