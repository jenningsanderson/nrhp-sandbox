#!/usr/bin/env python3
"""Lane's Chapel Methodist Church and Cemetery (100012160), 144 Lane's Chapel Road, New London (Eldorado Township).
Evidence: NPS cache-shared files are 1965-byte PNG placeholders (not PDFs); substitute NC HPO nomination MG0569 Section 7 read in full via web, photos captioned but not viewed. Late-19th-c. single-story frame country church 31ft wide x 50ft deep, front-gable 5-V metal roof, shallow boxed eaves, ca.1965 running-bond brick veneer, two double-leaf front entrances near centre of NE facade each with 2 brick steps/granite sill, four 12/12 sash each side, two rear, louvered vents in both gable peaks, brick stove flue near rear on SE side, 14ft interior ceiling. Cemetery/picnic shelter/privies not modelled (matched church only).
MATCH: score 90.0 point-in-footprint dist 0.0m area 170.3m2 sole candidate; footprint 10.4x16.3m vs documented 9.45x15.24m, slightly large (ML footprint), identity strong. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16.3m at 58.6deg, v depth 10.4m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100012160"; NAME="Lane's Chapel Methodist Church and Cemetery"; GERS="3fb0097b-dd11-4320-b91c-114758a33420"
ANG=58.6; EAVE=4.8; TOTAL=7.4; W=16.3; D=10.4
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.62, 0.64, 0.66, 1]; ACCENT=[0.2, 0.22, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-80.1084831, 35.4797825)
FOOTPRINTS=[{'gersId': '3fb0097b-dd11-4320-b91c-114758a33420', 'version': 4, 'outline': [[-80.1083871, 35.4798214], [-80.1084852, 35.4798698], [-80.1085791, 35.4797436], [-80.108481, 35.4796952], [-80.1083871, 35.4798214]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000bb7372d0ef0654c0e175a2c96abd41406786e86bf10654c046aba45f6cbd4140dde1c0f5f20654c08f3b003d68bd414031cf4a5af10654c02b06fea666bd4140bb7372d0ef0654c0e175a2c96abd4140",-80.1084831,35.4797825)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def massing(s):
    s.walls(-W2,W2,-D2,D2,0,EAVE); s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.35)
def openings(s):
    F=((W2,-D2),(W2,D2)); R=((-W2,D2),(-W2,-D2)); S=((W2,-D2),(-W2,-D2)); N=((-W2,D2),(W2,D2))
    for t in (0.36,0.64): s.win(F,t,1.7,0.35,3.1,'door')
    for seg in (S,N):
        for i in range(4): s.win(seg,(i+0.5)/4,1.15,1.25,3.85)
    for t in (0.32,0.68): s.win(R,t,1.15,1.25,3.85)
    s.win(F,0.5,0.8,5.3,6.3); s.win(R,0.5,0.8,5.3,6.3)
def refine(s):
    s.chimney(-W2+1.6,-D2+0.45,3.6,7.0,w=0.65); s.band(-W2,W2,-D2,D2,4.55,4.8,mat='trim',off=0.07); s.box(W2,W2+0.85,-2.4,-0.7,0,0.35,mat='trim'); s.box(W2,W2+0.85,0.7,2.4,0,0.35,mat='trim')
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refine(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.8m ridge 7.4m from 14ft (4.27m) ceiling + front-gable pitch over 9.45m width; no Overture height.',photo_credit="NRHP nomination substitute text (NC HPO/web; NPS PDF placeholder, no photos viewed)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
