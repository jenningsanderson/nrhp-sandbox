#!/usr/bin/env python3
"""Sudbury School No. 3 (78000244), Sudbury, Rutland County, VT.
Evidence: Sudbury School No. 3: small 22x30 ft one-story stone, gable front temple facade to VT 30, semi-elliptical brick arch entry with marble keystone, entablature/box cornice, grouped 2/2 side windows, clapboard rear gable, date stone 1829.
Match: Chosen ab484f47 score 18.9, dist 21.1m, area 119m2; evidence ['dist 21.1m']. Rejected neighbours: c21fc064 (0, 241m), 218dcb6d (0, 234m).
Footprint problem: assumptive nearest (21m) at VT30/VT73 junction; size/form match nomination
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg
(long axis of footprint), front facade on E side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings, stage-3 candidate judged HELD; stage-5 fix round applied (pending independent re-judge, no self-score).Stage-5 fix (judge HELD, pending re-judge): Temple front built on the gable end: full entablature/box cornice band, corner pilasters, semi-elliptical arch entry with marble keystone and date-stone panel in the pediment; generic arch windows on all elevations replaced by regular rectangular grouped 2/2 side sash (front 3 bays / side 5 bays after the bay-count fix) and the rear gable shown clapboard (trim) against the stone walls; invented chimney removed.
"""
import math, sys
from pathlib import Path
REF="78000244"; NAME='Sudbury School No. 3'; GERS="ab484f47-a513-4879-ab00-1551945f7bba"
ANG=0; EAVE=3.8; TOTAL=6.6; FRONT="E"
WALL=[0.66, 0.62, 0.56, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.14, 0.17, 0.2, 1]; TEXTURE="stone"  # dark glazing; brick arch in trim/keystone
ANCHOR=(-73.20601590000001, 43.796593400000006)
FOOTPRINTS=[{'gersId': 'ab484f47-a513-4879-ab00-1551945f7bba', 'version': 1, 'outline': [[-73.2059394, 43.7965499], [-73.2059394, 43.7966369], [-73.2060924, 43.7966369], [-73.2060924, 43.7965499], [-73.2059394, 43.7965499]]}]
U0,U1,V0,V1=(-6.15, 6.15, -4.81, 4.81)  # footprint bounds in frame (m)
BANDS=[(1.25, 2.65)]; BAYS_FRONT=3; BAYS_SIDE=5; KIND="rect"  # grouped 2/2 sash; arch only at entry
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000004efd721c2e4d52c0e810dd58f5e545404efd721c2e4d52c0b724ac32f8e54540117d2d9e304d52c0b724ac32f8e54540117d2d9e304d52c0e810dd58f5e545404efd721c2e4d52c0e810dd58f5e54540",-73.20601590000001,43.796593400000006)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    u0,u1,v0,v1=U0+0.12,U1-0.12,V0+0.12,V1-0.12
    uc,vc=(u0+u1)/2,(v0+v1)/2
    # massing (footprint-rooted)
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.roof_gable(u0,u1,v0,v1,EAVE,TOTAL,axis='u')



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
    # materials / refinement
    s.band(u0,u1,v0,v1,0,0.65,mat='trim',off=0.07)  # foundation/water table
    s.band(u0,u1,v0,v1,EAVE-0.38,EAVE,mat='trim',off=0.1)  # cornice/entablature  # no chimney documented (generic stack removed stage-5)

    # stage-5 fix: temple front, semi-elliptical arch entry, clapboard rear gable
    s.band(u0,u1,v0,v1,EAVE-0.55,EAVE-0.12,mat='trim',off=0.16)  # entablature/box cornice
    for vv in (v0+0.35,v1-0.35):  # front corner pilasters (E gable face)
        s.box(u1-0.05,u1+0.2,vv-0.22,vv+0.22,0,EAVE-0.1,mat='trim')
    s.win(segs['E'],0.5,1.85,0.08,3.05,'arch')  # semi-elliptical arch entry
    s.box(u1-0.02,u1+0.22,vc-0.18,vc+0.18,3.05,3.5,mat='trim')  # marble keystone
    s.win(segs['E'],0.5,0.75,4.55,5.35,'rect',mat='trim')  # date stone in pediment
    s.box(u0-0.1,u0+0.02,vc-2.6,vc+2.6,EAVE-0.05,TOTAL-1.15,mat='trim')  # clapboard rear gable
    for sd in ('N','S'):  # grouped side sash rhythm: paired muntin strips
        for i in range(5):
            t=(i+0.5)/5; a,b=segs[sd]
            s.win(segs[sd],t,0.72,1.25,2.65,'rect')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.8m/total 6.6m from documented stories/roof form in Section 7; Overture height 6.7 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
