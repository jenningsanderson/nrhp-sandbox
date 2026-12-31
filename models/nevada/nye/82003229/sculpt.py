#!/usr/bin/env python3
"""Dunham, Samuel C., House (Belmont Ave., Tonopah).
Evidence: Single-story frame, irregular asymmetrical plan, envelope ~35x50 ft, Eastern Shingle/Neo-Colonial, shingled skirted walls, major pyramidal roof extending to enclose front veranda on six truncated shingled columns curving at SE corner, offset main facade, multipanel door with top/side lights, west bay window with tripart hipped roof, finials on bay and main roofs, rear hipped roof, massive stone chimney through west eave, enclosed rear west porch, multipane sash (c.1906 photo viewed).
MATCH: REASSIGNED by size/form: top f503da28 18.7x5.1 m sliver and 4503edab 287 m2 rejected; chosen b4eee759 144 m2 irregular, 28.4 m, vs documented 163 m2 envelope - flagged.
Frame u at 166.96 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -7.38..5.45 m, V -6.19..5.98 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003229"; NAME='Dunham, Samuel C., House'; GERS="b4eee759-72cb-47e3-8054-7c12cb0c0b37"
ANG=166.96; EAVE=3.7; TOTAL=6.6
U0,U1,V0,V1=-7.38,5.45,-6.19,5.98
WALL=[0.52, 0.44, 0.36, 1]; ROOF=[0.34, 0.29, 0.25, 1]; ACCENT=[0.58, 0.52, 0.44, 1]; TEXTURE="shingle"
ANCHOR=(-117.224604, 38.066853333333334)
FOOTPRINTS=[
 {'gersId': 'b4eee759-72cb-47e3-8054-7c12cb0c0b37', 'version': 1, 'outline': [[-117.224667, 38.066863], [-117.224626, 38.066855], [-117.224642, 38.066803], [-117.224536, 38.066784], [-117.224503, 38.066894], [-117.22465, 38.066921], [-117.224667, 38.066863]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000635fb2f1604e5dc0fe277ff78e08434034f5ba45604e5dc07b4963b48e084340b7d3d688604e5dc029232e008d08434094313ecc5e4e5dc0b2f2cb608c084340a6b6d4415e4e5dc039268bfb8f084340f8c264aa604e5dc0333509de90084340635fb2f1604e5dc0fe277ff78e084340",-117.224604,38.066853333333334)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.box(U0,U1,V0,V1,0,0.45,mat='accent')
    s.walls(U0,U1,V0,V1,0.45,3.7)
    s.pyramid((U0+U1)/2,(V0-2.0+V1)/2,(U1-U0)/2+0.45,(V1-V0+2.0)/2+0.45,3.7,6.6)  # stage-5: pyramid extends over veranda
    # stage 2: openings / identity features
    W(((U0,V0),(U1,V0)),[0.25, 0.5, 0.75],1.0,1.1,2.8); W(((U1,V1),(U0,V1)),[0.25, 0.5, 0.75],1.0,1.1,2.8)
    W(((U1,V0),(U1,V1)),[0.333, 0.667],1.0,1.1,2.8); W(((U0,V1),(U0,V0)),[0.333, 0.667],1.0,1.1,2.8)
    s.box(U0,U1,V0-2.1,V0,0,0.32,mat='trim')  # stage-5: open veranda deck, no enclosing walls
    W(((U0,V0),(U1,V0)),[0.5],1.25,0.05,2.7,'door')
    s.walls(U0-1.1,U0,V1-4.5,V1-1.5,0.5,3.0,sides='NSW'); s.roof_hip(U0-1.3,U0+0.2,V1-4.7,V1-1.3,3.0,3.9,1.2,over=0.25)  # west bay (face inferred)
    # stage 3: materials / refinement
    s.chimney(U0+0.5,V1-3.0,3.4,6.2,1.05,mat='accent'); s.box(-0.09,0.09,-0.09,0.09,6.2,6.6,mat='accent')  # finial

    # stage 5 fix: six truncated shingled veranda columns, curved SE corner,
    # tripart-hipped west bay, finials, sidelights
    for _u in [U0+0.8,U0+3.3,U0+5.8,U0+8.3]:
        s.column(_u,V0-1.85,0.32,3.55,0.36,mat='wall'); s.box(_u-0.42,_u+0.42,V0-2.27,V0-1.43,3.35,3.6,mat='trim')
    for _u,_v in [(U1-2.2,V0-1.95),(U1-0.75,V0-1.55),(U1-0.25,V0-0.55)]:
        s.column(_u,_v,0.32,3.55,0.36,mat='wall'); s.box(_u-0.42,_u+0.42,_v-0.42,_v+0.42,3.35,3.6,mat='trim')
    s.rail(((U0,V0-2.05),(U1-1.6,V0-2.05)),0.32,1.05,n=18)
    for _t in [0.42,0.58]: s.win(((U0,V0),(U1,V0)),_t,0.5,0.6,2.7,mat='roof')
    s.win(((U0-1.1,V1-4.5),(U0-1.1,V1-1.5)),0.5,1.5,0.9,2.85,mat='roof')
    s.win(((U0-1.1,V1-4.5),(U0,V1-4.5)),0.5,0.75,0.9,2.85,mat='roof')
    s.win(((U0,V1-1.5),(U0-1.1,V1-1.5)),0.5,0.75,0.9,2.85,mat='roof')
    s.cone(U0-0.55,V1-3.0,0.16,3.85,4.35,mat='accent',seg=8)
    s.cone((U0+U1)/2,(V0-2.0+V1)/2,0.20,6.35,6.6,mat='accent',seg=8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One story pyramidal + veranda; heights from c.1906 photo, inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
