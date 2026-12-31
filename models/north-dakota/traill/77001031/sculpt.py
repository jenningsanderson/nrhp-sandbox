#!/usr/bin/env python3
"""Eielson, Carl Ben, House (77001031), 405 8th St., Hatton.
Evidence read/viewed 2026-12-30: White frame 2.5-story house ~50x70ft, hipped roof interrupted by gables with Palladian windows/finials, polygonal turret atop west corner of front porch with flaring domed roof, Doric-column porch with circular north end/conical roof, shingled string course, large chimney. Photos viewed (facade+SW).
Match: confident: point-in-footprint, score 90. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='77001031'; NAME='Eielson, Carl Ben, House'; GERS='06c26d12-53e4-4d51-be08-b6ccdfe2a9cd'
ANG=0; EAVE=7.2; TOTAL=10.6
WALL=[0.93, 0.91, 0.85, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.25, 0.32, 0.38, 1]; TEXTURE='clapboard'
ANCHOR=(-97.4558954, 47.6378194)
FOOTPRINTS=[
 {"gersId": '06c26d12-53e4-4d51-be08-b6ccdfe2a9cd', "version": 2, "outline": [[-97.4557359, 47.6377532], [-97.4557995, 47.6378059], [-97.455791, 47.6378106], [-97.4558371, 47.6378489], [-97.4558456, 47.6378442], [-97.455871, 47.6378652], [-97.4558629, 47.6378753], [-97.4558698, 47.6378909], [-97.4558912, 47.6378987], [-97.4559144, 47.637894], [-97.455926, 47.6378797], [-97.4559191, 47.637864], [-97.4559066, 47.6378594], [-97.4559399, 47.6378412], [-97.4559719, 47.6378433], [-97.4560044, 47.6378255], [-97.4560078, 47.637804], [-97.4559542, 47.6377595], [-97.4559671, 47.6377525], [-97.4559163, 47.6377104], [-97.4559034, 47.6377174], [-97.4558628, 47.6376837], [-97.4557359, 47.6377532]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000170000003d87e8c62a5d58c0ad7598e5a1d147401f82aad12b5d58c011d9ac9fa3d14740eab303ae2b5d58c065051ac7a3d147406c335f6f2c5d58c011a56208a5d14740a20106932c5d58c0be78f5e0a4d14740780c8ffd2c5d58c0d5a01e91a5d147406cbd95db2c5d58c08d36d8e5a5d14740fb8e86f82c5d58c040f5b468a6d1474030a248522d5d58c0995423aaa6d14740a17197b32d5d58c04628b682a6d147405ad93ee42d5d58c02224c10aa6d14740cb074ec72d5d58c0dba50d87a5d14740f541e0922d5d58c01d397760a5d1474042dc8b1e2e5d58c04c05cbc7a4d147404799c3a42e5d58c082bc68d9a4d147404135142d2f5d58c005871744a4d1474023ee563b2f5d58c006a1bc8fa3d14740535e865a2e5d58c04e9b711aa2d1474053a3a1902e5d58c09b38b9dfa1d14740a78d8fbb2d5d58c0d828907ea0d14740a74874852d5d58c08a8b48b9a0d14740a25d2adb2c5d58c09c58969e9fd147403d87e8c62a5d58c0ad7598e5a1d14740',-97.4558954,47.6378194)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.18),X(0.92),Y(0.18),Y(0.88),0,7.2)
    s.roof_hip(X(0.18),X(0.92),Y(0.18),Y(0.88),7.2,10.2,inset=min(WD,DP)*0.22)
    s.walls(X(0.08),X(0.60),Y(0.02),Y(0.20),0,3.4)
    s.roof_shed_v(X(0.08),X(0.60),Y(0.02),Y(0.20),3.4,4.0)
    s.walls(X(0.55),X(0.92),Y(0.02),Y(0.16),0,3.2)
    s.roof_shed_v(X(0.55),X(0.92),Y(0.02),Y(0.16),3.2,3.8)
    s.cyl(X(0.14),Y(0.10),2.3,0,8.4,mat='wall',seg=8)
    s.cone(X(0.14),Y(0.10),2.9,8.4,11.6,seg=8)
    s.cyl(X(0.62),Y(0.06),1.7,0,3.4,mat='wall',seg=10)
    s.cone(X(0.62),Y(0.06),2.1,3.4,5.0,seg=10)

def identity(s):
    s.win(((X(0.92),Y(0.18)),(X(0.18),Y(0.18))),0.125,1.1,1.0,2.9,"rect")
    s.win(((X(0.92),Y(0.18)),(X(0.18),Y(0.18))),0.280,1.15,0.15,2.90,"door")
    s.win(((X(0.92),Y(0.18)),(X(0.18),Y(0.18))),0.625,1.1,1.0,2.9,"rect")
    s.win(((X(0.92),Y(0.18)),(X(0.18),Y(0.18))),0.875,1.1,1.0,2.9,"rect")
    s.win(((X(0.92),Y(0.18)),(X(0.18),Y(0.18))),0.125,1.1,4.1,6.7,"rect")
    s.win(((X(0.92),Y(0.18)),(X(0.18),Y(0.18))),0.375,1.1,4.1,6.7,"rect")
    s.win(((X(0.92),Y(0.18)),(X(0.18),Y(0.18))),0.625,1.1,4.1,6.7,"rect")
    s.win(((X(0.92),Y(0.18)),(X(0.18),Y(0.18))),0.875,1.1,4.1,6.7,"rect")
    s.win(((X(0.18),Y(0.88)),(X(0.18),Y(0.18))),0.167,1.0,1.0,2.9,"rect")
    s.win(((X(0.18),Y(0.88)),(X(0.18),Y(0.18))),0.500,1.0,1.0,2.9,"rect")
    s.win(((X(0.18),Y(0.88)),(X(0.18),Y(0.18))),0.833,1.0,1.0,2.9,"rect")
    s.win(((X(0.18),Y(0.88)),(X(0.18),Y(0.18))),0.167,1.0,4.1,6.7,"rect")
    s.win(((X(0.18),Y(0.88)),(X(0.18),Y(0.18))),0.500,1.0,4.1,6.7,"rect")
    s.win(((X(0.18),Y(0.88)),(X(0.18),Y(0.18))),0.833,1.0,4.1,6.7,"rect")
    s.win(((X(0.92),Y(0.18)),(X(0.92),Y(0.88))),0.167,1.0,1.0,2.9,"rect")
    s.win(((X(0.92),Y(0.18)),(X(0.92),Y(0.88))),0.500,1.0,1.0,2.9,"rect")
    s.win(((X(0.92),Y(0.18)),(X(0.92),Y(0.88))),0.833,1.0,1.0,2.9,"rect")
    s.win(((X(0.92),Y(0.18)),(X(0.92),Y(0.88))),0.167,1.0,4.1,6.7,"rect")
    s.win(((X(0.92),Y(0.18)),(X(0.92),Y(0.88))),0.500,1.0,4.1,6.7,"rect")
    s.win(((X(0.92),Y(0.18)),(X(0.92),Y(0.88))),0.833,1.0,4.1,6.7,"rect")
    s.win(((X(0.18),Y(0.88)),(X(0.92),Y(0.88))),0.125,1.0,1.0,2.9,"rect")
    s.win(((X(0.18),Y(0.88)),(X(0.92),Y(0.88))),0.375,1.0,1.0,2.9,"rect")
    s.win(((X(0.18),Y(0.88)),(X(0.92),Y(0.88))),0.625,1.0,1.0,2.9,"rect")
    s.win(((X(0.18),Y(0.88)),(X(0.92),Y(0.88))),0.875,1.0,1.0,2.9,"rect")
    s.win(((X(0.18),Y(0.88)),(X(0.92),Y(0.88))),0.125,1.0,4.1,6.7,"rect")
    s.win(((X(0.18),Y(0.88)),(X(0.92),Y(0.88))),0.375,1.0,4.1,6.7,"rect")
    s.win(((X(0.18),Y(0.88)),(X(0.92),Y(0.88))),0.625,1.0,4.1,6.7,"rect")
    s.win(((X(0.18),Y(0.88)),(X(0.92),Y(0.88))),0.875,1.0,4.1,6.7,"rect")
    s.dormer(X(0.38),Y(0.30),'S',7.0,w=1.5,h=1.6)
    s.dormer(X(0.72),Y(0.30),'S',7.0,w=1.5,h=1.6)
    s.dormer(X(0.92),Y(0.52),'E',7.0,w=1.4,h=1.5)

def finish(s):
    s.band(X(0.18),X(0.92),Y(0.18),Y(0.88),3.55,3.85,mat='trim',off=0.07)
    s.chimney(X(0.66),Y(0.55),9.2,11.4,0.9)
    s.steps(((X(0.18),Y(0.02)),(X(0.92),Y(0.02))),0.28,w=2.0,top=0.7,n=4)

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    for a,b in ((0.24,0.44),(0.58,0.78)):  # gables interrupting hip, Palladian windows + finials
        s.walls(X(a),X(b),Y(0.16),Y(0.52),6.9,7.2); s.roof_gable(X(a),X(b),Y(0.16),Y(0.52),7.2,10.4,axis='v',over=0.16)
        s.win(((X(a),Y(0.16)),(X(b),Y(0.16))),0.5,1.15,7.3,9.4,'arch')
        s.cyl(X((a+b)/2),Y(0.18),0.09,10.3,11.2,mat='trim',seg=6)
    s.band(X(0.18),X(0.92),Y(0.18),Y(0.88),0,0.55,mat='trim',off=0.07)
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m, total 10.6m from Section 7/photo proportions; Overture height 6.478691101074219.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
