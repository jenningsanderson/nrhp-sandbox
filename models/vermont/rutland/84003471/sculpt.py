#!/usr/bin/env python3
"""Clarendon Congregational Church (84003471), Clarendon, Rutland County, VT.
Evidence: 1824 Clarendon Congregational Church: Federal brick, slate gable roof, arcaded west facade, pedimented entrance pavilion twin fanlighted doorways, brick tower with clock face + 1881 broached spire/belfry, round-headed 20/20 and stained windows, 4-bay sides.
Match: Chosen 627ef721 score 90.0, dist 0.0m, area 264m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: ddec36f9 (33, 7m), 238a83c2 (29, 11m).
Footprint problem: parish hall (1955, noncontributing) behind church not modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 104 deg
(long axis of footprint), front facade on E side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings, stage-3 candidate judged HELD; stage-5 fix round applied (pending independent re-judge, no self-score).Stage-5 fix (judge HELD, pending re-judge): Arcaded front facade built: four tall round-arch recess panels across the front, pedimented entrance pavilion projecting at the centre with twin fanlighted doorways, and a clock face (disc) on the tower front and side below the belfry; round-headed side windows kept regular and narrower with dark stained glazing against brick and marble trim.
"""
import math, sys
from pathlib import Path
REF="84003471"; NAME='Clarendon Congregational Church'; GERS="627ef721-01c9-4f32-b6f5-ecf5590f390a"
ANG=104; EAVE=5.6; TOTAL=9.5; FRONT="E"
WALL=[0.62, 0.32, 0.24, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.15, 0.2, 0.28, 1]; TEXTURE="brick"  # dark stained glazing; marble trim in trim
ANCHOR=(-72.97062656666667, 43.51854923333334)
FOOTPRINTS=[{'gersId': '627ef721-01c9-4f32-b6f5-ecf5590f390a', 'version': 4, 'outline': [[-72.9705579, 43.5185627], [-72.9705862, 43.5186451], [-72.9707655, 43.5186127], [-72.9707078, 43.5184449], [-72.9705563, 43.5184723], [-72.9705857, 43.5185577], [-72.9705579, 43.5185627]]}]
U0,U1,V0,V1=(-9.62, 9.52, -5.74, 9.18)  # footprint bounds in frame (m)
BANDS=[(1.2, 4.6)]; BAYS_FRONT=4; BAYS_SIDE=4; KIND="arch"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000f7d7e19e1d3e52c075b6364360c24540bbbc94151e3e52c0865d6ff662c2454072a59e05213e52c027e5a4e661c2454037be9b13203e52c0952309675cc2454050db2b981d3e52c0e230e24c5dc24540c7dd7b131e3e52c0644b451960c24540f7d7e19e1d3e52c075b6364360c24540",-72.97062656666667,43.51854923333334)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    u0,u1,v0,v1=U0+0.12,U1-0.12,V0+0.12,V1-0.12
    uc,vc=(u0+u1)/2,(v0+v1)/2
    # massing (footprint-rooted)
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.roof_gable(u0,u1,v0,v1,EAVE,TOTAL,axis='u')
    # tower + belfry openings
    tu,tv=u0+(u1-u0)*0.9,v0+(v1-v0)*0.5
    s.walls(tu-1.8,tu+1.8,tv-1.8,tv+1.8,0,10.8)
    s.band(tu-1.8,tu+1.8,tv-1.8,tv+1.8,10.3,10.8,mat='trim',off=0.1)
    s.cone(tu,tv,2.592,10.8,17.5,seg=8)
    s.win(((tu-1.8,tv+1.8),(tu+1.8,tv+1.8)),0.5,1.1,8.200000000000001,10.100000000000001,'arch')
    s.win(((tu+1.8,tv-1.8),(tu+1.8,tv+1.8)),0.5,1.1,8.200000000000001,10.100000000000001,'arch')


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
                s.win(segs[FRONT],t,1.05,h0,h1,KIND)
        for i in range(front_bays):
            s.win(segs[back],(i+0.5)/front_bays,0.95,h0,h1,KIND)
        for sd in ('E','W') if FRONT in 'NS' else ('N','S'):
            for i in range(side_bays):
                s.win(segs[sd],(i+0.5)/side_bays,0.95,h0,h1,KIND)
    # materials / refinement
    s.band(u0,u1,v0,v1,0,0.65,mat='trim',off=0.07)  # foundation/water table
    s.band(u0,u1,v0,v1,EAVE-0.38,EAVE,mat='trim',off=0.1)  # cornice/entablature
    s.steps(segs[FRONT],0.5,w=2.6,top=0.75,n=4)

    # stage-5 fix: arcaded facade, pedimented pavilion, twin doors, clock
    for t in (0.16,0.38,0.62,0.84):
        s.win(segs['E'],t,1.55,0.75,5.05,'arch')
    s.walls(u1-0.15,u1+1.15,vc-2.15,vc+2.15,0,5.6)
    s.roof_gable(u1-0.6,u1+1.35,vc-2.4,vc+2.4,5.6,7.55,axis='u')
    seg=((u1+1.15,vc-2.15),(u1+1.15,vc+2.15))
    for t in (0.32,0.68):
        s.win(seg,t,1.05,0.15,2.95,'door')
        s.win(seg,t,0.85,3.0,3.95,'arch')  # fanlight
    s.win(seg,0.5,0.8,4.35,5.35,'arch')
    s.steps(segs['E'],0.5,w=3.4,top=0.6,n=3)
    s.win(((tu-1.8,tv+1.8),(tu+1.8,tv+1.8)),0.5,1.45,6.35,7.8,'disc',mat='trim')  # clock face
    s.win(((tu+1.8,tv-1.8),(tu+1.8,tv+1.8)),0.5,1.45,6.35,7.8,'disc',mat='trim')
    s.band(u0,u1,v0,v1,0,0.95,mat='trim',off=0.13)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6m/total 9.5m from documented stories/roof form in Section 7; Overture height 4.442176818847656 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
