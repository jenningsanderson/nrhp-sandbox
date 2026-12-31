#!/usr/bin/env python3
"""West Haven Baptist Church (07000161), West Haven, Rutland County, VT.
Evidence: One-story 3x3-bay clapboard church, slate gable roof, full entablature; two-stage clapboard bell tower over shallow pedimented entrance pavilion on east gable facade; overscale pointed-arch multi-light windows flanking double doors; 34.5x46.5 ft.
Match: Chosen 274cd51c score 90.0, dist 0.0m, area 208m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: e68093fb (21, 19m), f7fbb972 (0, 182m).
Footprint problem: none
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg
(long axis of footprint), front facade on E side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied (pending independent re-judge, no self-score).Stage-5 fix (judge HELD, pending re-judge): Pedimented entrance pavilion built on the east gable facade with double doors, overscale pointed-arch windows flanking the doors and three tall pointed-arch windows on each side elevation, tower given arched belfry openings on all faces with entablature bands and trim corner boards, so the clapboard/slate contrast and church identity read instead of a blank tower solid."""
import math, sys
from pathlib import Path
REF="07000161"; NAME='West Haven Baptist Church'; GERS="274cd51c-051a-437c-882d-592ba6673fcf"
ANG=0; EAVE=4.6; TOTAL=8.2; FRONT="E"
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.28, 0.31, 0.36, 1]; ACCENT=[0.16, 0.22, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-73.3475079, 43.650561800000006)
FOOTPRINTS=[{'gersId': '274cd51c-051a-437c-882d-592ba6673fcf', 'version': 1, 'outline': [[-73.3473964, 43.6505098], [-73.3473964, 43.6506138], [-73.3476194, 43.6506138], [-73.3476194, 43.6505098], [-73.3473964, 43.6505098]]}]
U0,U1,V0,V1=(-8.98, 8.98, -5.75, 5.75)  # footprint bounds in frame (m)
BANDS=[(1.1, 3.9)]; BAYS_FRONT=3; BAYS_SIDE=3; KIND="gothic"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000e12f1cbe3b5652c01f5db6e743d34540e12f1cbe3b5652c0c4a9205047d34540219d70653f5652c0c4a9205047d34540219d70653f5652c01f5db6e743d34540e12f1cbe3b5652c01f5db6e743d34540",-73.3475079,43.650561800000006)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    u0,u1,v0,v1=U0+0.12,U1-0.12,V0+0.12,V1-0.12
    uc,vc=(u0+u1)/2,(v0+v1)/2
    # ---- stage 1: footprint lock + massing
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.roof_gable(u0,u1,v0,v1,EAVE,TOTAL,axis='u')
    # tower massing (stage 1) + belfry openings (stage 2 in final)
    tu,tv=u0+(u1-u0)*0.92,v0+(v1-v0)*0.5
    s.walls(tu-1.6,tu+1.6,tv-1.6,tv+1.6,0,10.2)
    s.band(tu-1.6,tu+1.6,tv-1.6,tv+1.6,9.7,10.2,mat='trim',off=0.1)
    s.pyramid(tu,tv,1.9500000000000002,1.9500000000000002,10.2,13.5)
    s.win(((tu-1.6,tv+1.6),(tu+1.6,tv+1.6)),0.5,1.1,7.6,9.5,'arch')
    s.win(((tu+1.6,tv-1.6),(tu+1.6,tv+1.6)),0.5,1.1,7.6,9.5,'arch')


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
    s.steps(segs[FRONT],0.5,w=2.6,top=0.75,n=4)
    fseg={'N':((u0,v1+0.08),(u1,v1+0.08)),'S':((u0,v0-0.08),(u1,v0-0.08)),'E':((u1+0.08,v0),(u1+0.08,v1)),'W':((u0-0.08,v0),(u0-0.08,v1))}[FRONT]
    # stage-5 fix: pedimented pavilion, double doors, overscale Gothic windows
    s.box(u1-0.1,u1+1.5,vc-2.1,vc+2.1,0,3.9,mat='wall')  # entrance pavilion
    s.roof_gable(u1-0.3,u1+1.7,vc-2.35,vc+2.35,3.9,5.5,axis='u',gable='trim')
    s.box(u1+1.42,u1+1.58,vc-2.2,vc+2.2,3.62,3.92,mat='trim')  # pediment entablature
    for dv in (-0.62,0.62):
        s.win(((u1+1.58,vc-2.1),(u1+1.58,vc+2.1)),0.5+dv/4.2,1.05,0.15,2.9,'door')
    for dv in (-3.6,3.6):  # overscale pointed-arch windows flanking doors (east face)
        s.win(((u1+0.08,v0),(u1+0.08,v1)),(vc+dv-v0)/(v1-v0),1.25,0.9,4.25,'gothic')
    for sg in (((u0,v1+0.08),(u1,v1+0.08)),((u0,v0-0.08),(u1,v0-0.08))):
        for i in range(3): s.win(sg,(i+0.5)/3,1.15,0.95,4.2,'gothic')
    tu,tv=u0+(u1-u0)*0.92,vc  # tower: belfry arches all faces + corner boards
    for sg in (((tu-1.68,tv+1.68),(tu+1.68,tv+1.68)),((tu-1.68,tv-1.68),(tu+1.68,tv-1.68)),
               ((tu+1.68,tv-1.68),(tu+1.68,tv+1.68)),((tu-1.68,tv-1.68),(tu-1.68,tv+1.68))):
        s.win(sg,0.5,1.15,7.5,9.55,'arch')
    s.band(tu-1.6,tu+1.6,tv-1.6,tv+1.6,6.9,7.25,mat='trim',off=0.12)
    for du in (-1.62,1.62):
        for dv in (-1.62,1.62): s.box(tu+du-0.11,tu+du+0.11,tv+dv-0.11,tv+dv+0.11,0,10.2,mat='trim')
    s.band(u0,u1,v0,v1,EAVE-0.5,EAVE,mat='trim',off=0.13)  # full entablature
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m/total 8.2m from documented stories/roof form in Section 7; Overture height 9.6 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
