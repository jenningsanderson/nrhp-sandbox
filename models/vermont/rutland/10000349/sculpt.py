#!/usr/bin/env python3
"""St. Stanislaus Kostka School and Convent House (10000349), West Rutland, Rutland County, VT.
Evidence: 1924 one-story 9x1-bay Neo-Classical brick school, flat roof, 8x2-bay rear ell forming T, brick quoins, marble lintels/sills, centered entrance pavilion up marble steps, high rusticated marble foundation; c.1850 convent house adjacent NE is a separate footprint, not modelled.
Match: Chosen 6c58d347 score 36.8, dist 3.2m, area 300m2; evidence ['dist 3.2m']. Rejected neighbours: 8493b3bf (32, 8m), a8dd20ed (11, 29m).
Footprint problem: matched footprint is the school only; convent house (113 Barnes) separate and not modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 154 deg
(long axis of footprint), front facade on N side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied (pending independent re-judge, no self-score).Stage-5 fix (judge HELD, pending re-judge): Neo-Classical 9-bay front restored: regular tall sash across nine bays with marble lintel strips, centred projecting entrance pavilion with cornice, arched door and marble steps, segmented marble quoins at the front corners, marble water table/belt bands, and the 8x2 rear ell partitioned with its own lower roof so the T-plan reads; glazing darkened (accent was marble-white) and brick darkened against marble trim."""
import math, sys
from pathlib import Path
REF="10000349"; NAME='St. Stanislaus Kostka School and Convent House'; GERS="6c58d347-d915-4332-a6bc-a8bddc8e3f21"
ANG=154; EAVE=5.2; TOTAL=6.0; FRONT="N"
WALL=[0.47, 0.22, 0.16, 1]; ROOF=[0.24, 0.24, 0.26, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-73.05181298333333, 43.59838753333333)
FOOTPRINTS=[{'gersId': '6c58d347-d915-4332-a6bc-a8bddc8e3f21', 'version': 1, 'outline': [[-73.0516874, 43.5983399], [-73.0516353, 43.5984158], [-73.0518823, 43.5985048], [-73.0519833, 43.5983589], [-73.0518693, 43.5983179], [-73.0518203, 43.5983879], [-73.0516874, 43.5983399]]}]
U0,U1,V0,V1=(-11.5, 10.95, -9.2, 8.91)  # footprint bounds in frame (m)
BANDS=[(1.6, 4.2)]; BAYS_FRONT=9; BAYS_SIDE=3; KIND="rect"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000006127abd84e4352c02a32df6696cc45406d3425fe4d4352c0703491e398cc4540716f230a524352c0e03f27ce9bcc45400b5cc3b1534352c0a162410697cc4540a7ca9cd3514352c0428e52ae95cc454036711706514352c03b6986f997cc45406127abd84e4352c02a32df6696cc4540",-73.05181298333333,43.59838753333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    u0,u1,v0,v1=U0+0.12,U1-0.12,V0+0.12,V1-0.12
    uc,vc=(u0+u1)/2,(v0+v1)/2
    # ---- stage 1: footprint lock + massing
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.box(u0-0.15,u1+0.15,v0-0.15,v1+0.15,EAVE,TOTAL,mat='roof')
    s.band(u0,u1,v0,v1,EAVE-0.45,EAVE,mat='trim',off=0.1)


    # porch/veranda massing: 1 level(s), front width fraction 0.22
    for lv in range(1):
        ph=0.35+lv*3.1; pr=min(ph+2.75,EAVE-0.15)
        if FRONT in 'NS':
            pw=(u1-u0)*0.22; pa,pb=uc-pw/2,uc+pw/2; pv=v1 if FRONT=='N' else v0; sgn=1 if FRONT=='N' else -1
            s.box(pa,pb,min(pv,pv+sgn*1.9),max(pv,pv+sgn*1.9),ph-0.35,ph,mat='trim')
            s.box(pa-0.15,pb+0.15,min(pv,pv+sgn*2.05),max(pv,pv+sgn*2.05),pr,pr+0.28,mat='roof')
            for i in range(max(2,int(pw//2.4)+1)):
                s.column(pa+pw*i/max(1,int(pw//2.4)),pv+sgn*1.7,ph,pr,r=0.13)
            s.rail(((pa,pv+sgn*1.8),(pb,pv+sgn*1.8)),ph,ph+0.85,n=max(5,int(pw//0.9)))
        else:
            pw=(v1-v0)*0.22; pa,pb=vc-pw/2,vc+pw/2; pu=u1 if FRONT=='E' else u0; sgn=1 if FRONT=='E' else -1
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
    for h0,h1 in BANDS[1:]: s.band(u0,u1,v0,v1,h0-0.55,h0-0.3,mat='trim',off=0.08)  # belt course
    s.steps(segs[FRONT],0.5,w=2.6,top=0.75,n=4)
    fseg={'N':((u0,v1+0.08),(u1,v1+0.08)),'S':((u0,v0-0.08),(u1,v0-0.08)),'E':((u1+0.08,v0),(u1+0.08,v1)),'W':((u0-0.08,v0),(u0-0.08,v1))}[FRONT]
    # stage-5 fix: 9-bay front, entrance pavilion, quoins, rear-ell T partition
    s.box(uc-2.6,uc+2.6,v1-0.1,v1+1.35,0,EAVE-0.35,mat='wall')  # entrance pavilion
    s.box(uc-2.85,uc+2.85,v1-0.15,v1+1.55,EAVE-0.35,EAVE+0.05,mat='trim')
    s.win(((uc-2.6,v1+1.43),(uc+2.6,v1+1.43)),0.5,1.7,0.35,3.5,'arch')
    s.steps(((uc-2.6,v1+1.35),(uc+2.6,v1+1.35)),0.5,w=3.2,top=0.95,n=5)  # marble steps
    for px in (uc-2.25,uc+2.25): s.column(px,v1+1.15,0.35,EAVE-0.35,r=0.17)
    for i in range(9):
        uu=u0+(u1-u0)*(i+0.5)/9
        if i!=4: s.win(fseg,(i+0.5)/9,1.05,1.55,4.25,'rect')
        s.box(uu-0.72,uu+0.72,v1-0.02,v1+0.15,4.32,4.52,mat='trim')  # marble lintel
    for cx in (u0+0.28,u1-0.28):  # brick quoins, marble blocks
        for k in range(6): s.box(cx-0.3,cx+0.3,v1-0.04,v1+0.14,0.75+k*0.78,1.2+k*0.78,mat='trim')
    s.band(u0,u1,v0,v1,0,1.05,mat='trim',off=0.11)  # rusticated marble foundation
    s.band(u0,u1,v0,v1,4.55,4.8,mat='trim',off=0.1)
    s.box(uc-6.5,uc+6.5,v0-0.05,v0+(v1-v0)*0.42,EAVE-0.75,EAVE-0.35,mat='roof')  # rear ell roof
    s.box(uc-6.65,uc-6.35,v0,v0+(v1-v0)*0.42,0,EAVE-0.35,mat='trim')
    s.box(uc+6.35,uc+6.65,v0,v0+(v1-v0)*0.42,0,EAVE-0.35,mat='trim')
    for i in range(8): s.win(((u0,v0-0.08),(u1,v0-0.08)),(i+0.5)/8,0.95,1.55,4.1,'rect')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2m/total 6.0m from documented stories/roof form in Section 7; Overture height 10.1 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
