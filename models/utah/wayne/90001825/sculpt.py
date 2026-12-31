#!/usr/bin/env python3
"""Hanksville Meetinghouse--School (Sawmill Basin Rd., Hanksville).
Evidence: Hanksville Meetinghouse--School (c.1914), Sawmill Basin Rd, Hanksville. Section 7 + Photos pp.1,3 viewed. One-story rectangular random-ashlar sandstone, stone foundation/lintels/sills, gable roof wood shingles, symmetrical fenestration: double-door main facade centered gable end to street, blank recessed plaque above, 4 evenly spaced 2/2 windows with transoms each side, 2 rear doors, small bell tower/cupola above entrance horizontal siding bell-cast pyramidal roof, scroll-sawn cornice brackets, two later exterior brick chimneys sides.
MATCH: Top candidate score 52.1 (>=34, margin 21.3), name 'Hanksville Historic Meeting Hall' sim 0.65, 4.1m, 119m2 15.4x8.0m E-W rectangle; Hanksville School 94cd947a 1315m2 south rejected by name/size (modern school).
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="90001825"; NAME='Hanksville Meetinghouse--School'; GERS="1ae3f8b1-4a7e-46ea-bf61-b5965980f086"
ANG=0; EAVE=4.4; TOTAL=8.6
WALL=[0.72, 0.6, 0.45, 1]; ROOF=[0.38, 0.32, 0.27, 1]; ACCENT=[0.55, 0.42, 0.3, 1]; TEXTURE="ashlar"
ANCHOR=(-110.71495085, 38.372541033333334)
FOOTPRINTS=[
 {'gersId': '1ae3f8b1-4a7e-46ea-bf61-b5965980f086', 'version': 2, 'outline': [[-110.714892, 38.3725697], [-110.7150674, 38.3725711], [-110.7150683, 38.3725006], [-110.7148929, 38.3724991], [-110.7148925, 38.372536], [-110.714892, 38.3725697]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000030b60cac0ad5bc0827d2a5db02f4340e35b0eaac3ad5bc0a6f7e868b02f434001bad4adc3ad5bc0c55e8319ae2f4340206926cec0ad5bc00c25ee0cae2f4340f7e978ccc0ad5bc0944a7842af2f4340030b60cac0ad5bc0827d2a5db02f4340",-110.71495085,38.372541033333334)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)

    s.box(U0,U1,V0,V1,0,0.5,mat='accent')
    s.walls(U0,U1,V0,V1,0.5,4.4)
    s.roof_gable(U0,U1,V0,V1,4.4,7.2,axis='u',over=0.5)
    # STAGE2
    W((U1,V0),(U1,V1),[0.5],1.7,0.5,3.2,'door')
    for sd in (V0,V1):
        W((U0,sd),(U1,sd),[0.18,0.4,0.62,0.84],0.95,1.5,3.7)
    W((U0,V0),(U0,V1),[0.3,0.7],1.1,0.5,3.0,'door')
    s.box(U1-1.6,U1-0.1,CV-0.75,CV+0.75,6.6,7.7,mat='trim')
    s.pyramid(U1-0.85,CV,1.05,1.05,7.7,8.65)
    # STAGE3
    s.box(U1,U1+0.12,CV-0.7,CV+0.7,3.55,4.05,mat='trim')
    s.brackets(((U1+0.3,V0),(U1+0.3,V1)),4.35,n=7)
    s.chimney(CU,V0-0.35,0.5,6.4,0.8,mat='accent'); s.chimney(CU,V1+0.35,0.5,6.4,0.8,mat='accent')
    s.steps(((U1,V0),(U1,V1)),0.5,w=2.0,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4/ridge 7.2, cupola 8.6m photo; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
