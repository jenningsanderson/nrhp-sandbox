#!/usr/bin/env python3
"""Poteau Community Building (88001403), Hill and Hopkins Sts., Poteau.
Evidence read/viewed: Section 7 + photo: 1936-37 two-story essentially rectangular 39x35ft rusticated/coursed native sandstone, intersecting gables/valleys composition shingles, exterior chimneys at either end of front portion, wood sash windows mostly in pairs between concrete sills/lintels, second-level entry by twin parallel steps forming inverted V, lower entry beneath, bottom floor into hillside.
MATCH: score 90 point-in-footprint area 148.2m2 extents 16.1x9.2m vs nomination 11.9x10.7m (rotated/diagonal footprint), margin 75.5. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16.1m at -132.2deg, v depth 9.2m, front facade at -v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="88001403"; NAME='Poteau Community Building'; GERS="4c540ec8-9613-4379-af27-720c4ef3ddf6"
ANG=-132.2; EAVE=6.4; TOTAL=9.2; W=16.1; D=9.2
WALL=[0.62, 0.55, 0.45, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.2, 0.2, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-94.62347428,35.05373368)
FOOTPRINTS=[
 {'gersId': '4c540ec8-9613-4379-af27-720c4ef3ddf6', 'version': 4, 'outline': [[-94.6235518, 35.0537129], [-94.6234762, 35.0536573], [-94.623358, 35.0537648], [-94.6234336, 35.0538205], [-94.6235518, 35.0537129]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002a17cf45e8a757c0c96f7610e08641406635b808e7a757c088580e3ede864140ccecf318e5a757c087d6d4c3e186414090ce0a56e6a757c05cad1397e38641402a17cf45e8a757c0c96f7610e0864140",-94.62347428,35.05373368)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/features (bay rhythm from evidence)
    F=((-W2,-D2),(W2,-D2)); Bk=((W2,D2),(-W2,D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
    for t in (0.2, 0.4, 0.6, 0.8): s.win(F,t,1.05,0.95,3.00,'rect')
    for t in (0.25, 0.5, 0.75): s.win(Lf,t,0.95,0.95,3.00,'rect'); s.win(Rt,t,0.95,0.95,3.00,'rect')
    for t in (0.333, 0.667): s.win(Bk,t,0.95,0.95,3.00,'rect')
    for t in (0.2, 0.4, 0.6, 0.8): s.win(F,t,1.05,4.15,5.95,'rect')
    for t in (0.25, 0.5, 0.75): s.win(Lf,t,0.95,4.15,5.95,'rect'); s.win(Rt,t,0.95,4.15,5.95,'rect')
    for t in (0.333, 0.667): s.win(Bk,t,0.95,4.15,5.95,'rect')
    s.win(F,0.5,1.7,0.2,3.0,'door')  # principal entry
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE-0.12,mat='trim',off=0.08)  # cornice/eave band
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,0,0.45,mat='trim')  # foundation plinth
    s.roof_gable(-3,3,-D2,D2,6.4,8.6,axis='v',over=0.25)  # intersecting cross gable
    for u in (-W2+0.7,W2-0.7): s.chimney(u,-D2+1.2,6.0,9.6,0.9)  # end exterior chimneys
    s.steps(F,0.38,w=1.8,top=2.6,n=6); s.steps(F,0.62,w=1.8,top=2.6,n=6)  # twin inverted-V steps (simplified)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.2m from nomination stories/dimensions + photo proportion; Overture height None noted, not used as total.",photo_credit="NRHP nomination Photos PDF / cited sources in docstring")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
