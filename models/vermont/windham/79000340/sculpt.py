#!/usr/bin/env python3
"""Old Brick Church (79000340), Athens, Windham County, VT.
Evidence: Old Brick Church Athens: 39x58ft 2.5-story, Flemish-bond brick public elevations, clapboard rear painted red, slate gable roof, truncated central tower projecting from 3-bay south front, semi-elliptical arched doorways, 12/12 sash, 6-bay sides.
Match: Chosen fcbd4f5b score 90.0, dist 0.0m, area 212m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: ba7a6034 (0, 292m), 57751842 (0, 289m).
Footprint problem: none; point-in footprint
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 112 deg
(long axis of footprint), front facade on E side. Explicit dimensions
from evidence; stage-5 fix of the independent judge largest discrepancy
(rounds/stage-5.gltf; awaiting independent re-judge, no score claimed)."""
import math, sys
from pathlib import Path
REF="79000340"; NAME='Old Brick Church'; GERS="fcbd4f5b-5dc5-43e2-bdb0-e88c40a6dc1e"
ANG=112; EAVE=7.0; TOTAL=11.4; FRONT="E"
WALL=[0.62, 0.32, 0.24, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.55, 0.22, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-72.5781099, 43.12233880625)
FOOTPRINTS=[{'gersId': 'fcbd4f5b-5dc5-43e2-bdb0-e88c40a6dc1e', 'version': 1, 'outline': [[-72.5780522, 43.1223023], [-72.5780461, 43.1223113], [-72.5780646, 43.1223338], [-72.5780216, 43.1223473], [-72.5780709, 43.1224373], [-72.5780709, 43.1224418], [-72.5780893, 43.1224598], [-72.5782429, 43.1224147], [-72.5781813, 43.1223067], [-72.5781628, 43.1223022], [-72.5781629, 43.1223067], [-72.5781383, 43.1223112], [-72.5781198, 43.1222887], [-72.5781198, 43.1222842], [-72.5781075, 43.1222842], [-72.5781075, 43.1222887], [-72.5780522, 43.1223023]]}]
U0,U1,V0,V1=(-5.67, 11.83, -7.2, 6.88)  # footprint bounds in frame (m)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000110000006098a7cefe2452c0e05c0d9aa78f454024c511b5fe2452c033b78ce5a78f45406cfea902ff2452c003194ba2a88f45406c184f4efe2452c080208a13a98f45403c91161dff2452c0c0a78306ac8f45403c91161dff2452c0e954432cac8f4540b96a436aff2452c0900942c3ac8f45403b2982ee012552c05b86ee48ab8f454029aa23ec002552c0754af6bea78f4540e2708b9e002552c04b9d3699a78f4540acd0f69e002552c0754af6bea78f45402ac4c837002552c09ef7b5e4a78f4540e28a30eaff2452c0ce95f727a78f4540e28a30eaff2452c0a5e83702a78f4540a18499b6ff2452c0a5e83702a78f4540a18499b6ff2452c0ce95f727a78f45406098a7cefe2452c0e05c0d9aa78f4540",-72.5781099,43.12233880625)
T,_th=uv_transform(ANG)
def build():
    s = UVSculptor(PTS, T, _th)
    def blk(a,b,c,d,e,r,roof='gu',mat='wall'):
        s.walls(a,b,c,d,0,e,mat=mat)
        if roof=='gu': s.roof_gable(a,b,c,d,e,r,axis='u',gable=mat)
        elif roof=='gv': s.roof_gable(a,b,c,d,e,r,axis='v',gable=mat)
        elif roof=='hip': s.roof_hip(a,b,c,d,e,r,inset=min(b-a,d-c)*0.32)
        elif roof=='flat': s.box(a,b,c,d,e-0.18,e,mat='roof')
        elif roof=='shedv': s.roof_shed_v(a,b,c,d,e,r)
        s.band(a,b,c,d,0,0.55,mat='accent',off=0.06)
        s.band(a,b,c,d,e-0.32,e,mat='trim',off=0.09)
    def W(seg,n,h0,h1,w=0.95,kind='rect',mat='accent',skip=()):
        for i in range(n):
            if i not in skip: s.win(seg,(i+0.5)/n,w,h0,h1,kind,mat=mat)
    def fN(a,b,v): return ((a,v),(b,v))
    def fS(a,b,v): return ((b,v),(a,v))
    def fE(u,c,d): return ((u,c),(u,d))
    def fW(u,c,d): return ((u,d),(u,c))

    blk(-1.8,11.7,-5.9,5.9,7.0,11.2)                 # nave, 39ft wide
    s.box(11.7,11.88,-5.9,5.9,0,7.0,mat='accent')    # red clapboard rear
    for h0,h1 in ((1.1,3.6),(4.8,6.7)):
        W(fN(-1.8,11.7,5.9),6,h0,h1,1.0,kind='rect',mat='trim')
        W(fS(-1.8,11.7,-5.9),6,h0,h1,1.0,kind='rect',mat='trim')
    W(fE(11.7,-5.9,5.9),3,1.1,3.6,1.0,mat='trim')
    s.walls(-5.6,-1.8,-2.6,2.6,0,11.0)               # truncated projecting tower
    s.band(-5.6,-1.8,-2.6,2.6,10.45,11.0,mat='trim',off=0.16)
    s.box(-5.85,-1.55,-2.85,2.85,11.0,11.4,mat='trim')  # flat truncated cap
    s.win(fW(-5.6,-2.6,2.6),0.5,1.7,0.15,3.6,'arch',mat='trim')   # semi-elliptical doorway
    s.win(fN(-5.6,-1.8,2.6),0.5,1.4,0.15,3.4,'arch',mat='trim')
    s.win(fS(-5.6,-1.8,-2.6),0.5,1.4,0.15,3.4,'arch',mat='trim')
    for seg in (fW(-5.6,-2.6,2.6),fN(-5.6,-1.8,2.6),fS(-5.6,-1.8,-2.6)):
        s.win(seg,0.5,1.0,5.2,7.6,'rect',mat='trim'); s.win(seg,0.5,1.0,8.4,10.2,'arch',mat='trim')
    for v in (-4.6,4.6):                              # 3-bay front flanking tower
        s.win(fW(-1.8,-5.9,5.9),(v+5.9)/11.8,1.05,1.1,3.6,'rect',mat='trim')
        s.win(fW(-1.8,-5.9,5.9),(v+5.9)/11.8,1.05,4.8,6.7,'rect',mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m/total 11.2m from documented stories/roof form in Section 7; Overture height 11.1 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
