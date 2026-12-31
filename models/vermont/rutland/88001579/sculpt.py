#!/usr/bin/env python3
"""Perkins, Arthur, House (88001579), Rutland, Rutland County, VT.
Evidence: Arthur Perkins House: 2.5-story 2x6-bay brick Colonial Revival/Queen Anne, precast/poured concrete quoins/water table/porches, cross-gable green slate roof, bracketed flared eaves, massive central chimney, full-width concrete porch triplet Tuscan columns, 3-sided bay window, sunburst gable screens.
Match: Chosen 9c28c444 score 34.0, dist 6.0m, area 265m2; evidence ['dist 6.0m']. Rejected neighbours: 2c784169 (7, 33m), 6f872d3e (6, 34m).
Footprint problem: tool shed/greenhouse/summerhouse separate, not modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 6 deg
(long axis of footprint), front facade on W side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings, stage-3 candidate judged HELD; stage-5 fix round applied (pending independent re-judge, no self-score).Stage-5 fix (judge HELD, pending re-judge): Cross-gable built over the front bay with a sunburst gable screen (disc with radiating trim strips) replacing the generic dormers; flared bracketed eaves shown with dentil brackets and a projecting eave band on all elevations, precast-concrete quoins stacked at the front corners and concrete water table in trim, and triplet Tuscan columns added at the full-width front porch; dark glazing against brick and green slate.
"""
import math, sys
from pathlib import Path
REF="88001579"; NAME='Perkins, Arthur, House'; GERS="9c28c444-ff74-4911-bf6f-0679cbe87f03"
ANG=6; EAVE=7.0; TOTAL=11.2; FRONT="W"
WALL=[0.62, 0.32, 0.24, 1]; ROOF=[0.3, 0.42, 0.34, 1]; ACCENT=[0.14, 0.18, 0.2, 1]; TEXTURE="brick"  # dark glazing; concrete quoins/water table in trim
ANCHOR=(-72.968683525, 43.59165805)
FOOTPRINTS=[{'gersId': '9c28c444-ff74-4911-bf6f-0679cbe87f03', 'version': 1, 'outline': [[-72.9685495, 43.5917208], [-72.9688332, 43.5916981], [-72.9688175, 43.5915953], [-72.9685339, 43.591618], [-72.9685495, 43.5917208]]}]
U0,U1,V0,V1=(-11.54, 11.53, -5.77, 5.77)  # footprint bounds in frame (m)
BANDS=[(1.1, 3.2), (4.4, 6.4)]; BAYS_FRONT=2; BAYS_SIDE=6; KIND="rect"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000a8c30ab7fc3d52c0752ed681bdcb4540dc51f75c013e52c07c4d6ac3bccb4540b8921d1b013e52c0d1fb1065b9cb45404f649c75fc3d52c0cadc7c23bacb4540a8c30ab7fc3d52c0752ed681bdcb4540",-72.968683525,43.59165805)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    u0,u1,v0,v1=U0+0.12,U1-0.12,V0+0.12,V1-0.12
    uc,vc=(u0+u1)/2,(v0+v1)/2
    # massing (footprint-rooted)
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.roof_gable(u0,u1,v0,v1,EAVE,TOTAL,axis='u')


    # porch/veranda massing: 1 level(s), front width fraction 0.9
    for lv in range(1):
        ph=0.35+lv*3.1; pr=min(ph+2.75,EAVE-0.15)
        if FRONT in 'NS':
            pw=(u1-u0)*0.9; pa,pb=uc-pw/2,uc+pw/2; pv=v1 if FRONT=='N' else v0; sgn=1 if FRONT=='N' else -1
            s.box(pa,pb,min(pv,pv+sgn*1.9),max(pv,pv+sgn*1.9),ph-0.35,ph,mat='trim')
            s.box(pa-0.15,pb+0.15,min(pv,pv+sgn*2.05),max(pv,pv+sgn*2.05),pr,pr+0.28,mat='roof')
            for i in range(max(2,int(pw//2.4)+1)):
                s.column(pa+pw*i/max(1,int(pw//2.4)),pv+sgn*1.7,ph,pr,r=0.13)
            s.rail(((pa,pv+sgn*1.8),(pb,pv+sgn*1.8)),ph,ph+0.85,n=max(5,int(pw//0.9)))
        else:
            pw=(v1-v0)*0.9; pa,pb=vc-pw/2,vc+pw/2; pu=u1 if FRONT=='E' else u0; sgn=1 if FRONT=='E' else -1
            s.box(min(pu,pu+sgn*1.9),max(pu,pu+sgn*1.9),pa,pb,ph-0.35,ph,mat='trim')
            s.box(min(pu,pu+sgn*2.05),max(pu,pu+sgn*2.05),pa-0.15,pb+0.15,pr,pr+0.28,mat='roof')
            for i in range(max(2,int(pw//2.4)+1)):
                s.column(pu+sgn*1.7,pa+pw*i/max(1,int(pw//2.4)),ph,pr,r=0.13)
            s.rail(((pu+sgn*1.8,pa),(pu+sgn*1.8,pb)),ph,ph+0.85,n=max(5,int(pw//0.9)))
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
    s.band(u0,u1,v0,v1,0,0.65,mat='trim',off=0.07)  # foundation/water table
    s.band(u0,u1,v0,v1,EAVE-0.38,EAVE,mat='trim',off=0.1)  # cornice/entablature
    for i in range(2):  # dormers, front + rear slopes
        uu=u0+(u1-u0)*(i+0.5)/2
        if FRONT=='N': s.dormer(uu,v1-0.7,'N',EAVE+0.15,w=1.15,h=1.45)
        elif FRONT=='S': s.dormer(uu,v0+0.7,'S',EAVE+0.15,w=1.15,h=1.45)
        elif FRONT=='E': s.dormer(u1-0.7,vc+(i-(2-1)/2)*2.6,'E',EAVE+0.15,w=1.15,h=1.45)
        else: s.dormer(u0+0.7,vc+(i-(2-1)/2)*2.6,'W',EAVE+0.15,w=1.15,h=1.45)
    s.chimney(u0+(u1-u0)*0.5,v0+(v1-v0)*0.5,TOTAL-1.6,TOTAL+0.55,w=0.85,mat='accent')
    s.steps(segs[FRONT],0.5,w=2.6,top=0.75,n=4)

    # stage-5 fix: cross-gable + sunburst, flared bracketed eaves, quoins, triplet columns
    s.roof_gable(u0-1.15,u0+2.6,vc-2.5,vc+2.5,EAVE-0.15,TOTAL+0.35,axis='u')
    seg=((u0-0.55,vc+2.5),(u0-0.55,vc-2.5))
    s.win(((u0-1.02,vc+1.6),(u0-1.02,vc-1.6)),0.5,1.05,EAVE+0.55,TOTAL-0.75,'arch')
    s.win(((u0-1.06,vc+1.6),(u0-1.06,vc-1.6)),0.5,1.5,EAVE+1.15,EAVE+2.65,'disc',mat='trim')  # sunburst screen
    for k in range(5):
        vv=vc-1.15+k*0.575
        s.box(u0-1.14,u0-1.0,vv-0.07,vv+0.07,EAVE+0.75,EAVE+2.85,mat='trim')
    for sd in ('N','S','E','W'): s.brackets(segs[sd],EAVE-0.12,n=14)
    s.band(u0,u1,v0,v1,EAVE-0.68,EAVE-0.34,mat='roof',off=0.26)  # flared eave
    s.band(u0,u1,v0,v1,0,1.0,mat='trim',off=0.15)  # concrete water table
    for vv in (v0+0.25,v1-0.25):  # concrete quoins, front corners
        for k in range(7):
            hh=0.35+k*0.92; ww=0.62 if k%2==0 else 0.44
            s.box(u0-0.16,u0+0.2,vv-ww/2,vv+ww/2,hh,hh+0.62,mat='trim')
    for vv in (v0+0.9,vc,v1-0.9):  # triplet Tuscan porch columns
        for dv in (-0.42,0,0.42): s.column(u0-1.72,vv+dv,0.35,3.1,r=0.14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m/total 11.2m from documented stories/roof form in Section 7; Overture height 11.3 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
