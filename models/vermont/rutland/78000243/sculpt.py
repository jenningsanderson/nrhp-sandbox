#!/usr/bin/env python3
"""Palmer, Thomas H., House (78000243), Pittsford, Rutland County, VT.
Evidence: 1832 Thomas H. Palmer House: 2.5-story 5-bay brick, gable roof, marble foundation, central 2-story bay with pedimented cross gable + bay window over open entry porch on square posts, 6/6 sash marble splayed lintels, louvered shutters, 2-story wood ell east.
Match: Chosen d81c5043 score 37.2, dist 2.8m, area 112m2; evidence ['dist 2.8m']. Rejected neighbours: c68c4b75 (29, 11m), 4085f5cb (0, 264m).
Footprint problem: ell merged in footprint outline
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 159 deg
(long axis of footprint), front facade on N side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings, stage-3 candidate judged HELD; stage-5 fix round applied (pending independent re-judge, no self-score).Stage-5 fix (judge HELD, pending re-judge): Central pedimented cross-gable built over the two-story front bay/entry porch (gable roof, pediment arch window, two regular bay sash levels with marble lintel strips over the five front bays); east wood ell partitioned as a cream clapboard segment with its own lower gable roof and regular sash, separated by a trim partition strip; glazing/shutters darkened (accent) with marble foundation/cornice in trim and brick chimneys in wall material, so brick/marble/wood-ell materials read separately.
"""
import math, sys
from pathlib import Path
REF="78000243"; NAME='Palmer, Thomas H., House'; GERS="d81c5043-67b4-425d-a1af-4d6c2176505e"
ANG=159; EAVE=6.8; TOTAL=10.2; FRONT="N"
WALL=[0.62, 0.32, 0.24, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.15, 0.22, 0.19, 1]; TEXTURE="brick"  # dark glazing/shutters; marble in trim
ANCHOR=(-73.00946881875, 43.70069165)
FOOTPRINTS=[{'gersId': 'd81c5043-67b4-425d-a1af-4d6c2176505e', 'version': 1, 'outline': [[-73.0094413, 43.7006089], [-73.009398, 43.7006888], [-73.0093953, 43.7006939], [-73.0094038, 43.7006963], [-73.0094121, 43.7006986], [-73.0094187, 43.7007005], [-73.0094431, 43.7007074], [-73.009456, 43.7007111], [-73.0094683, 43.7007146], [-73.009471, 43.7007153], [-73.0094871, 43.7007199], [-73.0094933, 43.7007216], [-73.0095223, 43.7007299], [-73.0095547, 43.70067], [-73.0095683, 43.7006449], [-73.0095678, 43.7006447], [-73.0094413, 43.7006089]]}]
U0,U1,V0,V1=(-5.43, 5.62, -2.4, 7.75)  # footprint bounds in frame (m)
BANDS=[(1.0, 2.9), (4.1, 6.0)]; BAYS_FRONT=5; BAYS_SIDE=3; KIND="rect"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000011000000d5aeaeaf9a4052c0ad646c8dadd9454076a911fa994052c03556ac2bb0d945401c8fbeee994052c0db807456b0d94540525d65129a4052c0cf76966ab0d94540f36b35359a4052c02fade17db0d94540221ee4509a4052c03be5d18db0d94540106b3bb79a4052c05888b3c7b0d9454010b056ed9a4052c0db38bde6b0d9454051b6ed209b4052c0346a1904b1d94540abd0402c9b4052c046a7f809b1d94540f80ec86f9b4052c005148f30b1d94540fe41c9899b4052c0e7ccd13eb1d945404bc56b039c4052c028ea7184b1d945407a01518b9c4052c0e8a4f78dafd9454003e55bc49c4052c0facd69bbaed945400f0643c29c4052c0d04ebcb9aed94540d5aeaeaf9a4052c0ad646c8dadd94540",-73.00946881875,43.70069165)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    u0,u1,v0,v1=U0+0.12,U1-0.12,V0+0.12,V1-0.12
    uc,vc=(u0+u1)/2,(v0+v1)/2
    # massing (footprint-rooted)
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.roof_gable(u0,u1,v0,v1,EAVE,TOTAL,axis='u')


    # porch/veranda massing: 1 level(s), front width fraction 0.24
    for lv in range(1):
        ph=0.35+lv*3.1; pr=min(ph+2.75,EAVE-0.15)
        if FRONT in 'NS':
            pw=(u1-u0)*0.24; pa,pb=uc-pw/2,uc+pw/2; pv=v1 if FRONT=='N' else v0; sgn=1 if FRONT=='N' else -1
            s.box(pa,pb,min(pv,pv+sgn*1.9),max(pv,pv+sgn*1.9),ph-0.35,ph,mat='trim')
            s.box(pa-0.15,pb+0.15,min(pv,pv+sgn*2.05),max(pv,pv+sgn*2.05),pr,pr+0.28,mat='roof')
            for i in range(max(2,int(pw//2.4)+1)):
                s.column(pa+pw*i/max(1,int(pw//2.4)),pv+sgn*1.7,ph,pr,r=0.13)
            s.rail(((pa,pv+sgn*1.8),(pb,pv+sgn*1.8)),ph,ph+0.85,n=max(5,int(pw//0.9)))
        else:
            pw=(v1-v0)*0.24; pa,pb=vc-pw/2,vc+pw/2; pu=u1 if FRONT=='E' else u0; sgn=1 if FRONT=='E' else -1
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
    for h0,h1 in BANDS:  # louvered shutters, front rhythm
        for i in range(front_bays):
            t=(i+0.5)/front_bays; a,b=segs[FRONT]; Lseg=math.hypot(b[0]-a[0],b[1]-a[1])
            for dt in (-0.85/Lseg,0.85/Lseg): s.win(segs[FRONT],t+dt,0.42,h0,h1,'rect',mat='accent')
    # projecting bay window on front facade
    if FRONT=='N': s.box(uc-1.5,uc+1.5,v1,v1+0.85,0.4,min(EAVE-0.6,6.2),mat='wall'); s.box(uc-1.65,uc+1.65,v1-0.05,v1+1.0,min(EAVE-0.6,6.2),min(EAVE-0.6,6.2)+0.35,mat='roof'); s.win(((uc-1.5,v1+0.85),(uc+1.5,v1+0.85)),0.5,1.7,1.1,min(EAVE-1.0,5.4),KIND)
    elif FRONT=='S': s.box(uc-1.5,uc+1.5,v0-0.85,v0,0.4,min(EAVE-0.6,6.2),mat='wall'); s.box(uc-1.65,uc+1.65,v0-1.0,v0+0.05,min(EAVE-0.6,6.2),min(EAVE-0.6,6.2)+0.35,mat='roof'); s.win(((uc+1.5,v0-0.85),(uc-1.5,v0-0.85)),0.5,1.7,1.1,min(EAVE-1.0,5.4),KIND)
    elif FRONT=='E': s.box(u1,u1+0.85,vc-1.5,vc+1.5,0.4,min(EAVE-0.6,6.2),mat='wall'); s.box(u1-0.05,u1+1.0,vc-1.65,vc+1.65,min(EAVE-0.6,6.2),min(EAVE-0.6,6.2)+0.35,mat='roof'); s.win(((u1+0.85,vc-1.5),(u1+0.85,vc+1.5)),0.5,1.7,1.1,min(EAVE-1.0,5.4),KIND)
    else: s.box(u0-0.85,u0,vc-1.5,vc+1.5,0.4,min(EAVE-0.6,6.2),mat='wall'); s.box(u0-1.0,u0+0.05,vc-1.65,vc+1.65,min(EAVE-0.6,6.2),min(EAVE-0.6,6.2)+0.35,mat='roof'); s.win(((u0-0.85,vc+1.5),(u0-0.85,vc-1.5)),0.5,1.7,1.1,min(EAVE-1.0,5.4),KIND)
    # materials / refinement
    s.band(u0,u1,v0,v1,0,0.65,mat='trim',off=0.07)  # foundation/water table
    s.band(u0,u1,v0,v1,EAVE-0.38,EAVE,mat='trim',off=0.1)  # cornice/entablature
    s.chimney(u0+(u1-u0)*0.25,v0+(v1-v0)*0.5,TOTAL-1.6,TOTAL+0.55,w=0.85,mat='wall')
    s.chimney(u0+(u1-u0)*0.75,v0+(v1-v0)*0.5,TOTAL-1.6,TOTAL+0.55,w=0.85,mat='wall')

    # stage-5 fix: pedimented cross-gable over central bay + partitioned wood ell
    s.roof_gable(uc-1.75,uc+1.75,v1-0.3,v1+1.1,6.2,8.1,axis='v')
    s.box(uc-1.85,uc+1.85,v1+0.95,v1+1.12,6.05,6.3,mat='trim')
    s.win(((uc-1.5,v1+1.02),(uc+1.5,v1+1.02)),0.5,0.65,6.45,7.45,'arch')
    for h0,h1 in [(1.15,2.75),(4.25,5.85)]:
        s.win(((uc-1.5,v1+0.86),(uc+1.5,v1+0.86)),0.5,1.0,h0,h1,'rect')
    for i in range(5):  # marble splayed-lintel strips over regular 6/6 front sash
        uu=u0+(u1-u0)*(i+0.5)/5
        for hh in (2.95,6.05): s.box(uu-0.62,uu+0.62,v1-0.02,v1+0.14,hh,hh+0.18,mat='trim')
    # east wood ell: cream clapboard segment, lower gable, partition strip
    s.box(u0-0.04,u0+2.85,v1-0.03,v1+0.09,0,5.55,mat='trim')
    s.box(u0+2.8,u0+3.02,v0,v1+0.1,0,6.0,mat='trim')
    s.roof_gable(u0-0.12,u0+2.95,v0-0.05,v1+0.05,5.55,7.35,axis='u',gable='trim')
    for h0,h1 in [(1.15,2.7),(3.95,5.35)]:
        s.win(((u0+0.25,v1+0.1),(u0+2.6,v1+0.1)),0.5,0.85,h0,h1,'rect')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/total 10.2m from documented stories/roof form in Section 7; Overture height 7.1 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
