#!/usr/bin/env python3
"""Watkins School (14000133), Rutland, Rutland County, VT.
Evidence: 1897 Colonial Revival 2.5-story brick school, marble trim, hipped slate roof with flared eaves, slate dormers, recessed columned entries east/west, arcades of arch-topped side windows, marble belt courses/keystones/water table, 3x10 bays with projecting pavilions.
Match: Chosen d5ed89e7 score 38.6, dist 1.4m, area 121m2; evidence ['dist 1.4m']. Rejected neighbours: fd8479d8 (35, 5m), 8ca11cb1 (22, 18m).
Footprint problem: none
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 3 deg
(long axis of footprint), front facade on S side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied (pending independent re-judge, no self-score).Stage-5 fix (judge HELD, pending re-judge): Projecting end pavilions with hip roofs added to the 3x10-bay front, regular arched window arcades on both front levels between them, marble belt courses/water table bands, and recessed columned entries built on the east and west elevations (filling the blank side); glazing darkened (accent was marble-white) and brick darkened against marble trim."""
import math, sys
from pathlib import Path
REF="14000133"; NAME='Watkins School'; GERS="d5ed89e7-5e62-4848-8c18-d3de738f517b"
ANG=3; EAVE=7.6; TOTAL=11.4; FRONT="S"
WALL=[0.5, 0.24, 0.17, 1]; ROOF=[0.3, 0.33, 0.38, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-72.99510881666667, 43.609286266666665)
FOOTPRINTS=[{'gersId': 'd5ed89e7-5e62-4848-8c18-d3de738f517b', 'version': 1, 'outline': [[-72.9950716, 43.6092657], [-72.99504, 43.609267], [-72.9950312, 43.6092673], [-72.9950362, 43.6093332], [-72.9952394, 43.6093252], [-72.9952345, 43.6092592], [-72.9950716, 43.6092657]]}]
U0,U1,V0,V1=(-10.29, 6.14, -2.46, 4.87)  # footprint bounds in frame (m)
BANDS=[(1.2, 3.2), (4.6, 6.6)]; BAYS_FRONT=10; BAYS_SIDE=3; KIND="arch"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000006bcbca40af3f52c08b09206bfccd45408f8d40bcae3f52c01ac40776fccd4540fa9f5797ae3f52c0d8028c78fccd4540835550acae3f52c0fb2e5ba1fecd454034ac9800b23f52c078503f5efecd454075560becb13f52c0c0649934fccd45406bcbca40af3f52c08b09206bfccd4540",-72.99510881666667,43.609286266666665)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    u0,u1,v0,v1=U0+0.12,U1-0.12,V0+0.12,V1-0.12
    uc,vc=(u0+u1)/2,(v0+v1)/2
    # ---- stage 1: footprint lock + massing
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.roof_hip(u0,u1,v0,v1,EAVE,TOTAL,inset=min(u1-u0,v1-v0)*0.32)


    # porch/veranda massing: 1 level(s), front width fraction 0.18
    for lv in range(1):
        ph=0.35+lv*3.1; pr=min(ph+2.75,EAVE-0.15)
        if FRONT in 'NS':
            pw=(u1-u0)*0.18; pa,pb=uc-pw/2,uc+pw/2; pv=v1 if FRONT=='N' else v0; sgn=1 if FRONT=='N' else -1
            s.box(pa,pb,min(pv,pv+sgn*1.9),max(pv,pv+sgn*1.9),ph-0.35,ph,mat='trim')
            s.box(pa-0.15,pb+0.15,min(pv,pv+sgn*2.05),max(pv,pv+sgn*2.05),pr,pr+0.28,mat='roof')
            for i in range(max(2,int(pw//2.4)+1)):
                s.column(pa+pw*i/max(1,int(pw//2.4)),pv+sgn*1.7,ph,pr,r=0.13)
            s.rail(((pa,pv+sgn*1.8),(pb,pv+sgn*1.8)),ph,ph+0.85,n=max(5,int(pw//0.9)))
        else:
            pw=(v1-v0)*0.18; pa,pb=vc-pw/2,vc+pw/2; pu=u1 if FRONT=='E' else u0; sgn=1 if FRONT=='E' else -1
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
    for i in range(3):  # dormers, front + rear slopes
        uu=u0+(u1-u0)*(i+0.5)/3
        if FRONT=='N': s.dormer(uu,v1-0.7,'N',EAVE+0.15,w=1.15,h=1.45)
        elif FRONT=='S': s.dormer(uu,v0+0.7,'S',EAVE+0.15,w=1.15,h=1.45)
        elif FRONT=='E': s.dormer(u1-0.7,vc+(i-(3-1)/2)*2.6,'E',EAVE+0.15,w=1.15,h=1.45)
        else: s.dormer(u0+0.7,vc+(i-(3-1)/2)*2.6,'W',EAVE+0.15,w=1.15,h=1.45)
    s.chimney(u0+(u1-u0)*0.5,v0+(v1-v0)*0.5,TOTAL-1.6,TOTAL+0.55,w=0.85,mat='accent')
    s.steps(segs[FRONT],0.5,w=2.6,top=0.75,n=4)
    fseg={'N':((u0,v1+0.08),(u1,v1+0.08)),'S':((u0,v0-0.08),(u1,v0-0.08)),'E':((u1+0.08,v0),(u1+0.08,v1)),'W':((u0-0.08,v0),(u0-0.08,v1))}[FRONT]
    # stage-5 fix: projecting pavilions, arch arcades, marble bands, side entries
    for cx in (u0+1.9,u1-1.9):
        s.box(cx-1.85,cx+1.85,v0-1.05,v0+0.1,0,EAVE-0.3,mat='wall')
        s.roof_hip(cx-1.95,cx+1.95,v0-1.15,v0+0.35,EAVE-0.3,TOTAL-1.1,inset=1.15)
        for h0,h1 in BANDS: s.win(((cx-1.85,v0-1.13),(cx+1.85,v0-1.13)),0.5,1.05,h0,h1,'arch')
    for i in range(8):
        t=0.16+0.68*(i+0.5)/8
        for h0,h1 in BANDS: s.win(fseg,t,0.92,h0,h1,'arch')
    for hh in (0.0,3.55,7.05): s.band(u0,u1,v0,v1,hh,hh+0.42,mat='trim',off=0.11)  # water table/belts
    for sx,sgn in ((u1,1),(u0,-1)):  # recessed columned E/W entries
        s.box(min(sx,sx+sgn*1.7),max(sx,sx+sgn*1.7),vc-2.0,vc+2.0,3.35,3.62,mat='roof')
        for py in (vc-1.75,vc+1.75): s.column(sx+sgn*1.45,py,0.3,3.35,r=0.16)
        s.win(((sx+sgn*0.08,v0),(sx+sgn*0.08,v1)),0.5,1.6,0.2,3.15,'arch')
        for t in (0.18,0.82):
            for h0,h1 in BANDS: s.win(((sx+sgn*0.08,v0),(sx+sgn*0.08,v1)),t,0.9,h0,h1,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m/total 11.4m from documented stories/roof form in Section 7; Overture height 7.2 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
