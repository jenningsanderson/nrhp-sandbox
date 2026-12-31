#!/usr/bin/env python3
"""Noon, A. S., Building (85001871), 246 Grande, Nogales.
Evidence: NPS nomination Text (Section 7/form) read + Photos PDF viewed, cache-az2-1. 1915-16 A.S. Noon Building 2 stories 100x40ft, reinforced-concrete frame brick curtain/stucco, flat parapet, grouped 1/1 windows, six symmetrical storefronts recessed central/corner entries; photo long facade paired upper windows over storefronts. Footprint 80.9x18m/933m2 is merged strip; modelled documented 30.5x12.2m block offset toward NRHP point end, openings on modelled walls only.
MATCH: GERS f4dfb810-45ea-47c0-a662-b80a57080b58 v1 score 36.2 dist 3.8m area 933.3m2 margin 8.8; ['dist 3.8m']. Anchor=footprint ring vertex-mean, never NRHP point [-110.94030458299994, 31.336311631000058].
Frame: u front width 30.5m at -108.6deg, v depth 12.2m, front +v, centre offset (-22,3). No generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="85001871"; NAME='Noon, A. S., Building'; GERS="f4dfb810-45ea-47c0-a662-b80a57080b58"
ANG=-108.6; EAVE=7.0; TOTAL=7.5; W=30.5; D=12.2; CU=-22; CV=3
WALL=[0.78, 0.7, 0.6, 1]; ROOF=[0.45, 0.44, 0.45, 1]; ACCENT=[0.3, 0.27, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-110.94053687,31.33611923)
FOOTPRINTS=[{'gersId': 'f4dfb810-45ea-47c0-a662-b80a57080b58', 'version': 1, 'outline': [[-110.9402872, 31.3364133], [-110.9404572, 31.3364882], [-110.9407275, 31.3357965], [-110.9406756, 31.3357789], [-110.9402872, 31.3364133]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003c365daa2dbc5bc07f70992e1f563f406a52657330bc5bc06b7d361724563f40a9bc1de134bc5bc07c9c69c2f6553f404b896e0734bc5bc0d62f229bf5553f403c365daa2dbc5bc07f70992e1f563f40",-110.94053687,31.33611923)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE-0.18,EAVE,mat='roof'); s.band(U0,U1,V0,V1,EAVE-0.55,EAVE+0.25,mat='wall',off=0.08)
    # openings on modelled walls (segments F/Bk/Lf/Rt are modelled rect, not footprint bbox)
    for i in range(6):
     t=.09+i*.155; s.win(F,t,2.4,0.5,3.1)
     # stage-5: paired/grouped upper windows over each storefront (photo), not singles
     s.win(F,t-0.026,0.72,4.1,6.3); s.win(F,t+0.026,0.72,4.1,6.3)
    s.win(F,.5,1.6,0.2,3.1,'door')
    # distinct recessed corner entry at the right end bay
    s.box(U1-1.7,U1-0.15,V1-0.55,V1+0.12,0,3.25,mat='accent')
    s.win(F,.955,1.15,0.15,3.0,'arch')
    s.box(U1-1.85,U1,V1,V1+0.35,3.25,3.5,mat='trim')
    for t in (.3,.65):
        s.win(Rt,t-0.04,0.72,4.1,6.3); s.win(Rt,t+0.04,0.72,4.1,6.3)
        s.win(Rt,t,1.8,0.5,3.0); s.win(Lf,t,1.0,4.1,6.3)
    for i in range(5): s.win(Bk,.15+i*.17,1.0,4.1,6.2)
    # features/materials refinement
    s.band(U0,U1,V0,V1,6.6,7.15,mat='trim',off=0.12); s.band(U0,U1,V0,V1,3.3,3.55,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 7.5m from nomination form/photo proportion"+(" and Overture height" if False else "")+"; inference flagged in README.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
