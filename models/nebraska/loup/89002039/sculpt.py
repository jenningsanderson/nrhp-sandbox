#!/usr/bin/env python3
"""Pavillion Hotel (89002039), Main St. Square, Taylor, Nebraska.
Evidence: NPS nomination Section 7 + Photos PDF read/viewed in cache-ne1-1. 1880s two-story frame hotel, full attic under patterned-shingle mansard with pedimented dormers matching second-floor fenestration, 42x55 ft rectangular latitudinal block, widest facade south, enclosed one-story porch (skirt roof) south/west in photo, one-story kitchen wing. Photo 1 (SW view) viewed: south 5 bays, west 4 bays, dormers south/west.
MATCH: Chosen f87f51cc score36.0 dist4.0m area156.8 bbox17.7x13.5m vs nomination 55x42ft (16.8x12.8m); rejected nearer 8965bd73 score36.4 dist3.6 area151.3 bbox13.6x11.1 (too small both dims, west neighbour). No margin on score; identity by dimension convergence, identity_held. Anchor = footprint ring vertex-mean, never NRHP point [-99.37937521699996, 41.771479449000026].
Frame: u east width 16.8m, v north depth 12.8m (angle 0deg).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="89002039"; NAME='Pavillion Hotel'; GERS="f87f51cc-ae71-4e52-8f0e-90227b8b8fc2"
ANG=0; EAVE=6.4; TOTAL=9.85; W=16.8; D=12.8
WALL=[0.86, 0.84, 0.79, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.25, 0.27, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-99.37922944,41.77149305)
FOOTPRINTS=[
 {'gersId': 'f87f51cc-ae71-4e52-8f0e-90227b8b8fc2', 'version': 4, 'outline': [[-99.3791193, 41.7715654], [-99.3792023, 41.7715635], [-99.3792008, 41.7715256], [-99.3793294, 41.7715226], [-99.3793276, 41.7714786], [-99.3793035, 41.7714792], [-99.379302, 41.7714432], [-99.3792484, 41.7714445], [-99.3791868, 41.7714459], [-99.379188, 41.7714767], [-99.3791157, 41.7714784], [-99.3791193, 41.7715654]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c00000013b2987d43d858c0d2dcafa7c2e244405a44b9d944d858c0c6a4bf97c2e244407ea76ed344d858c06d03d259c1e2444053dad1ee46d858c0fc8fa740c1e24440171e45e746d858c02d488ecfbfe2444089f02f8246d858c0aac596d4bfe24440ac53e57b46d858c05d5c99a6bee24440dcc3149b45d858c0ec1681b1bee24440cb44b69844d858c010913fbdbee2444048c2be9d44d858c021109ebfbfe244409c397f6e43d858c003c9e0cdbfe2444013b2987d43d858c0d2dcafa7c2e24440",-99.37922944,41.77149305)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-W2,W2,-D2,D2,0,EAVE)
    # steep patterned-shingle mansard: near-vertical lower frustum (full attic
    # story, Photo 1) + shallow upper hip; stage-5 fix, was a shallow double hip
    _o=[(-W2-0.22,-D2-0.22),(W2+0.22,-D2-0.22),(W2+0.22,D2+0.22),(-W2-0.22,D2+0.22)]
    _i=[(-W2+1.3,-D2+1.3),(W2-1.3,-D2+1.3),(W2-1.3,D2-1.3),(-W2+1.3,D2-1.3)]
    for _k in range(4):
        s.B.roof_quad('roof',(s.T(*_o[_k]),EAVE),(s.T(*_o[(_k+1)%4]),EAVE),
                      (s.T(*_i[(_k+1)%4]),9.3),(s.T(*_i[_k]),9.3))
    s.roof_hip(-W2+1.3,W2-1.3,-D2+1.3,D2-1.3,9.3,TOTAL,3.2,over=0.02)
    s.walls(2.0,8.0,D2,8.0,0,3.1)  # one-story kitchen wing, NE (footprint step)
    s.roof_gable(2.0,8.0,D2,8.0,3.1,4.3,axis='u',over=0.25)
    s.walls(-W2,W2,-D2-1.7,-D2,0,3.0,sides='SEW')  # enclosed porch south
    s.roof_shed_v(-W2,W2,-D2-1.7,-D2,3.0,3.55,over=0.15)
    s.walls(-W2-1.5,-W2,-D2,D2,0,3.0,sides='NSW')  # enclosed porch west
    s.roof_shed_u(-W2-1.5,-W2,-D2,D2,3.0,3.55,over=0.15)

    S=((W2,-D2),(-W2,-D2)); N=((-W2,D2),(W2,D2)); Wf=((-W2,-D2),(-W2,D2)); E=((W2,D2),(W2,-D2))
    SP=((W2,-D2-1.7),(-W2,-D2-1.7)); WP=((-W2-1.5,-D2),(-W2-1.5,D2))
    for t in (0.12,0.31,0.5,0.69,0.88):
        s.win(S,t,0.95,3.9,6.0)
    for t in (0.15,0.38,0.62,0.85):
        s.win(Wf,t,0.95,3.9,6.0); s.win(E,t,0.95,3.9,6.0); s.win(E,t,0.95,0.9,2.7)
    for t in (0.15,0.35,0.55,0.75,0.92):
        s.win(N,t,0.95,3.9,6.0)
    for t in (0.1,0.3,0.7,0.9):
        s.win(SP,t,1.5,0.8,2.6)
    s.win(SP,0.5,1.3,0.15,2.7,'door')
    for t in (0.2,0.5,0.8):
        s.win(WP,t,1.4,0.8,2.6)
    s.win(((2.0,8.0),(8.0,8.0)),0.5,1.0,0.9,2.4)

    # full-length pedimented dormers matching fenestration (Section 7):
    # five south aligned with the five bays, three west, one east, none north
    for u in (-6.38,-3.19,0.0,3.19,6.38):
        s.dormer(u,-D2+0.05,'S',6.4,w=1.25,h=2.35,depth=1.7)
    for v in (-3.4,0.0,3.4):
        s.dormer(-W2+0.05,v,'W',6.4,w=1.25,h=2.35,depth=1.7)
    s.dormer(W2-0.05,0.0,'E',6.4,w=1.25,h=2.35,depth=1.7)
    for t in (0.12,0.31,0.69,0.88):  # ground-floor main wall behind porch
        s.win(S,t,0.95,0.9,2.7)
    for t in (0.15,0.38,0.62,0.85):
        s.win(Wf,t,0.95,0.9,2.7)
    s.band(-W2,W2,-D2,D2,6.15,6.4,mat='trim',off=0.08)
    s.band(-W2,W2,-D2,D2,3.55,3.75,mat='trim',off=0.06)
    # no chimneys: none visible in Photo 1 / documented in Section 7 (stage-5)
    s.steps(SP,0.5,w=2.2,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.85m from nomination form, story count and photo proportion; no Overture height used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
