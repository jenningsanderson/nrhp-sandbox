#!/usr/bin/env python3
"""Nordre Trefoldegheds Menigheds (04000058), 6 mi. W and 3/8 mi. S of jct. of US 81 and Cty Rte. 9, Nash.
Evidence read/viewed 2026-12-30: North Trinity Lutheran 1893 Gothic Revival white clapboard church, E-W linear plan: 12ft-square 2-story steeple entry tower at east with fish-scale-shingled lantern, Gothic louvered openings, six-sided spire with cross; front-gabled nave; dropped front-gabled west wing; concrete foundation; symmetrical Gothic-arch double-hung windows. Section 7 read; Photos PDF fetched.
Match: assumptive: nearest footprint 9.5m score 30.5, linear church plan in outline; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='04000058'; NAME='Nordre Trefoldegheds Menigheds'; GERS='4ae9d944-fbb9-424b-8f3f-d3fb2e628405'
ANG=87.9; EAVE=4.2; TOTAL=7.0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.3, 0.35, 0.4, 1]; TEXTURE='clapboard'
ANCHOR=(-97.55844433333334,48.46568141666666)
FOOTPRINTS=[
 {"gersId": '4ae9d944-fbb9-424b-8f3f-d3fb2e628405', "version": 4, "outline": [[-97.558296, 48.465696], [-97.558357, 48.465696], [-97.558357, 48.465722], [-97.558534, 48.465724], [-97.558534, 48.46571], [-97.558593, 48.46571], [-97.558594, 48.465659], [-97.55853, 48.465658], [-97.55853, 48.465639], [-97.558356, 48.465638], [-97.558355, 48.465663], [-97.558296, 48.465662], [-97.558296, 48.465696]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d000000355f251fbb6358c063f030ed9b3b4840889fff1ebc6358c063f030ed9b3b4840889fff1ebc6358c08c834bc79c3b48400fed6305bf6358c02d7b12d89c3b48400fed6305bf6358c0c8b5a1629c3b484092b1dafcbf6358c0c8b5a1629c3b48407a6f0c01c06358c0460bd0b69a3b48406ff59cf4be6358c0758f6cae9a3b48406ff59cf4be6358c0ff5e0a0f9a3b4840a0e1cd1abc6358c02ee3a6069a3b4840b8239c16bc6358c087fa5dd89a3b4840355f251fbb6358c0b77efacf9a3b4840355f251fbb6358c063f030ed9b3b4840',-97.55844433333334,48.46568141666666)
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
    s.walls(X(0.18),X(0.82),Y(0.18),Y(0.82),0,4.2)
    s.roof_gable(X(0.18),X(0.82),Y(0.18),Y(0.82),4.2,7.0,axis="v")
    s.box(X(0.5)-1.8,X(0.5)+1.8,Y(0.1)-1.8,Y(0.1)+1.8,0,9.2,mat="wall")
    s.walls(X(0.25),X(0.75),Y(0.82),Y(0.98),0,3.4)
    s.roof_gable(X(0.25),X(0.75),Y(0.82),Y(0.98),3.4,5.2,axis="v")

def identity(s):
    s.win(((X(0.82),Y(0.18)),(X(0.82),Y(0.82))),0.125,0.9,1.2,3.4,"gothic")
    s.win(((X(0.18),Y(0.82)),(X(0.18),Y(0.18))),0.125,0.9,1.2,3.4,"gothic")
    s.win(((X(0.82),Y(0.18)),(X(0.82),Y(0.82))),0.375,0.9,1.2,3.4,"gothic")
    s.win(((X(0.18),Y(0.82)),(X(0.18),Y(0.18))),0.375,0.9,1.2,3.4,"gothic")
    s.win(((X(0.82),Y(0.18)),(X(0.82),Y(0.82))),0.625,0.9,1.2,3.4,"gothic")
    s.win(((X(0.18),Y(0.82)),(X(0.18),Y(0.18))),0.625,0.9,1.2,3.4,"gothic")
    s.win(((X(0.82),Y(0.18)),(X(0.82),Y(0.82))),0.875,0.9,1.2,3.4,"gothic")
    s.win(((X(0.18),Y(0.82)),(X(0.18),Y(0.18))),0.875,0.9,1.2,3.4,"gothic")

def finish(s):
    s.box(X(0.5)-1.25,X(0.5)+1.25,Y(0.1)-1.25,Y(0.1)+1.25,9.2,11.0,mat="wall")
    s.cone(X(0.5),Y(0.1),1.55,11.0,15.2,mat="roof",seg=6)
    s.win(((X(0.5)-1.8,Y(0.1)-1.8),(X(0.5)+1.8,Y(0.1)-1.8)),0.5,0.95,5.3,7.8,"gothic")
    s.win(((X(0.5)-1.25,Y(0.1)-1.25),(X(0.5)+1.25,Y(0.1)-1.25)),0.5,0.8,9.45,10.8,"gothic")
    s.win(((X(0.5)+1.25,Y(0.1)-1.25),(X(0.5)+1.25,Y(0.1)+1.25)),0.5,0.8,9.45,10.8,"gothic")
    s.win(((X(0.5)-1.25,Y(0.1)+1.25),(X(0.5)-1.25,Y(0.1)-1.25)),0.5,0.8,9.45,10.8,"gothic")
    s.box(X(0.5)-0.09,X(0.5)+0.09,Y(0.1)-0.09,Y(0.1)+0.09,15.2,16.7,mat="trim")
    s.box(X(0.5)-0.5,X(0.5)+0.5,Y(0.1)-0.09,Y(0.1)+0.09,16.15,16.33,mat="trim")

def stage5(s):
# nave window rhythm reinforced on both long sides
    for t in (0.25,0.5,0.75):
        s.win(((X(0.82),Y(0.18)),(X(0.82),Y(0.82))),t,0.8,1.2,3.4,"gothic")
        s.win(((X(0.18),Y(0.82)),(X(0.18),Y(0.18))),t,0.8,1.2,3.4,"gothic")
    s.band(X(0.5)-1.85,X(0.5)+1.85,Y(0.1)-1.85,Y(0.1)+1.85,8.9,9.25,mat="trim",off=0.05)

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2m, total 7.0m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
