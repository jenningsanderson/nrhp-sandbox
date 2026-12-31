#!/usr/bin/env python3
"""Price Tower (74001670), 510 Dewey Ave., Bartlesville.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok3-5 (see README for text-only flags). Price Tower 1953-56 Frank Lloyd Wright: 221ft to spire, cantilever floors from four interior concrete shafts, non-structural screen walls 4-5ft, 20in copper louvers pre-oxidized blue-green shading gold glass, four quadrants, 60-degree parallelogram module, two-story NE wing, 16th floor terraces. Text read; photo page viewed separately in cache.
MATCH: REJECTED cand2 712.6m2 h67 polygon offset north incl wing; chosen cand0 score 31.5 dist 8.5m area 121 parallelogram tower footprint - identity_held/split. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 19.0m, v north depth 13.0m, front generally south (-v) unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="74001670"; NAME="Price Tower"; GERS="c2753fba-c434-484c-8dff-9f966f0bd477"
ANG=0; EAVE=58.0; TOTAL=67.4; W=19.0; D=13.0
WALL=[0.62, 0.66, 0.62, 1]; ROOF=[0.38, 0.55, 0.5, 1]; ACCENT=[0.3, 0.48, 0.44, 1]; TEXTURE="concrete"
ANCHOR=(-95.97622517,36.74768620)
FOOTPRINTS=[
 {'gersId': 'c2753fba-c434-484c-8dff-9f966f0bd477', 'version': 1, 'outline': [[-95.9762041, 36.7476757], [-95.9763749, 36.7477008], [-95.9763841, 36.7476606], [-95.9761509, 36.7476263], [-95.9761298, 36.7477187], [-95.9761829, 36.7477265], [-95.9761706, 36.7477053], [-95.9762041, 36.7476757]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000800000027eec2207afe57c0c8c15bd6b35f4240a80826ed7cfe57c0b598e9a8b45f42406775bc137dfe57c0fec0b057b35f424080dd9f4179fe57c09310f637b25f4240aae91fe978fe57c0c78d113fb55f4240869ad7c779fe57c020ed7f80b55f42404594409479fe57c0df45a9ceb45f424027eec2207afe57c0c8c15bd6b35f4240",-95.97622517,36.74768620)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2,-D2),(-W2,-D2)); Bk=((-W2,D2),(W2,D2)); Lf=((-W2,D2),(-W2,-D2)); Rt=((W2,-D2),(W2,D2))
def build():
    s=UVSculptor(PTS,T,_th)

    s.prism([(-W2,-D2),(W2-3,-D2),(W2,D2),(-W2+3,D2)],0,EAVE,mat='wall',cap='roof')
    s.walls(W2-2,W2+9,D2-2,D2+7,0,7.2); s.box(W2-2.3,W2+9.3,D2-2.3,D2+7.3,7.2,7.7,mat='trim')
    #STAGE2
    for i in range(16):
        h0=3.2+i*3.35
        s.band(-W2+0.6,W2-0.6,-D2+0.6,D2-0.6,h0,h0+1.55,mat='accent',off=0.10)
    s.win(F,0.5,2.4,0.2,3.0,'door')
    for t in (.25,.5,.75): s.win(((W2-2,D2-2),(W2+9,D2-2)),t,1.6,1.0,3.0); s.win(((W2-2,D2-2),(W2+9,D2-2)),t,1.6,4.2,6.4)
    #STAGE3
    for u,v in ((-W2+1,-D2+1),(W2-4,-D2+1),(W2-1,D2-1),(-W2+4,D2-1)):
        s.box(u-0.8,u+0.8,v-0.8,v+0.8,0,60.5,mat='trim')
    s.box(-6,6,-4.5,4.5,58,60.2,mat='wall'); s.cone(0,0,1.1,60.2,TOTAL,mat='accent',seg=8)
    s.box(-8.5,8.5,-6,6,50.5,51.0,mat='trim')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 58.0m/total 67.4m from nomination form, story count and photo proportion; Overture height noted in README where present.",photo_credit="NRHP nomination Photos PDF / Section 7 (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
