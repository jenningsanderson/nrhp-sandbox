#!/usr/bin/env python3
"""Linden Terrace (07000844), Rutland, Rutland County, VT.
Evidence: 2.5-story cross-gambrel L-plan Shingle/Colonial Revival house (1912, Arthur H. Smith): painted wood shingles, polychrome slate gambrel, recessed wraparound porch on Doric columns/stone piers, porte-cochere, Palladian/tripartite/round windows, 1977 rear elevator tower.
Match: Chosen 8d0c40dd score 0.0, dist 175.0m, area 697m2; evidence ['reassigned: large gambrel house at published 191 Grove St coordinates; NRHP point ~175m south']. Rejected neighbours: 7df95e3b (26, 14m), 50e7a56a (17, 23m), f2047c44 (16, 24m).
Footprint problem: reassigned: NRHP point ~175m south of house; chosen footprint is the large gambrel house at published 191 Grove St coordinates; carriage/garden houses separate, not modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 95 deg
(long axis of footprint), front facade on S side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied (pending independent re-judge, no self-score).Stage-5 fix (judge HELD, pending re-judge): Cross-gambrel wing built over the east front (cross gable with round window), porte-cochere on columns with stone piers at the centre front, Palladian window over the entrance with tripartite windows flanking, wraparound porch returns with Doric columns on stone piers along both side elevations, and regular front sash; painted-shingle wall colour darkened against the polychrome-slate gambrel. Reassigned-footprint identity remains flagged as before."""
import math, sys
from pathlib import Path
REF="07000844"; NAME='Linden Terrace'; GERS="8d0c40dd-01ba-4ee5-a00a-7eb4f3d45f1a"
ANG=95; EAVE=6.4; TOTAL=12.4; FRONT="S"
WALL=[0.58, 0.5, 0.4, 1]; ROOF=[0.34, 0.38, 0.44, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-72.98523352903227, 43.61860898064516)
FOOTPRINTS=[{'gersId': '8d0c40dd-01ba-4ee5-a00a-7eb4f3d45f1a', 'version': 1, 'outline': [[-72.9850672, 43.6186144], [-72.9850691, 43.6186322], [-72.9850703, 43.6186431], [-72.9850796, 43.618728], [-72.985108, 43.6187264], [-72.9851165, 43.6188047], [-72.9852826, 43.6187951], [-72.9852813, 43.6187832], [-72.9854047, 43.6187761], [-72.9853958, 43.6186949], [-72.9852823, 43.6187015], [-72.9852763, 43.6186469], [-72.9852805, 43.6186439], [-72.9853606, 43.6186393], [-72.9853542, 43.618581], [-72.9853299, 43.6185824], [-72.9853288, 43.6185732], [-72.9852823, 43.6185763], [-72.9852794, 43.6185492], [-72.9852949, 43.6185483], [-72.9853146, 43.6185471], [-72.9853191, 43.6185469], [-72.9853112, 43.6184754], [-72.9852762, 43.6184774], [-72.9852612, 43.6184783], [-72.985225, 43.6184804], [-72.9852254, 43.6184854], [-72.9850981, 43.6184927], [-72.9851011, 43.61852], [-72.9850766, 43.6185214], [-72.9850866, 43.6186133], [-72.9850672, 43.6186144]]}]
U0,U1,V0,V1=(-14.22, 20.84, -13.5, 12.2)  # footprint bounds in frame (m)
BANDS=[(1.0, 2.9), (4.1, 5.9)]; BAYS_FRONT=6; BAYS_SIDE=4; KIND="rect"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000002000000030174c570b3f52c0d66ab4c12ecf45403633445f0b3f52c053a005572fcf4540b3b04c640b3f52c0b23275b22fcf45403c7d4e8b0b3f52c04b8fa67a32cf4540cac16c020c3f52c0fe953a6d32cf4540009013260c3f52c0388e0efe34cf45405814c0de0e3f52c068b686ad34cf454010374cd90e3f52c039a8b34934cf4540c8f4dfde103f52c0f185240e34cf454069a78bb9103f52c0dbd9fc6431cf4540f8f47ddd0e3f52c03a3e5a9c31cf4540878153c40e3f52c0caa255d22fcf4540bd38f1d50e3f52c0592f2bb92fcf454016f1e725103f52c09ac294922fcf45407bfe0f0b103f52c0a77686a92dcf4540571124a50f3f52c0cbf044b52dcf4540a5f386a00f3f52c04e1718682dcf4540f8f47ddd0e3f52c0544a19822dcf45400a1b54d10e3f52c0c57bc49e2ccf4540991a57120f3f52c08abf37972ccf45405dd1f7640f3f52c090c4268d2ccf4540f2a7d7770f3f52c06645798b2ccf45407b18b5560f3f52c0b530b0332acf4540bd21e8c30e3f52c0562877442acf45402201fe840e3f52c091e4034c2acf4540e78c28ed0d3f52c0c79ba15d2acf4540110cd6ee0d3f52c0d80693872acf454083b6e6d80b3f52c049a8cfc42acf45403bf07be50b3f52c001f6d1a92bcf45408343b97e0b3f52c0257090b52bcf454095aeaaa80b3f52c0712f7ab82ecf454030174c570b3f52c0d66ab4c12ecf4540",-72.98523352903227,43.61860898064516)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    u0,u1,v0,v1=U0+0.12,U1-0.12,V0+0.12,V1-0.12
    uc,vc=(u0+u1)/2,(v0+v1)/2
    # ---- stage 1: footprint lock + massing
    s.walls(u0,u1,v0,v1,0,EAVE)
    for sgn in (-1,1):  # gambrel slopes, ridge along u
        vm=vc
        s.B.roof_quad('roof',(T(u0-0.3,vm+sgn*(v1-v0)/2+sgn*0.3),EAVE),(T(u1+0.3,vm+sgn*(v1-v0)/2+sgn*0.3),EAVE),(T(u1+0.3,vm+sgn*(v1-v0)*0.30),EAVE+(TOTAL-EAVE)*0.62),(T(u0-0.3,vm+sgn*(v1-v0)*0.30),EAVE+(TOTAL-EAVE)*0.62))
        s.B.roof_quad('roof',(T(u0-0.3,vm+sgn*(v1-v0)*0.30),EAVE+(TOTAL-EAVE)*0.62),(T(u1+0.3,vm+sgn*(v1-v0)*0.30),EAVE+(TOTAL-EAVE)*0.62),(T(u1+0.3,vm),TOTAL),(T(u0-0.3,vm),TOTAL))
    for uu in (u0,u1):
        s.B.g.triangle('wall',P(T(uu,v0),EAVE),P(T(uu,v1),EAVE),P(T(uu,vc),TOTAL))


    # porch/veranda massing: 1 level(s), front width fraction 1.0
    for lv in range(1):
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
    # projecting bay window on front facade
    if FRONT=='N': s.box(uc-1.5,uc+1.5,v1,v1+0.85,0.4,min(EAVE-0.6,6.2),mat='wall'); s.box(uc-1.65,uc+1.65,v1-0.05,v1+1.0,min(EAVE-0.6,6.2),min(EAVE-0.6,6.2)+0.35,mat='roof'); s.win(((uc-1.5,v1+0.85),(uc+1.5,v1+0.85)),0.5,1.7,1.1,min(EAVE-1.0,5.4),KIND)
    elif FRONT=='S': s.box(uc-1.5,uc+1.5,v0-0.85,v0,0.4,min(EAVE-0.6,6.2),mat='wall'); s.box(uc-1.65,uc+1.65,v0-1.0,v0+0.05,min(EAVE-0.6,6.2),min(EAVE-0.6,6.2)+0.35,mat='roof'); s.win(((uc+1.5,v0-0.85),(uc-1.5,v0-0.85)),0.5,1.7,1.1,min(EAVE-1.0,5.4),KIND)
    elif FRONT=='E': s.box(u1,u1+0.85,vc-1.5,vc+1.5,0.4,min(EAVE-0.6,6.2),mat='wall'); s.box(u1-0.05,u1+1.0,vc-1.65,vc+1.65,min(EAVE-0.6,6.2),min(EAVE-0.6,6.2)+0.35,mat='roof'); s.win(((u1+0.85,vc-1.5),(u1+0.85,vc+1.5)),0.5,1.7,1.1,min(EAVE-1.0,5.4),KIND)
    else: s.box(u0-0.85,u0,vc-1.5,vc+1.5,0.4,min(EAVE-0.6,6.2),mat='wall'); s.box(u0-1.0,u0+0.05,vc-1.65,vc+1.65,min(EAVE-0.6,6.2),min(EAVE-0.6,6.2)+0.35,mat='roof'); s.win(((u0-0.85,vc+1.5),(u0-0.85,vc-1.5)),0.5,1.7,1.1,min(EAVE-1.0,5.4),KIND)
    # ---- stage 3: materials / refinement
    s.band(u0,u1,v0,v1,0,0.65,mat='trim',off=0.07)  # foundation/water table
    s.band(u0,u1,v0,v1,EAVE-0.38,EAVE,mat='trim',off=0.1)  # cornice/entablature
    for i in range(4):  # dormers, front + rear slopes
        uu=u0+(u1-u0)*(i+0.5)/4
        if FRONT=='N': s.dormer(uu,v1-0.7,'N',EAVE+0.15,w=1.15,h=1.45)
        elif FRONT=='S': s.dormer(uu,v0+0.7,'S',EAVE+0.15,w=1.15,h=1.45)
        elif FRONT=='E': s.dormer(u1-0.7,vc+(i-(4-1)/2)*2.6,'E',EAVE+0.15,w=1.15,h=1.45)
        else: s.dormer(u0+0.7,vc+(i-(4-1)/2)*2.6,'W',EAVE+0.15,w=1.15,h=1.45)
    s.chimney(u0+(u1-u0)*0.25,v0+(v1-v0)*0.5,TOTAL-1.6,TOTAL+0.55,w=0.85,mat='accent')
    s.chimney(u0+(u1-u0)*0.8,v0+(v1-v0)*0.5,TOTAL-1.6,TOTAL+0.55,w=0.85,mat='accent')
    fseg={'N':((u0,v1+0.08),(u1,v1+0.08)),'S':((u0,v0-0.08),(u1,v0-0.08)),'E':((u1+0.08,v0),(u1+0.08,v1)),'W':((u0-0.08,v0),(u0-0.08,v1))}[FRONT]
    # stage-5 fix: cross-gambrel L wing, porte-cochere, Palladian/tripartite/round windows
    s.roof_gable(u1-9.5,u1-0.5,v0-0.2,vc+2.0,EAVE-0.3,TOTAL-0.6,axis='v')  # cross-gambrel wing
    s.box(u1-9.65,u1-9.35,v0-0.08,v1,0,EAVE,mat='trim')  # L-plan partition
    s.win(((u1-7.5,v0-0.24),(u1-2.5,v0-0.24)),0.5,1.1,EAVE+1.2,TOTAL-2.2,'disc')
    s.box(uc-3.4,uc+3.4,v0-4.6,v0,3.35,3.68,mat='roof')  # porte-cochere roof
    s.box(uc-3.55,uc+3.55,v0-4.75,v0-4.45,3.05,3.38,mat='trim')
    for px in (uc-3.0,uc+3.0):
        for py in (v0-4.25,v0-0.55):
            s.box(px-0.42,px+0.42,py-0.42,py+0.42,0,0.85,mat='trim')  # stone pier
            s.column(px,py,0.85,3.35,r=0.17)
    s.win(fseg,0.5,1.6,0.2,3.0,'door')
    s.win(fseg,0.5,1.25,4.0,6.05,'arch')  # Palladian centre
    for dt in (-2.0,2.0): s.win(fseg,0.5+dt/(u1-u0),0.8,4.15,5.7,'rect')
    for t in (0.14,0.3,0.7,0.86):  # tripartite groups
        for dt in (-1.05,0,1.05): s.win(fseg,t+dt/(u1-u0),0.72,1.05,2.9,'rect')
    for i in range(6):
        if i not in (2,3): s.win(fseg,(i+0.5)/6,0.9,4.1,5.9,'rect')
    for sx,sgn in ((u0,-1),(u1,1)):  # wraparound porch returns, Doric columns/stone piers
        s.box(min(sx,sx+sgn*2.0),max(sx,sx+sgn*2.0),v0,v0+(v1-v0)*0.55,3.0,3.28,mat='roof')
        s.box(min(sx,sx+sgn*2.0),max(sx,sx+sgn*2.0),v0,v0+(v1-v0)*0.55,0.0,0.35,mat='trim')
        for i in range(5):
            py=v0+(v1-v0)*0.55*i/4
            s.box(sx+sgn*1.7-0.4,sx+sgn*1.7+0.4,py-0.4,py+0.4,0,0.8,mat='trim')
            s.column(sx+sgn*1.7,py,0.8,3.0,r=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/total 12.4m from documented stories/roof form in Section 7; Overture height 12.7 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
