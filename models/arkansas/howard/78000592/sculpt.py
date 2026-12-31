#!/usr/bin/env python3
"""Memphis, Paris, and Gulf Depot (78000592), AR 27, Mineral Springs.
Evidence: 1908 single-story rectangular wood-frame depot; vertical board-and-batten lower half, weatherboard above, gabled roof, brick foundation; east (track) elevation projecting telegrapher's bay + double-wide loading door; west entrance, loading platform, double-wide door; arched louvered attic vents; 9/1 windows. Section 7 read; B&W photo pages in Text PDF viewed (Photos PDF placeholder).
MATCH: score 32.6, dist 7.4 m, area 148.1 m2, margin 11.7 over 357.9 m2 L-shaped neighbour to south (rejected: too large/merged for modest depot); nearest <=25 m on AR 27, assumptive identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 9.5m at -0.9deg, v depth 15.5m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78000592"; NAME="Memphis, Paris, and Gulf Depot"; GERS="9ce6fc3f-ce23-4ac8-80c4-05b05f5d689a"
ANG=-0.9; EAVE=3.6; TOTAL=5.6; W=9.5; D=15.5
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.3, 0.28, 0.25, 1]; TEXTURE="clapboard"
ANCHOR=(-93.9113176,33.87580587)
FOOTPRINTS=[{'gersId': '9ce6fc3f-ce23-4ac8-80c4-05b05f5d689a', 'version': 4, 'outline': [[-93.9113679, 33.8758767], [-93.9113706, 33.8757364], [-93.9112673, 33.8757351], [-93.9112646, 33.8758753], [-93.9113679, 33.8758767]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f34707da537a57c009ea4aba1cf040404c625ae5537a57c059f55e2118f0404083da1434527a57c0ca3a771618f0404029c0c128527a57c0e56f8cae1cf04040f34707da537a57c009ea4aba1cf04040",-93.9113176,33.87580587)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
Nseg=((-W2,D2),(W2,D2)); Sseg=((W2,-D2),(-W2,-D2)); Wseg=((-W2,-D2),(-W2,D2)); Eseg=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.45)
    # Stage 2
    for t in (0.18,0.82): s.win(Eseg,t,0.9,1.2,2.9); s.win(Wseg,t,0.9,1.2,2.9)
    s.win(Eseg,0.5,2.2,0.3,2.9,'door'); s.win(Wseg,0.62,2.2,0.3,2.9,'door'); s.win(Wseg,0.35,1.1,0.3,2.7,'door')
    s.win(Nseg,0.5,0.8,4.1,5.0,'arch'); s.win(Sseg,0.5,0.8,4.1,5.0,'arch')
    # Stage 3
    s.box(W2,W2+1.1,-1.6,1.6,0,3.1,mat='wall'); s.roof_shed_u(W2,W2+1.1,-1.6,1.6,3.1,2.7)  # telegraph bay east
    s.win(((W2+1.1,1.6),(W2+1.1,-1.6)),0.5,1.2,1.2,2.7)
    s.box(-W2-1.6,-W2,-D2+1,D2-1,0,0.55,mat='trim')  # west loading platform
    s.band(-W2,W2,-D2,D2,1.75,1.9,mat='trim',off=0.05)  # board-batten/weatherboard break
    s.box(-W2-0.08,W2+0.08,-D2-0.08,D2+0.08,0,0.35,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.6m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Text PDF photo pages (Photos PDF placeholder)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
