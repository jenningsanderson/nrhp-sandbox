#!/usr/bin/env python3
"""Poultney Central School (77000100), Poultney, Rutland County, VT.
Evidence: Poultney Central School: rectangular 2-story brick-veneer, slate hip roof, 72x52 ft, 2-story hip-roofed entrance pavilion (36 ft) center front and rear pavilion, recessed wall panels with brick pilasters/frieze, round-arched entrance + fanlight, slate water table.
Match: Chosen bedb48d8 score 33.1, dist 6.9m, area 462m2; evidence ['dist 6.9m']. Rejected neighbours: b80ec42a (22, 18m), f3b215ce (22, 18m).
Footprint problem: assumptive nearest (6.9m); pavilions inside footprint outline
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 87 deg
(long axis of footprint), front facade on S side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied (pending independent re-judge, no self-score).Stage-5 fix (judge HELD, pending re-judge): Two-story hip-roofed entrance pavilion built at the centre front (round-arched entrance with fanlight, steps) with a matching rear pavilion, recessed-panel pilasters and frieze band across the front, cupola and brick chimneys on the slate hip roof, regular arched sash, and brick darkened against slate/trim; the generic porch slab is superseded by the pavilion."""
import math, sys
from pathlib import Path
REF="77000100"; NAME='Poultney Central School'; GERS="bedb48d8-361a-43ee-ab6e-856878ed5cfb"
ANG=87; EAVE=7.8; TOTAL=11.6; FRONT="S"
WALL=[0.5, 0.24, 0.17, 1]; ROOF=[0.3, 0.33, 0.38, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-73.23458828333334, 43.517748366666666)
FOOTPRINTS=[{'gersId': 'bedb48d8-361a-43ee-ab6e-856878ed5cfb', 'version': 1, 'outline': [[-73.2346367, 43.5178255], [-73.2347232, 43.5178286], [-73.2347336, 43.5176756], [-73.2346799, 43.5176737], [-73.2346818, 43.5176454], [-73.2345102, 43.5176393], [-73.2345081, 43.5176704], [-73.2344524, 43.5176684], [-73.2344424, 43.5178159], [-73.2345297, 43.517819], [-73.2345271, 43.5178574], [-73.2346343, 43.5178612], [-73.2346367, 43.5178255]]}]
U0,U1,V0,V1=(-11.76, 12.29, -11.42, 11.34)  # footprint bounds in frame (m)
BANDS=[(1.2, 3.4), (4.8, 7.0)]; BAYS_FRONT=7; BAYS_SIDE=6; KIND="arch"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d0000003f3ca649044f52c076c4211b48c2454033e774b4054f52c07cf7223548c245406ed113e0054f52c0f5f7ad3143c24540d4e1d7fe044f52c0eabfbd2143c24540dafdcf06054f52c061f6573442c2454005e51137024f52c0ea4f2c0142c245406a09432e024f52c0ba0d0f0643c24540ff9da344014f52c0191648f542c24540ee32b21a014f52c0a6ec99ca47c2454034dcdb88024f52c0ac1f9be447c24540a521f47d024f52c0ec7eba2649c245404541953f044f52c004ef9a4649c245403f3ca649044f52c076c4211b48c24540",-73.23458828333334,43.517748366666666)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    u0,u1,v0,v1=U0+0.12,U1-0.12,V0+0.12,V1-0.12
    uc,vc=(u0+u1)/2,(v0+v1)/2
    # ---- stage 1: footprint lock + massing
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.roof_hip(u0,u1,v0,v1,EAVE,TOTAL,inset=min(u1-u0,v1-v0)*0.32)


    # porch/veranda massing: 1 level(s), front width fraction 0.4
    for lv in range(1):
        ph=0.35+lv*3.1; pr=min(ph+2.75,EAVE-0.15)
        if FRONT in 'NS':
            pw=(u1-u0)*0.4; pa,pb=uc-pw/2,uc+pw/2; pv=v1 if FRONT=='N' else v0; sgn=1 if FRONT=='N' else -1
            s.box(pa,pb,min(pv,pv+sgn*1.9),max(pv,pv+sgn*1.9),ph-0.35,ph,mat='trim')
            s.box(pa-0.15,pb+0.15,min(pv,pv+sgn*2.05),max(pv,pv+sgn*2.05),pr,pr+0.28,mat='roof')
            for i in range(max(2,int(pw//2.4)+1)):
                s.column(pa+pw*i/max(1,int(pw//2.4)),pv+sgn*1.7,ph,pr,r=0.13)
            s.rail(((pa,pv+sgn*1.8),(pb,pv+sgn*1.8)),ph,ph+0.85,n=max(5,int(pw//0.9)))
        else:
            pw=(v1-v0)*0.4; pa,pb=vc-pw/2,vc+pw/2; pu=u1 if FRONT=='E' else u0; sgn=1 if FRONT=='E' else -1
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
    # stage-5 fix: centre entrance pavilion, pilasters/frieze, cupola/chimneys
    s.box(uc-3.3,uc+3.3,v0-1.55,v0+0.1,0,EAVE-0.25,mat='wall')  # entrance pavilion
    s.roof_hip(uc-3.55,uc+3.55,v0-1.8,v0+0.45,EAVE-0.25,TOTAL-0.7,inset=1.9)
    s.win(((uc-3.3,v0-1.63),(uc+3.3,v0-1.63)),0.5,2.0,0.25,3.65,'arch')
    s.win(((uc-1.0,v0-1.66),(uc+1.0,v0-1.66)),0.5,1.25,3.85,4.75,'disc')  # fanlight
    s.win(((uc-3.3,v0-1.63),(uc+3.3,v0-1.63)),0.5,1.15,5.0,6.95,'arch')
    s.steps(((u0,v0-1.55),(u1,v0-1.55)),0.5,w=3.4,top=0.9,n=5)
    s.box(uc-3.0,uc+3.0,v1-0.1,v1+1.3,0,EAVE-0.6,mat='wall')  # rear pavilion
    s.roof_hip(uc-3.25,uc+3.25,v1-0.35,v1+1.55,EAVE-0.6,TOTAL-1.2,inset=1.8)
    for i in range(8):  # recessed-panel pilasters between bays
        px=u0+(u1-u0)*i/7; s.box(px-0.24,px+0.24,v0-0.13,v0+0.03,0.7,EAVE-0.75,mat='trim')
    s.band(u0,u1,v0,v1,EAVE-0.78,EAVE-0.38,mat='trim',off=0.12)  # frieze
    s.band(u0,u1,v0,v1,0,0.85,mat='trim',off=0.11)  # slate water table
    for i in range(7):
        t=(i+0.5)/7
        for h0,h1 in BANDS:
            if i!=3: s.win(fseg,t,0.98,h0,h1,'arch')
    s.walls(uc-1.25,uc+1.25,vc-1.25,vc+1.25,TOTAL-0.75,TOTAL+1.15,mat='trim')  # cupola
    for sg in (((uc-1.33,vc+1.33),(uc+1.33,vc+1.33)),((uc-1.33,vc-1.33),(uc+1.33,vc-1.33)),
               ((uc+1.33,vc-1.33),(uc+1.33,vc+1.33)),((uc-1.33,vc-1.33),(uc-1.33,vc+1.33))):
        s.win(sg,0.5,0.95,TOTAL-0.35,TOTAL+0.85,'arch')
    s.pyramid(uc,vc,1.6,1.6,TOTAL+1.15,TOTAL+2.75)
    for cx in (u0+(u1-u0)*0.24,u0+(u1-u0)*0.76): s.chimney(cx,vc,TOTAL-1.9,TOTAL+0.8,w=1.0,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.8m/total 11.6m from documented stories/roof form in Section 7; Overture height 12.8 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
