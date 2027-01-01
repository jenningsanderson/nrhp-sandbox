#!/usr/bin/env python3
"""Brantley County Courthouse (95000712), 117 Brantley St., Nahunta.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ga3). 1930 T.J. Darling, two-story brick Colonial Revival, hipped asphalt-shingled roof, brick foundation, front/rear central entrance bay projected with recessed adjacent bays and outer bays flush; front bay gable-front roof, clock, small tower, second-story arched french doors + balcony, recessed arched entrance double doors semi-elliptical fanlight; rear identical minus clock/tower; paired 1/1 windows stone lintels/stools; 1978 one-story east/west wings hipped roofs. Photos 1-6 viewed (front with cupola/clock, rear parking elevation). Front assumed south (-v).
MATCH: score 56.8, dist 8.2m, name-sim 1.00 exact, margin 49.2; footprint decomposes cleanly main 29.0x14.9m + wings to 47.7m total. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="95000712"; NAME="Brantley County Courthouse"; GERS="e7f8aea9-8b2f-4d76-aa2e-9e5afcaadb42"
ANCHOR=(-81.98155314,31.20300895)
FOOTPRINTS=[{'gersId': 'e7f8aea9-8b2f-4d76-aa2e-9e5afcaadb42', 'version': 2, 'outline': [[-81.9813972, 31.2029741], [-81.9812871, 31.202989], [-81.9813079, 31.2031012], [-81.9814184, 31.2030862], [-81.9814201, 31.2030954], [-81.9817196, 31.2030547], [-81.9817171, 31.2030414], [-81.9818017, 31.2030299], [-81.9817813, 31.2029195], [-81.9816969, 31.2029309], [-81.9816953, 31.2029222], [-81.9813951, 31.2029629], [-81.9813972, 31.2029741]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000b4983336cf7e54c05e6f511cf6333f40269f6868cd7e54c09f724c16f7333f409d73a6bfcd7e54c042c7b370fe333f4054ec1e8fcf7e54c0d8440b75fd333f40c5484096cf7e54c0d1f7640ffe333f40e7f5717ed47e54c091cc8f64fb333f40229bf573d47e54c0ebbb6c85fa333f40102accd6d57e54c0339c7cc4f9333f40c2d43b81d57e54c07e384888f2333f406a053c1fd47e54c00cd98a47f3333f40c3088618d47e54c0e3a194b5f2333f4019bd642dcf7e54c023cd6960f5333f40b4983336cf7e54c05e6f511cf6333f40",-81.98155314,31.20300895)
ANG=9; EAVE=7.6; TOTAL=12.6  # stage-5: taller clock tower/cupola per photo 1
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-14.9,14.1,-6.4,6.4
WALL=[0.48,0.24,0.19,1]; ROOF=[0.33,0.3,0.28,1]; ACCENT=[0.86,0.83,0.76,1]; TEXTURE="brick"
F=((U0,V0),(U1,V0)); Bk=((U1,V1),(U0,V1)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: two-story Colonial Revival main block, projected central bays front/rear, 1978 one-story east/west wings
    s.walls(U0,U1,V0,V1,0,EAVE); s.walls(-3.2,3.2,-7.45,V0,0,EAVE); s.walls(-3.2,3.2,V1,7.5,0,EAVE)
    # stage-5: outer two bays projected flush with centre, adjacent bays recessed at V0/V1 (front+rear)
    s.walls(U0,-7.5,-7.45,V0,0,EAVE); s.walls(7.0,U1,-7.45,V0,0,EAVE)
    s.walls(U0,-7.5,V1,7.5,0,EAVE); s.walls(7.0,U1,V1,7.5,0,EAVE)
    for a,b,c,d in ((U0,-7.5,-7.45,V0),(7.0,U1,-7.45,V0),(U0,-7.5,V1,7.5),(7.0,U1,V1,7.5)):
        s.roof_hip(a,b,c,d,EAVE,8.7,1.6,over=0.25)  # caps over projected outer bays, tying into main hip
    s.walls(U1,24.7,-6.1,6.4,0,3.8); s.walls(-23.0,U0,-6.4,6.0,0,3.8)
    s.roof_hip(U0,U1,V0,V1,EAVE,10.0,7.0,over=0.4)
    s.roof_hip(U1,24.7,-6.1,6.4,3.8,5.6,5.0,over=0.3); s.roof_hip(-23.0,U0,-6.4,6.0,3.8,5.6,5.0,over=0.3)
    # === STAGE2 ===
    Cf=((-3.2,-7.45),(3.2,-7.45)); Cb=((3.2,7.5),(-3.2,7.5))
    s.win(Cf,0.5,1.9,0.2,3.2,'arch'); s.win(Cf,0.5,1.5,4.3,6.9,'arch')  # recessed arch entry, arched french doors
    s.win(Cb,0.5,1.9,0.2,3.2,'arch'); s.win(Cb,0.5,1.5,4.3,6.9,'arch')
    # paired 1/1 windows (stage-5: split pairs, outer pairs on projected faces, adjacent pairs recessed, stone lintels/stools)
    for seg,ts,dt in ((((U0,-7.45),(-7.5,-7.45)),(0.274,0.784),0.055),(((7.0,-7.45),(U1,-7.45)),(0.183,0.714),0.058),
                   (((-7.5,7.5),(U0,7.5)),(0.216,0.726),0.055),(((U1,7.5),(7.0,7.5)),(0.286,0.817),0.058),
                   (F,(0.33,0.67),0.014),(Bk,(0.33,0.67),0.014)):
        for t in ts:
            for h0,h1 in ((1.0,3.3),(4.5,6.9)):
                s.win(seg,t-dt,0.62,h0,h1); s.win(seg,t+dt,0.62,h0,h1)
    for seg in (Lf,Rt):
        for t in (0.3,0.7): s.win(seg,t,1.4,1.0,3.3); s.win(seg,t,1.4,4.5,6.9)
    for seg in (((U1,-6.1),(24.7,-6.1)),((24.7,6.4),(U1,6.4)),((-23.0,-6.4),(U0,-6.4)),((U0,6.0),(-23.0,6.0))):
        for t in (0.25,0.55,0.85): s.win(seg,t,1.3,0.9,3.0)
    # === STAGE3 ===
    s.roof_gable(-3.2,3.2,-7.45,-4.5,EAVE,9.4,axis='v',over=0.25)  # gable-front entrance bay
    s.roof_gable(-3.2,3.2,4.5,7.5,EAVE,9.4,axis='v',over=0.25)
    s.win(Cf,0.5,0.85,7.9,8.75,'disc')  # clock in front gable
    # clock tower/cupola enlarged to photo-1 silhouette (stage-5): square louvered stage, pyramidal cap, finial
    s.box(-1.05,1.05,-1.05,1.05,9.3,11.05,mat='trim')
    for seg in (((-1.05,-1.05),(1.05,-1.05)),((1.05,1.05),(-1.05,1.05)),((-1.05,1.05),(-1.05,-1.05)),((1.05,-1.05),(1.05,1.05))):
        s.win(seg,0.5,0.85,9.65,10.75,'arch')
    s.box(-1.25,1.25,-1.25,1.25,11.05,11.25,mat='trim'); s.cone(0,0,1.35,11.25,12.35,mat='roof',seg=4)
    s.cyl(0,0,0.09,12.35,TOTAL,mat='trim')  # finial
    s.box(-1.5,1.5,-8.15,-7.45,3.85,4.05,mat='trim'); s.rail(((-1.5,-8.1),(1.5,-8.1)),4.05,4.85,n=7)  # balcony
    s.band(U0,U1,V0,V1,7.25,7.6,mat='trim',off=0.09); s.band(U0,U1,V0,V1,3.85,4.05,mat='trim',off=0.05)
    s.steps(Cf,0.5,w=3.0,top=0.4,n=2)
    # === STAGE5 fix (f-ga3, judge largest discrepancy) folded in above ===
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m, main ridge 10.0m, cupola total 11.8m from form + photo proportion; Overture height 6.69m noted.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
