#!/usr/bin/env python3
"""Clarendon House (76000146), Clarendon Springs, Rutland County, VT.
Evidence: Clarendon House hotel: large brick, gable roof, clapboarded gable ends/third story, double rows of dormers (5 east, 3 west), 80x42 ft, 9-bay front/rear, 5-bay sides, center entrances, three-story balustraded veranda across three elevations with Doric columns.
Match: Chosen 1671d2ca score 41.2, dist 28.8m, area 498m2; evidence ['polygon-overlap 1.00']. Rejected neighbours: ceb5bf78 (0, 286m), b599f3ee (0, 253m).
Footprint problem: footprint is main hotel block; demolished north wood wing absent
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 102 deg
(long axis of footprint), front facade on S side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied (pending independent re-judge, no self-score).Stage-5 fix (judge HELD, pending re-judge): Three-story veranda wrapped around three elevations (front plus both side returns, Doric columns and balustrade rails at every level), clapboarded third story/gable ends shown as trim panels, double dormer rows completed (five front, three rear), regular 9-bay front sash behind the veranda with centre entrance, and brick darkened with dark glazing (accent was white) against the trim veranda."""
import math, sys
from pathlib import Path
REF="76000146"; NAME='Clarendon House'; GERS="1671d2ca-c64d-49fc-b387-8a487a470915"
ANG=102; EAVE=9.6; TOTAL=14.8; FRONT="S"
WALL=[0.5, 0.24, 0.17, 1]; ROOF=[0.3, 0.33, 0.38, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-73.0213589, 43.54835535)
FOOTPRINTS=[{'gersId': '1671d2ca-c64d-49fc-b387-8a487a470915', 'version': 1, 'outline': [[-73.0212134, 43.5482521], [-73.0212834, 43.5484921], [-73.0215044, 43.5484591], [-73.0214344, 43.5482181], [-73.0212134, 43.5482521]]}]
U0,U1,V0,V1=(-13.6, 13.66, -9.11, 9.11)  # footprint bounds in frame (m)
BANDS=[(1.0, 3.0), (4.2, 6.2), (7.4, 9.2)]; BAYS_FRONT=9; BAYS_SIDE=5; KIND="rect"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000002acf728f5b4152c04ebbf31f2dc64540a7bc0cb55c4152c0a3ce37fd34c6454016aefd53604152c0c8d864e833c645409ac0632e5f4152c0a249bd022cc645402acf728f5b4152c04ebbf31f2dc64540",-73.0213589,43.54835535)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    u0,u1,v0,v1=U0+0.12,U1-0.12,V0+0.12,V1-0.12
    uc,vc=(u0+u1)/2,(v0+v1)/2
    # ---- stage 1: footprint lock + massing
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.roof_gable(u0,u1,v0,v1,EAVE,TOTAL,axis='u')


    # porch/veranda massing: 3 level(s), front width fraction 1.0
    for lv in range(3):
        ph=0.35+lv*3.1; pr=min(ph+2.75,EAVE-0.15)
        if FRONT in 'NS':
            pw=(u1-u0)*1.0; pa,pb=uc-pw/2,uc+pw/2; pv=v1 if FRONT=='N' else v0; sgn=1 if FRONT=='N' else -1
            s.box(pa,pb,min(pv,pv+sgn*1.9),max(pv,pv+sgn*1.9),ph-0.35,ph,mat='trim')
            s.box(pa-0.15,pb+0.15,min(pv,pv+sgn*2.05),max(pv,pv+sgn*2.05),pr,pr+0.28,mat='roof')
            for i in range(max(2,int(pw//2.4)+1)):
                s.column(pa+pw*i/max(1,int(pw//2.4)),pv+sgn*1.7,ph,pr,r=0.13)
            s.rail(((pa,pv+sgn*1.8),(pb,pv+sgn*1.8)),ph,ph+0.85,n=max(5,int(pw//0.9)))
        else:
            pw=(v1-v0)*1.0; pa,pb=vc-pw/2,vc+pw/2; pu=u1 if FRONT=='E' else u0; sgn=1 if FRONT=='E' else -1
            s.box(min(pu,pu+sgn*1.9),max(pu,pu+sgn*1.9),pa,pb,ph-0.35,ph,mat='trim')
            s.box(min(pu,pu+sgn*2.05),max(pu,pu+sgn*2.05),pa-0.15,pb+0.15,pr,pr+0.28,mat='roof')
            for i in range(max(2,int(pw//2.4)+1)):
                s.column(pu+sgn*1.7,pa+pw*i/max(1,int(pw//2.4)),ph,pr,r=0.13)
            s.rail(((pu+sgn*1.8,pa),(pu+sgn*1.8,pb)),ph,ph+0.85,n=max(5,int(pw//0.9)))
    # ---- stage 2: identity / openings / features
    segs={'N':((u0,v1),(u1,v1)),'S':((u1,v0),(u0,v0)),'E':((u1,v0),(u1,v1)),'W':((u0,v1),(u0,v0))}
    back={'N':'S','S':'N','E':'W','W':'E'}[FRONT]
    side_bays=BAYS_SIDE  # stage-5: documented front/side bay counts (were swapped on E/W fronts)
    front_bays=BAYS_FRONT
    for bi,(h0,h1) in enumerate(BANDS):
        for i in range(front_bays):
            t=(i+0.5)/front_bays
            if bi==0 and front_bays%2==1 and i==front_bays//2:  # single centre door (no twin doors on even-bay fronts)
                s.win(segs[FRONT],t,1.5,0.15,min(h1,2.9),'door')
            else:
                s.win(segs[FRONT],t,0.9,h0,h1,KIND)
        for i in range(front_bays):
            s.win(segs[back],(i+0.5)/front_bays,0.85,h0,h1,KIND)
        for sd in ('E','W') if FRONT in 'NS' else ('N','S'):
            for i in range(side_bays):
                s.win(segs[sd],(i+0.5)/side_bays,0.85,h0,h1,KIND)
    # ---- stage 3: materials / refinement
    s.band(u0,u1,v0,v1,0,0.65,mat='trim',off=0.07)  # foundation/water table
    s.band(u0,u1,v0,v1,EAVE-0.38,EAVE,mat='trim',off=0.1)  # cornice/entablature
    for i in range(5):  # dormers, front + rear slopes
        uu=u0+(u1-u0)*(i+0.5)/5
        if FRONT=='N': s.dormer(uu,v1-0.7,'N',EAVE+0.15,w=1.15,h=1.45)
        elif FRONT=='S': s.dormer(uu,v0+0.7,'S',EAVE+0.15,w=1.15,h=1.45)
        elif FRONT=='E': s.dormer(u1-0.7,vc+(i-(5-1)/2)*2.6,'E',EAVE+0.15,w=1.15,h=1.45)
        else: s.dormer(u0+0.7,vc+(i-(5-1)/2)*2.6,'W',EAVE+0.15,w=1.15,h=1.45)
    s.chimney(u0+(u1-u0)*0.2,v0+(v1-v0)*0.5,TOTAL-1.6,TOTAL+0.55,w=0.85,mat='accent')
    s.chimney(u0+(u1-u0)*0.8,v0+(v1-v0)*0.5,TOTAL-1.6,TOTAL+0.55,w=0.85,mat='accent')
    fseg={'N':((u0,v1+0.08),(u1,v1+0.08)),'S':((u0,v0-0.08),(u1,v0-0.08)),'E':((u1+0.08,v0),(u1+0.08,v1)),'W':((u0-0.08,v0),(u0-0.08,v1))}[FRONT]
    # stage-5 fix: 3-level veranda on three elevations, clapboard third story, dormers
    for lv in range(3):
        ph=0.35+lv*3.1; pr=min(ph+2.75,EAVE-0.15)
        for i in range(10):
            px=u0+(u1-u0)*i/9; s.column(px,v0-1.78,ph,pr,r=0.16)
        s.rail(((u0,v0-1.88),(u1,v0-1.88)),ph,ph+0.85,n=24)
        for sx,sgn in ((u0,-1),(u1,1)):  # side returns
            s.box(min(sx,sx+sgn*1.95),max(sx,sx+sgn*1.95),v0,v1,ph-0.3,ph,mat='trim')
            s.box(min(sx,sx+sgn*2.1),max(sx,sx+sgn*2.1),v0-0.1,v1+0.1,pr,pr+0.26,mat='roof')
            for i in range(6):
                py=v0+(v1-v0)*i/5; s.column(sx+sgn*1.72,py,ph,pr,r=0.16)
            s.rail(((sx+sgn*1.82,v0),(sx+sgn*1.82,v1)),ph,ph+0.85,n=16)
    s.box(u0-0.04,u1+0.04,v0-0.1,v0+0.02,7.15,9.55,mat='trim')  # clapboarded third story, front
    for sx,sgn in ((u0,-1),(u1,1)):
        s.box(min(sx-0.04,sx+sgn*0.1),max(sx-0.04,sx+sgn*0.1),v0,v1,7.15,9.55,mat='trim')
    for i in range(9):
        t=(i+0.5)/9
        for h0,h1 in BANDS:
            if i==4 and h0<2: s.win(fseg,t,1.6,0.2,3.0,'door')
            else: s.win(fseg,t,0.9,h0,h1,'rect')
    for i in range(3): s.dormer(u0+(u1-u0)*(i+0.5)/3,v1-0.7,'N',EAVE+0.15,w=1.15,h=1.45)  # rear dormers
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.6m/total 14.8m from documented stories/roof form in Section 7; Overture height 16.5 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
