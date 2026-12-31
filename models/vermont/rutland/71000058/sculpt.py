#!/usr/bin/env python3
"""Castleton Medical College Building (71000058), Castleton, Rutland County, VT.
Evidence: 1821 Castleton Medical College (Old Chapel): large 2-story wood timber frame, clapboard, 50x30 ft, large cupola/skylight turret for a bell; wings removed, moved c.200 yards for campus building.
Match: Chosen fae17ff3 score 0.0, dist 85.0m, area 212m2, named 'Old Chapel'; evidence ["reassigned named footprint 'Old Chapel' (the moved medical college building)"]. Rejected neighbours: 22893567 (15, 214m), 015bf5f2 (14, 272m), a63a469b (14, 163m).
Footprint problem: reassigned named footprint 'Old Chapel'; NRHP point is at original/campus location, named candidates rejected as other campus buildings
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 14 deg
(long axis of footprint), front facade on S side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied (pending independent re-judge, no self-score).Stage-5 fix (judge HELD, pending re-judge): Large cupola/skylight turret rebuilt at scale (glazed arch openings on all four faces, entablature band, pyramidal cap and finial), generic porch replaced in reading by a pedimented centre entry, regular five-bay front and three-bay side sash, trim corner boards and foundation band so the white clapboard Old Chapel reads; reassigned named-footprint identity remains flagged."""
import math, sys
from pathlib import Path
REF="71000058"; NAME='Castleton Medical College Building'; GERS="fae17ff3-fb6b-403f-a0bb-e06d72f58d29"
ANG=14; EAVE=6.6; TOTAL=9.6; FRONT="S"
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.3, 0.33, 0.38, 1]; ACCENT=[0.18, 0.22, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-73.1779987, 43.61061001666667)
FOOTPRINTS=[{'gersId': 'fae17ff3-fb6b-403f-a0bb-e06d72f58d29', 'version': 1, 'outline': [[-73.1781384, 43.6106621], [-73.1781085, 43.6105733], [-73.1779771, 43.6105965], [-73.1779637, 43.6105568], [-73.1778806, 43.6105714], [-73.1779239, 43.6107], [-73.1781384, 43.6106621]]}]
U0,U1,V0,V1=(-9.57, 8.26, -6.44, 8.31)  # footprint bounds in frame (m)
BANDS=[(1.1, 2.9), (4.0, 5.8)]; BAYS_FRONT=5; BAYS_SIDE=3; KIND="rect"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000005a8a9a9e664b52c00e34fa2c2ace4540efa83121664b52c0c8a7114427ce4540f7fb0ffa634b52c0aa46af0628ce454003d8dbc1634b52c0da2ca8b926ce4540f1e54f65624b52c0bc6f213427ce454050ebec1a634b52c067d5e76a2bce45405a8a9a9e664b52c00e34fa2c2ace4540",-73.1779987,43.61061001666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    u0,u1,v0,v1=U0+0.12,U1-0.12,V0+0.12,V1-0.12
    uc,vc=(u0+u1)/2,(v0+v1)/2
    # ---- stage 1: footprint lock + massing
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.roof_gable(u0,u1,v0,v1,EAVE,TOTAL,axis='u')

    # cupola/belvedere massing
    h=3.2
    s.walls(uc-1.7,uc+1.7,vc-1.7,vc+1.7,TOTAL-0.6,TOTAL-0.4+h)
    s.win(((uc-1.7,vc+1.7),(uc+1.7,vc+1.7)),0.5,1.2,TOTAL-0.1,TOTAL-0.7+h,'arch')
    s.pyramid(uc,vc,2.0,2.0,TOTAL-0.4+h,TOTAL-0.4+h+1.7)
    # porch/veranda massing: 1 level(s), front width fraction 0.3
    for lv in range(1):
        ph=0.35+lv*3.1; pr=min(ph+2.75,EAVE-0.15)
        if FRONT in 'NS':
            pw=(u1-u0)*0.3; pa,pb=uc-pw/2,uc+pw/2; pv=v1 if FRONT=='N' else v0; sgn=1 if FRONT=='N' else -1
            s.box(pa,pb,min(pv,pv+sgn*1.9),max(pv,pv+sgn*1.9),ph-0.35,ph,mat='trim')
            s.box(pa-0.15,pb+0.15,min(pv,pv+sgn*2.05),max(pv,pv+sgn*2.05),pr,pr+0.28,mat='roof')
            for i in range(max(2,int(pw//2.4)+1)):
                s.column(pa+pw*i/max(1,int(pw//2.4)),pv+sgn*1.7,ph,pr,r=0.13)
            s.rail(((pa,pv+sgn*1.8),(pb,pv+sgn*1.8)),ph,ph+0.85,n=max(5,int(pw//0.9)))
        else:
            pw=(v1-v0)*0.3; pa,pb=vc-pw/2,vc+pw/2; pu=u1 if FRONT=='E' else u0; sgn=1 if FRONT=='E' else -1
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
    s.steps(segs[FRONT],0.5,w=2.6,top=0.75,n=4)
    fseg={'N':((u0,v1+0.08),(u1,v1+0.08)),'S':((u0,v0-0.08),(u1,v0-0.08)),'E':((u1+0.08,v0),(u1+0.08,v1)),'W':((u0-0.08,v0),(u0-0.08,v1))}[FRONT]
    # stage-5 fix: large glazed cupola turret, pedimented entry, regular sash
    s.walls(uc-2.25,uc+2.25,vc-2.25,vc+2.25,TOTAL-0.9,TOTAL+2.35,mat='trim')
    for sg in (((uc-2.33,vc+2.33),(uc+2.33,vc+2.33)),((uc-2.33,vc-2.33),(uc+2.33,vc-2.33)),
               ((uc+2.33,vc-2.33),(uc+2.33,vc+2.33)),((uc-2.33,vc-2.33),(uc-2.33,vc+2.33))):
        s.win(sg,0.5,1.7,TOTAL-0.35,TOTAL+1.95,'arch')
    s.band(uc-2.25,uc+2.25,vc-2.25,vc+2.25,TOTAL+2.0,TOTAL+2.38,mat='trim',off=0.13)
    s.pyramid(uc,vc,2.65,2.65,TOTAL+2.35,TOTAL+4.35)
    s.cone(uc,vc,0.22,TOTAL+4.3,TOTAL+5.15,seg=8)  # finial
    s.roof_gable(uc-2.1,uc+2.1,v0-2.2,v0+0.1,3.25,4.45,axis='v',gable='trim')
    s.win(fseg,0.5,1.55,0.2,2.9,'door')
    for i in range(5):
        if i!=2: s.win(fseg,(i+0.5)/5,0.92,1.05,2.9,'rect')
        s.win(fseg,(i+0.5)/5,0.92,4.0,5.85,'rect')
    for sg in (((u1+0.08,v0),(u1+0.08,v1)),((u0-0.08,v0),(u0-0.08,v1))):
        for i in range(3):
            for h0,h1 in BANDS: s.win(sg,(i+0.5)/3,0.88,h0,h1,'rect')
    for cx in (u0+0.14,u1-0.14): s.box(cx-0.14,cx+0.14,v0-0.12,v0+0.04,0,EAVE,mat='trim')
    s.band(u0,u1,v0,v1,0,0.7,mat='trim',off=0.11)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6m/total 9.6m from documented stories/roof form in Section 7; Overture height 13.7 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
