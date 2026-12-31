#!/usr/bin/env python3
"""Laurel Glen Mausoleum--Laurel Hall (98001429), Shewsbury, Rutland County, VT.
Evidence: Laurel Hall: Queen Anne/Stick-Eastlake summer house, wood-frame clapboard 2.5 stories, marble foundation, hipped cedar roof, asymmetrical projections, central 3-story square tower pyramidal roof + balconies, wraparound porch, dormer gables, four brick chimneys, laurel-bough frieze (green accent).
Match: Chosen 64fd6675 score 90.0, dist 0.0m, area 354m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: e39ae82e (0, 256m), d6ff6ee1 (0, 231m).
Footprint problem: footprint is Laurel Hall; mausoleum/conservatory/caretaker cottage separate, not modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 20 deg
(long axis of footprint), front facade on S side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings, stage-3 candidate judged HELD; stage-5 fix round applied (pending independent re-judge, no self-score).Stage-5 fix (judge HELD, pending re-judge): Asymmetry restored: offset projecting gabled pavilion and bay on the front elevation, wraparound porch extended along both side elevations to join the front porch, tower balconies (slabs + rails) at two levels, green laurel-bough frieze band with disc ornaments under the eave on all elevations, and two additional brick chimneys for the documented four; regular narrower sash.
"""
import math, sys
from pathlib import Path
REF="98001429"; NAME='Laurel Glen Mausoleum--Laurel Hall'; GERS="64fd6675-09b8-4a0e-a014-8e767a9ce589"
ANG=20; EAVE=8.0; TOTAL=12.2; FRONT="S"
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.45, 0.34, 0.26, 1]; ACCENT=[0.3, 0.42, 0.34, 1]; TEXTURE="clapboard"
ANCHOR=(-72.87957119166667, 43.48495820833333)
FOOTPRINTS=[{'gersId': '64fd6675-09b8-4a0e-a014-8e767a9ce589', 'version': 1, 'outline': [[-72.8797823, 43.4848348], [-72.8795023, 43.4849086], [-72.8795013, 43.4849088], [-72.8795016, 43.4849095], [-72.879504, 43.4849142], [-72.8795059, 43.484918], [-72.8795094, 43.484925], [-72.8795134, 43.4849329], [-72.8795175, 43.4849412], [-72.8795209, 43.4849478], [-72.879523, 43.484952], [-72.8795284, 43.4849627], [-72.8795311, 43.4849681], [-72.8795359, 43.4849777], [-72.8795365, 43.4849789], [-72.8795493, 43.4850043], [-72.8795528, 43.4850113], [-72.8795659, 43.4850374], [-72.8795664, 43.4850382], [-72.8795695, 43.4850444], [-72.8795773, 43.4850598], [-72.8797733, 43.4850078], [-72.8797283, 43.4849178], [-72.8798123, 43.4848958], [-72.8797823, 43.4848348]]}]
U0,U1,V0,V1=(-20.69, 3.44, -7.06, 10.73)  # footprint bounds in frame (m)
BANDS=[(1.1, 3.8), (5.0, 7.4)]; BAYS_FRONT=6; BAYS_SIDE=4; KIND="rect"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001900000061866b5a4e3852c03afb14110fbe45406fd003c4493852c04a46297c11be45408712d2bf493852c074c5d67d11be4540e63114c1493852c08602b68311be4540e02c25cb493852c0d92e23ab11be4540e6481dd3493852c0f19e03cb11be45409361cbe1493852c0a301bc0512be4540335992f2493852c09120014812be45409fb0c4034a3852c0d33da18d12be4540816907124a3852c032a2fec412be45401c45d61a4a3852c09d103ae812be4540ce797c314a3852c0d223fc4113be45402794cf3c4a3852c0388d486f13be45401b8af1504a3852c00865d0bf13be4540dac875534a3852c00260e1c913be45400fae25894a3852c0ae75f39e14be4540bcc6d3974a3852c060d8abd914be454051cbc5ce4a3852c01f2b9db415be454045aaded04a3852c0c52753bb15be4540c843dfdd4a3852c0d18d55ef15be4540747396fe4a3852c05acd847016be454037d9ab344e3852c007a74fbc14be45406777ed774d3852c0c71f56c911be454096c73fd84e3852c0df7bc91011be454061866b5a4e3852c03afb14110fbe4540",-72.87957119166667,43.48495820833333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    u0,u1,v0,v1=U0+0.12,U1-0.12,V0+0.12,V1-0.12
    uc,vc=(u0+u1)/2,(v0+v1)/2
    # massing (footprint-rooted)
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.roof_hip(u0,u1,v0,v1,EAVE,TOTAL,inset=min(u1-u0,v1-v0)*0.32)
    # tower + belfry openings
    tu,tv=u0+(u1-u0)*0.5,v0+(v1-v0)*0.88
    s.walls(tu-2.0,tu+2.0,tv-2.0,tv+2.0,0,11.6)
    s.band(tu-2.0,tu+2.0,tv-2.0,tv+2.0,11.1,11.6,mat='trim',off=0.1)
    s.pyramid(tu,tv,2.35,2.35,11.6,15.2)
    s.win(((tu-2.0,tv+2.0),(tu+2.0,tv+2.0)),0.5,1.1,9.0,10.9,'arch')
    s.win(((tu+2.0,tv-2.0),(tu+2.0,tv+2.0)),0.5,1.1,9.0,10.9,'arch')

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
    s.band(u0,u1,v0,v1,0,0.65,mat='accent',off=0.07)  # foundation/water table
    s.band(u0,u1,v0,v1,EAVE-0.38,EAVE,mat='trim',off=0.1)  # cornice/entablature
    for i in range(3):  # dormers, front + rear slopes
        uu=u0+(u1-u0)*(i+0.5)/3
        if FRONT=='N': s.dormer(uu,v1-0.7,'N',EAVE+0.15,w=1.15,h=1.45)
        elif FRONT=='S': s.dormer(uu,v0+0.7,'S',EAVE+0.15,w=1.15,h=1.45)
        elif FRONT=='E': s.dormer(u1-0.7,vc+(i-(3-1)/2)*2.6,'E',EAVE+0.15,w=1.15,h=1.45)
        else: s.dormer(u0+0.7,vc+(i-(3-1)/2)*2.6,'W',EAVE+0.15,w=1.15,h=1.45)
    s.chimney(u0+(u1-u0)*0.25,v0+(v1-v0)*0.4,TOTAL-1.6,TOTAL+0.55,w=0.85,mat='accent')
    s.chimney(u0+(u1-u0)*0.75,v0+(v1-v0)*0.4,TOTAL-1.6,TOTAL+0.55,w=0.85,mat='accent')
    s.steps(segs[FRONT],0.5,w=2.6,top=0.75,n=4)

    # stage-5 fix: asymmetrical pavilion, porch wrap, tower balconies, laurel frieze, 4 chimneys
    px=uc-6.2
    s.walls(px-2.5,px+2.5,v0-1.15,v0+0.4,0,EAVE-0.7)
    s.roof_gable(px-2.75,px+2.75,v0-1.45,v0+1.2,EAVE-0.7,EAVE+1.55,axis='v')
    seg=((px+2.5,v0-1.15),(px-2.5,v0-1.15))
    s.win(seg,0.5,1.2,1.1,3.7,'rect'); s.win(seg,0.5,1.05,4.9,7.0,'rect')
    s.win(seg,0.5,0.85,EAVE+0.05,EAVE+1.0,'arch')
    for sgn,pu in [(1,u1),(-1,u0)]:  # wraparound porch, side elevations
        s.box(min(pu,pu+sgn*1.9),max(pu,pu+sgn*1.9),v0,v1,0,0.35,mat='trim')
        s.box(min(pu-sgn*0.1,pu+sgn*2.05),max(pu-sgn*0.1,pu+sgn*2.05),v0-0.15,v1+0.15,3.15,3.48,mat='roof')
        for i in range(6): s.column(pu+sgn*1.7,v0+(v1-v0)*i/5,0.35,3.15,r=0.13)
        s.rail(((pu+sgn*1.82,v0),(pu+sgn*1.82,v1)),0.35,1.2,n=12)
    for hh in (7.35,10.35):  # tower balconies
        s.box(tu-2.75,tu+2.75,tv-2.75,tv+2.75,hh,hh+0.22,mat='trim')
        s.rail(((tu-2.65,tv+2.65),(tu+2.65,tv+2.65)),hh+0.22,hh+1.05,n=8)
        s.rail(((tu+2.65,tv-2.65),(tu+2.65,tv+2.65)),hh+0.22,hh+1.05,n=8)
        s.rail(((tu-2.65,tv-2.65),(tu-2.65,tv+2.65)),hh+0.22,hh+1.05,n=8)
    s.band(u0,u1,v0,v1,EAVE-0.72,EAVE-0.38,mat='accent',off=0.14)  # laurel-bough frieze
    for i in range(9):
        uu=u0+(u1-u0)*(i+0.5)/9
        s.win(((uu-0.55,v0),(uu+0.55,v0)),0.5,0.5,EAVE-0.68,EAVE-0.42,'disc',mat='trim')
    s.chimney(u0+(u1-u0)*0.18,vc,TOTAL-1.7,TOTAL+0.7,w=0.85,mat='accent')
    s.chimney(u0+(u1-u0)*0.86,vc,TOTAL-1.7,TOTAL+0.7,w=0.85,mat='accent')
    s.band(u0,u1,v0,v1,0,0.95,mat='trim',off=0.13)  # marble foundation
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.0m/total 12.2m from documented stories/roof form in Section 7; Overture height 12.7 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
