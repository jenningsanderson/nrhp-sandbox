#!/usr/bin/env python3
"""Bartlett, George A., House (McQuillan and Booker Sts., Tonopah).
Evidence: 1907 two-and-a-half-story Eastern Shingle Style, sprawling asymmetrical plan, shingled walls, massive stone foundation/piers on sloping site, shingled hipped roof with two large intersecting gabled projections and three smaller gables, entrance under large second-story deck on two stone piers, paired/triplet multipanel casements, broad overhangs, exposed eaves, two large stone chimneys at opposing ends (photo c.1907 viewed).
MATCH: Nearest footprint 19.9 m assumptive, 155 m2; second candidate 20.1 m nearly tied - anchor/match unverified.
Frame u at -39.51 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -9.08..9.13 m, V -4.05..4.13 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003215"; NAME='Bartlett, George A., House'; GERS="0444f31b-0989-46b7-a082-23d69e83ccc5"
ANG=-39.51; EAVE=6.4; TOTAL=10.2
U0,U1,V0,V1=-9.08,9.13,-4.05,4.13
WALL=[0.45, 0.38, 0.32, 1]; ROOF=[0.34, 0.3, 0.27, 1]; ACCENT=[0.55, 0.5, 0.44, 1]; TEXTURE="shingle"
ANCHOR=(-117.230129475, 38.06328875)
FOOTPRINTS=[
 {'gersId': '0444f31b-0989-46b7-a082-23d69e83ccc5', 'version': 1, 'outline': [[-117.2300196, 38.0632651], [-117.2301791, 38.0633711], [-117.2302422, 38.0633134], [-117.230077, 38.0632054], [-117.2300196, 38.0632651]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000019dc20a4b84e5dc035bd1f121908434041ae1e41bb4e5dc07a01518b1c0843402fcac749bc4e5dc004334ba71a084340f4a3e194b94e5dc01ef7521d1708434019dc20a4b84e5dc035bd1f1219084340",-117.230129475,38.06328875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.box(U0,U1,V0,V1,0,0.45,mat='accent')
    s.walls(U0,U1,V0,V1,0.45,6.4)
    s.roof_hip(U0,U1,V0,V1,6.4,9.2,3.48,over=0.45)
    # stage 2: openings / identity features
    W(((U0,V0),(U1,V0)),[0.2, 0.4, 0.6, 0.8],1.0,1.0,2.8); W(((U1,V1),(U0,V1)),[0.2, 0.4, 0.6, 0.8],1.0,1.0,2.8)
    W(((U1,V0),(U1,V1)),[0.25, 0.5, 0.75],1.0,1.0,2.8); W(((U0,V1),(U0,V0)),[0.25, 0.5, 0.75],1.0,1.0,2.8)
    W(((U0,V0),(U1,V0)),[0.2, 0.4, 0.6, 0.8],1.0,3.8,5.8); W(((U1,V1),(U0,V1)),[0.2, 0.4, 0.6, 0.8],1.0,3.8,5.8)
    W(((U1,V0),(U1,V1)),[0.25, 0.5, 0.75],1.0,3.8,5.8); W(((U0,V1),(U0,V0)),[0.25, 0.5, 0.75],1.0,3.8,5.8)
    s.roof_gable(U0+1,U1-2,V0,V1,6.4,9.2,axis='v',over=0.55); s.roof_gable(U0,U1-4,V0+1,V1-1,6.4,8.8,axis='u',over=0.55)
    s.box(U0,U1,V0,V1,0,1.1,mat='accent')  # stone foundation
    s.walls(-3.5,3.5,V0-2.2,V0,3.2,3.55,sides='SEW'); s.column(-3.1,V0-2.0,0,3.2,0.42,mat='accent'); s.column(3.1,V0-2.0,0,3.2,0.42,mat='accent')
    W(((U0,V0),(U1,V0)),[0.5],1.3,0.1,2.7,'door')
    # stage 3: materials / refinement
    s.chimney(U0+1.2,0,7.5,10.2,1.0,mat='accent'); s.chimney(U1-1.2,0,7.5,10.2,1.0,mat='accent')
    s.dormer(-2.5,V0+1.2,'S',7.0,1.4,1.2,depth=1.6); s.dormer(2.5,V1-1.2,'N',7.0,1.4,1.2,depth=1.6)
    s.rail(((-3.5,V0-2.2),(3.5,V0-2.2)),3.55,4.45,n=12)

    # stage 5 fix: asymmetrical intersecting-gable projections, attached deck on
    # two massive stone piers, larger stone chimneys/foundation, paired casements
    s.walls(U0,U0+6.2,V0-0.9,V0+2.4,0.45,6.4,sides='SEW'); s.roof_gable(U0,U0+6.2,V0-0.9,V0+3.4,6.4,9.6,axis='v',over=0.5)
    s.walls(U1-5.0,U1,V0-0.7,V0+2.2,0.45,6.4,sides='SEW'); s.roof_gable(U1-5.0,U1,V0-0.7,V0+3.0,6.4,9.0,axis='v',over=0.5)
    s.roof_gable(U0+6.2,U1-5.0,V0+0.6,V1,6.4,8.9,axis='u',over=0.5)
    for _u,_v in [(U0+3.1,V0-0.9),(U1-2.5,V0-0.7)]:
        s.win(((_u-2.2,_v),(_u+2.2,_v)),0.5,1.7,3.9,5.9,mat='roof'); s.win(((_u-2.2,_v),(_u+2.2,_v)),0.5,1.7,1.1,3.0,mat='roof')
    s.box(-3.6,3.6,V0-2.5,V0,3.12,3.5,mat='trim')
    s.box(-3.7,-2.5,V0-2.6,V0-1.4,0,3.2,mat='accent'); s.box(2.5,3.7,V0-2.6,V0-1.4,0,3.2,mat='accent')
    s.rail(((-3.6,V0-2.5),(3.6,V0-2.5)),3.5,4.4,n=16)
    s.rail(((-3.6,V0-2.5),(-3.6,V0)),3.5,4.4,n=5); s.rail(((3.6,V0-2.5),(3.6,V0)),3.5,4.4,n=5)
    s.win(((U0,V0),(U1,V0)),0.5,1.35,0.05,2.85,'door')
    s.box(U0,U1,V0,V1,0,1.35,mat='accent')
    s.chimney(U0+1.2,0,7.2,10.2,1.45,mat='accent'); s.chimney(U1-1.2,0,7.2,10.2,1.45,mat='accent')
    for _seg in [((U0,V0),(U1,V0)),((U1,V1),(U0,V1))]:
        for _t in [0.2,0.4,0.6,0.8]: s.win(_seg,_t,1.55,3.9,5.85,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2.5 stories on sloping stone base; heights from c.1907 photo proportion, inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
