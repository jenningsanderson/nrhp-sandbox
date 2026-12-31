#!/usr/bin/env python3
"""East Clarendon Railroad Station (99000262), Clarendon, Rutland County, VT.
Evidence: East Clarendon Railroad Station: one-story 4x1-bay wood-frame, slate hip roof longitudinal ridge, heavy triangular outriggers/deep eaves, clapboard/beadboard walls, 6/9 sash, three-sided agent's office bay east flanked by 1996 hip wings, deck west/north; moved 1953.
Match: Chosen 8539a58e score 36.3, dist 3.7m, area 128m2; evidence ['dist 3.7m']. Rejected neighbours: eab4812b (0, 193m), 790ce044 (0, 282m).
Footprint problem: 1996 wings/deck inside footprint outline
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 90 deg
(long axis of footprint), front facade on S side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings, stage-3 candidate judged HELD; stage-5 fix round applied (pending independent re-judge, no self-score).Stage-5 fix (judge HELD, pending re-judge): Deep eaves built out with a projecting eave slab and heavy triangular outrigger brackets under the eave on all elevations; deck platform with rail along the front and west end, 1996 hip wings partitioned at both ends with lower hip roofs and partition strips, agent's-office bay given side sash, invented chimney removed, and regular narrower 6/9 sash with meeting-rail strips.
"""
import math, sys
from pathlib import Path
REF="99000262"; NAME='East Clarendon Railroad Station'; GERS="8539a58e-ef73-41e2-8621-8ad28a226457"
ANG=90; EAVE=3.8; TOTAL=6.4; FRONT="S"
WALL=[0.9, 0.86, 0.76, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.2, 0.16, 0.14, 1]; TEXTURE="clapboard"  # dark glazing/doors
ANCHOR=(-72.9328903, 43.526250825)
FOOTPRINTS=[{'gersId': '8539a58e-ef73-41e2-8621-8ad28a226457', 'version': 1, 'outline': [[-72.9328393, 43.5261808], [-72.9328393, 43.5263208], [-72.9329413, 43.5263208], [-72.9329413, 43.5261809], [-72.9328393, 43.5261808]]}]
U0,U1,V0,V1=(-7.74, 7.74, -4.12, 4.12)  # footprint bounds in frame (m)
BANDS=[(1.1, 3.1)]; BAYS_FRONT=4; BAYS_SIDE=1; KIND="rect"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000001b7b9ba3b33b52c03de477e459c345401b7b9ba3b33b52c02f9adf7a5ec345409d256d4fb53b52c02f9adf7a5ec345409d256d4fb53b52c0d2a34ee559c345401b7b9ba3b33b52c03de477e459c34540",-72.9328903,43.526250825)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    u0,u1,v0,v1=U0+0.12,U1-0.12,V0+0.12,V1-0.12
    uc,vc=(u0+u1)/2,(v0+v1)/2
    # massing (footprint-rooted)
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.roof_hip(u0,u1,v0,v1,EAVE,TOTAL,inset=min(u1-u0,v1-v0)*0.32)



    # openings / identity features
    segs={'N':((u0,v1),(u1,v1)),'S':((u1,v0),(u0,v0)),'E':((u1,v0),(u1,v1)),'W':((u0,v1),(u0,v0))}
    back={'N':'S','S':'N','E':'W','W':'E'}[FRONT]
    side_bays=BAYS_SIDE  # stage-5: documented front/side bay counts (were swapped on E/W fronts)
    front_bays=BAYS_FRONT
    for bi,(h0,h1) in enumerate(BANDS):
        for i in range(front_bays):
            t=(i+0.5)/front_bays
            if bi==0 and front_bays%2==1 and i==front_bays//2:  # single centre door
                s.win(segs[FRONT],t,1.5,0.15,min(h1,2.9),'door')
            else:
                s.win(segs[FRONT],t,0.9,h0,h1,KIND)
        for i in range(front_bays):
            s.win(segs[back],(i+0.5)/front_bays,0.85,h0,h1,KIND)
        for sd in ('E','W') if FRONT in 'NS' else ('N','S'):
            for i in range(side_bays):
                s.win(segs[sd],(i+0.5)/side_bays,0.85,h0,h1,KIND)
    # projecting bay window on front facade
    if FRONT=='N': s.box(uc-1.5,uc+1.5,v1,v1+0.85,0.4,min(EAVE-0.6,6.2),mat='wall'); s.box(uc-1.65,uc+1.65,v1-0.05,v1+1.0,min(EAVE-0.6,6.2),min(EAVE-0.6,6.2)+0.35,mat='roof'); s.win(((uc-1.5,v1+0.85),(uc+1.5,v1+0.85)),0.5,1.7,1.1,min(EAVE-1.0,5.4),KIND)
    elif FRONT=='S': s.box(uc-1.5,uc+1.5,v0-0.85,v0,0.4,min(EAVE-0.6,6.2),mat='wall'); s.box(uc-1.65,uc+1.65,v0-1.0,v0+0.05,min(EAVE-0.6,6.2),min(EAVE-0.6,6.2)+0.35,mat='roof'); s.win(((uc+1.5,v0-0.85),(uc-1.5,v0-0.85)),0.5,1.7,1.1,min(EAVE-1.0,5.4),KIND)
    elif FRONT=='E': s.box(u1,u1+0.85,vc-1.5,vc+1.5,0.4,min(EAVE-0.6,6.2),mat='wall'); s.box(u1-0.05,u1+1.0,vc-1.65,vc+1.65,min(EAVE-0.6,6.2),min(EAVE-0.6,6.2)+0.35,mat='roof'); s.win(((u1+0.85,vc-1.5),(u1+0.85,vc+1.5)),0.5,1.7,1.1,min(EAVE-1.0,5.4),KIND)
    else: s.box(u0-0.85,u0,vc-1.5,vc+1.5,0.4,min(EAVE-0.6,6.2),mat='wall'); s.box(u0-1.0,u0+0.05,vc-1.65,vc+1.65,min(EAVE-0.6,6.2),min(EAVE-0.6,6.2)+0.35,mat='roof'); s.win(((u0-0.85,vc+1.5),(u0-0.85,vc-1.5)),0.5,1.7,1.1,min(EAVE-1.0,5.4),KIND)
    # materials / refinement
    s.band(u0,u1,v0,v1,0,0.65,mat='accent',off=0.07)  # foundation/water table
    s.band(u0,u1,v0,v1,EAVE-0.38,EAVE,mat='trim',off=0.1)  # cornice/entablature
    s.brackets(((u0,v1),(u1,v1)),EAVE,n=max(4,int((u1-u0)//1.6)))  # eave outriggers/brackets
    s.brackets(((u1,v0),(u0,v0)),EAVE,n=max(4,int((u1-u0)//1.6)))  # no chimney documented (generic stack removed stage-5)

    # stage-5 fix: deep eaves/outriggers, deck, hip-wing partition, bay sash
    for sgn,pv in [(1,v1),(-1,v0)]:  # projecting eave slabs
        s.box(u0-0.85,u1+0.85,min(pv,pv+sgn*0.85),max(pv,pv+sgn*0.85),EAVE-0.08,EAVE+0.22,mat='roof')
    for sgn,pu in [(1,u1),(-1,u0)]:
        s.box(min(pu,pu+sgn*0.85),max(pu,pu+sgn*0.85),v0-0.85,v1+0.85,EAVE-0.08,EAVE+0.22,mat='roof')
    for sd in ('N','S','E','W'): s.brackets(segs[sd],EAVE-0.05,n=10)  # heavy outriggers
    s.box(u0-1.9,u1,v0-2.0,v0,0,0.42,mat='trim')  # deck, front + west
    s.box(u0-1.9,u0,v0,v1,0,0.42,mat='trim')
    s.rail(((u0-1.8,v0-1.9),(u1,v0-1.9)),0.42,1.28,n=14)
    s.rail(((u0-1.8,v0),(u0-1.8,v1)),0.42,1.28,n=7)
    for uu in (uc-4.6,uc+4.6):  # 1996 hip-wing partitions
        s.box(uu-0.13,uu+0.13,v0-0.06,v1+0.06,0,EAVE,mat='trim')
    s.roof_hip(u0,uc-4.6,v0,v1,3.35,5.15,inset=1.9)
    s.roof_hip(uc+4.6,u1,v0,v1,3.35,5.15,inset=1.9)
    for du in (-1.62,1.62):  # agent's-office bay side sash
        s.win(((uc+du,v0-0.85),(uc+du,v0)),0.5,0.7,1.25,2.95,'rect')
    for i in range(4):  # 6/9 meeting-rail strips, front
        uu=u0+(u1-u0)*(i+0.5)/4
        s.box(uu-0.46,uu+0.46,v0-0.14,v0-0.01,2.02,2.18,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.8m/total 6.4m from documented stories/roof form in Section 7; Overture height 6.2 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
