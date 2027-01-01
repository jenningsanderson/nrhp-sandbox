#!/usr/bin/env python3
"""DeLaney Barn (89000010), 200 S. Chambers Rd., Aurora, Colorado.
Evidence: Nomination + Photo 1 viewed: two-story circular former silo/round barn 31ft diameter, white horizontal clapboard, green conical wood-shingle roof spindle+ball cap, SSW doorway small windows.
MATCH: score53 dist7m name margin53; 86m2 vs 31ft circle 70m2 close.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 9.8deg, W=10.5m D=10.4m centred CU=-0.0 CV=0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="89000010"; NAME='DeLaney Barn'; GERS="8220aad3-52f1-4eff-9da2-477719175d85"
ANG=9.8; EAVE=6.4; TOTAL=9.6; W=10.5; D=10.4; CU=-0.0; CV=0.0
WALL=[0.9, 0.88, 0.84, 1]; ROOF=[0.3, 0.42, 0.34, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='wood'
ANCHOR=(-104.80802503333332,39.713307693333334)
FOOTPRINTS=[
 {'gersId': '8220aad3-52f1-4eff-9da2-477719175d85', 'version': 1, 'outline': [[-104.8080458, 39.7132632], [-104.8080333, 39.7132609], [-104.8080205, 39.7132606], [-104.8080078, 39.7132623], [-104.8079959, 39.7132661], [-104.8079853, 39.7132716], [-104.8079765, 39.7132788], [-104.8079697, 39.7132872], [-104.8079654, 39.7132965], [-104.8079636, 39.7133063], [-104.8079646, 39.7133161], [-104.8079682, 39.7133256], [-104.8079743, 39.7133343], [-104.8079826, 39.7133418], [-104.8079927, 39.7133479], [-104.8080043, 39.7133522], [-104.8080168, 39.7133545], [-104.8080296, 39.7133548], [-104.8080422, 39.7133531], [-104.8080541, 39.7133493], [-104.8080647, 39.7133437], [-104.8080736, 39.7133366], [-104.8080804, 39.7133282], [-104.8080847, 39.7133189], [-104.8080864, 39.7133091], [-104.8080855, 39.7132993], [-104.8080819, 39.7132898], [-104.8080758, 39.7132811], [-104.8080675, 39.7132735], [-104.8080573, 39.7132675], [-104.8080458, 39.7132632]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001F000000E42ABB05B7335AC05CB862354CDB43400E654DD1B6335AC0FD8117224CDB4340D87F9D9BB6335AC03E43931F4CDB43406DFA5866B6335AC020FCD52D4CDB434055736F34B6335AC0386CB64D4CDB434085C9F907B6335AC03295D97B4CDB4340F0DB10E3B5335AC00E773FB84CDB43402C6A8BC6B5335AC0E553B6FE4CDB43402C5382B4B5335AC0F6ECB94C4DDB4340F096F5ACB5335AC0F043EF9E4DDB4340D95427B1B5335AC0EA9A24F14DDB434050CD40C0B5335AC025B3D5404EDB43408BA0D6D9B5335AC0BACED0894EDB43402CAFA6FCB5335AC055EFBAC84EDB4340087A0327B6335AC0CC95E6FB4EDB4340C0E1AA57B6335AC0CCC3F81F4FDB434097A7188CB6335AC02BFA43334FDB4340CC8CC8C1B6335AC0E938C8354FDB43406DB2A1F6B6335AC0078085274FDB434085398B28B7335AC0EF0FA5074FDB434055E30055B7335AC06127ABD84EDB4340B430557AB7335AC019051C9D4EDB434078A2DA96B7335AC04328A5564EDB434078B9E3A8B7335AC0318FA1084EDB4340E91505B0B7335AC037386CB64DDB4340CCB73EACB7335AC03EE136644DDB4340553F259DB7335AC002C985144DDB4340196C8F83B7335AC06EAD8ACB4CDB4340795DBF60B7335AC03ECDC98B4CDB4340D232F735B7335AC05CE674594CDB4340E42ABB05B7335AC05CB862354CDB4340",-104.80802503333332,39.713307693333334)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.cyl(CU,CV,min(W,D)/2,0,EAVE)
    s.cone(CU,CV,min(W,D)/2+0.3,EAVE,TOTAL)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=2
    for i,(h0,h1) in enumerate([(0.9, 2.65), (4.2, 5.85)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,0.8,h0,h1,'rect')
            s.win(Bk,t,0.8,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,0.8,h0,h1,'rect')
            s.win(Rt,t,0.8,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.cyl(CU,CV,0.09,9.6,10.5,mat='trim'); s.cyl(CU,CV,0.28,10.2,10.55,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'two-story round barn/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
