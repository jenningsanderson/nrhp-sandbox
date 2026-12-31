#!/usr/bin/env python3
"""Railroad Section Foreman's House (99001615), No. 3 Railroad Rd., Valley Park.
Evidence: One-story wood-frame gable-roofed cottage raised 4-5ft on brick piers, hip-roofed addition at south end, shed-roofed screened front porch on east, gray horizontal siding retained in porch, central chimney between front rooms, mostly 6/6 sash, rear porch/cabinet rooms and later rear bay; garage is secondary contributing and excluded. Photos 1-3 exterior viewed.
MATCH: Nearest footprint 22.9m south, score 17.1, on Railroad Rd east of tracks: assumptive nearest<=25m with matching road, flagged. 177.1m2 irregular footprint includes porch/south addition; next candidate 29.3m north is smaller/rectangular and rejected as less consistent with porch+addition plan.
Frame: u width 16m at -90deg, v depth 12m, front facade at +v (unless build() notes otherwise).
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Stage-5 fix round addressing independent-judge largest discrepancy; still HELD pending re-judge."""
import math, sys
from pathlib import Path
REF="99001615"; NAME="Railroad Section Foreman's House"; GERS="f1914029-bc3f-4270-b6f0-b2c660750510"
ANG=-90; EAVE=4.6; TOTAL=7.4; W=16; D=12
WALL=[0.86, 0.63, 0.18, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.34, 0.17, 0.12, 1]; TEXTURE="clapboard"
ANCHOR=(-90.8650058,32.6360649)
FOOTPRINTS=[
 {'gersId': 'f1914029-bc3f-4270-b6f0-b2c660750510', 'version': 4, 'outline': [[-90.8649504, 32.6361536], [-90.8650898, 32.6361275], [-90.8650654, 32.636035], [-90.8650117, 32.636045], [-90.8650015, 32.6360062], [-90.8649158, 32.6360223], [-90.8649504, 32.6361536]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000602aec585bb756c0c89d2d7b6d5140409bc69ba15db756c00a4b3ca06c514040ad79443b5db756c0410e4a9869514040128a085a5cb756c065e42cec695140406c5f402f5cb756c0d086b2a668514040ccb2ccc75ab756c06b03c12d69514040602aec585bb756c0c89d2d7b6d514040",-90.8650058,32.6360649)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5: documented two-tone paint, open brick piers, screened porch, modest rear bay.
    # WALL=golden-yellow upper, ACCENT=dark reddish-brown lower board-and-batten.
    for u in (-6.6,-3.4,-0.2,3.0,4.6,7.6):                   # individual brick piers, no solid skirt
        for v in (-5.6,-0.5,3.0):
            s.box(u-0.24,u+0.24,v-0.24,v+0.24,0,1.35,mat='accent')
    s.box(-W2+1,W2,-D2,D2,1.18,1.38,mat='trim')              # raised floor plate only
    s.walls(-W2+1,W2-3.2,-D2,D2-2.6,1.35,2.9,mat='accent')  # lower walls, dark reddish-brown
    s.walls(-W2+1,W2-3.2,-D2,D2-2.6,2.9,EAVE)                # upper walls, golden-yellow
    s.roof_gable(-W2+1,W2-3.2,-D2,D2-2.6,EAVE,TOTAL,axis='u',over=0.35)
    s.walls(W2-3.2,W2,-D2+0.6,D2-2.2,1.35,2.9,mat='accent')  # south hip addition, two-tone
    s.walls(W2-3.2,W2,-D2+0.6,D2-2.2,2.9,4.15)
    s.roof_hip(W2-3.2,W2,-D2+0.6,D2-2.2,4.15,5.9,1.6,over=0.3)
    Fm=((-W2+1,D2-2.6),(W2-3.2,D2-2.6))
    s.seg((-W2+1,D2-2.52),(W2-3.2,D2-2.52),1.38,3.95,mat='trim')  # gray novelty siding retained in porch (trim proxy)
    for t in (0.22,0.78):
        s.win(Fm,t,1.15,1.5,3.9,'door'); s.win(Fm,t+0.14,0.95,2.0,4.0)
    for seg in (((-W2+1,-D2),(-W2+1,D2-2.6)),((W2,-D2+0.6),(W2,D2-2.2))):
        for t in (0.3,0.7): s.win(seg,t,0.95,2.0,4.0)
    for t in (0.2,0.5,0.8): s.win(((-W2+1,-D2),(W2-3.2,-D2)),t,0.95,2.0,4.0)
    s.box(-W2+1,W2-3.2,D2-2.6,D2,3.95,4.18,mat='roof')       # screened porch shed roof
    for u in (-6.5,-3.5,-0.5,2.5,4.6): s.column(u,D2-0.3,1.35,3.95,0.09)
    for a,b in ((-6.5,-3.5),(-3.5,-0.5),(-0.5,2.5),(2.5,4.6)):  # screen panels between posts
        s.box(a+0.12,b-0.12,D2-0.36,D2-0.24,2.25,3.9,mat='accent')
    s.rail(((-W2+1,D2-0.25),(W2-3.2,D2-0.25)),1.35,2.25,n=13)
    s.box(-7.06,-6.94,D2-2.6,D2-0.3,2.25,3.9,mat='accent')   # side screens
    s.box(4.74,4.86,D2-2.6,D2-0.3,2.25,3.9,mat='accent')
    s.walls(-2.2,0.2,-D2-0.8,-D2,1.35,2.9,mat='accent')      # modest rectangular rear bay
    s.walls(-2.2,0.2,-D2-0.8,-D2,2.9,4.0)
    s.roof_hip(-2.2,0.2,-D2-0.8,-D2,4.0,4.7,0.8,over=0.2)
    s.chimney(-1,0,6.2,7.9,0.62,mat='accent')
    s.steps(Fm,0.22,w=1.7,top=1.35,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.4m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
