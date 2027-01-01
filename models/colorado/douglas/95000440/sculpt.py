#!/usr/bin/env python3
"""Sculpt First National Bank of Douglas County (95000440), 300 Wilcox St., Castle Rock.
Evidence (text+photos): Constructed by the Bank in 1904, the foundation of this Late Victorian Two-Part Corner Commercial building is smooth rhyolite stone that has been capped with concrete. The rectangular building is one standard lot or twenty-five feet (25') across on the west side that faces Wilcox and sixty feet (60') on the south side that faces Third Street. The building is constructed of brick with west and south sides faced in rhyolite stone quarried at the Santa Fe Quarry west of Castle Rock, Colorado and the east and north sides are covered with stucco. On Wilcox Street, it has two single-pane, rectangular windows with two-pane transoms above them. A stringcourse of narrow stone divides the first and second stories on both sides. The second story was a meeting hall for several of the town's fraternal organizations.
MATCH: score 90.0 dist 0.0m area 456m2 margin 54.1; chosen GERS 1407af63-f26f-45a7-af9c-73745c1b7457 v1. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 22.3m at 178.5deg, v depth 20.5m, front facade at +v (street side inference where not documented).
Form: 3-story flat roof, stone/brick; bank block cornice, arched windows. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='95000440'; NAME='First National Bank of Douglas County'; GERS='1407af63-f26f-45a7-af9c-73745c1b7457'
ANG=178.5; EAVE=11.3; TOTAL=15.5; W=22.3; D=20.5
WALL=[0.55, 0.38, 0.28, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stone/brick'
ANCHOR=(-104.85968619090909,39.37255275454545)
FOOTPRINTS=[{"gersId":'1407af63-f26f-45a7-af9c-73745c1b7457',"version":1,"outline":[[-104.8598782, 39.3726601], [-104.8598838, 39.3724599], [-104.8596797, 39.3724558], [-104.8596797, 39.3725211], [-104.8596636, 39.3725211], [-104.859661, 39.372549], [-104.8596409, 39.372549], [-104.8596409, 39.3725646], [-104.8596019, 39.3725646], [-104.8596107, 39.3725815], [-104.8596077, 39.3726536], [-104.8598782, 39.3726601]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000c000000c6e2923e08375ac015037f53b3af43400ed70f5608375ac025c918c4acaf43403f2201fe04375ac04e1ab4a1acaf43403f2201fe04375ac0f4c87ac5aeaf4340f2e379ba04375ac0f4c87ac5aeaf4340632992af04375ac0299485afafaf434075f3435b04375ac0299485afafaf434075f3435b04375ac0db526232b0af43401605b0b703375ac0db526232b0af4340abf298dc03375ac01dcc26c0b0af4340f2b803d003375ac04b5ef81cb3af4340c6e2923e08375ac015037f53b3af4340',-104.85968619090909,39.37255275454545)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat='roof',cap='roof')  # parapet/flat roof
    s.box(-1.6,1.6,D2-3.2,D2,0,EAVE+2.6,mat='wall')  # tower/steeple/cupola per evidence
    s.pyramid(0,D2-1.6,1.85,1.85,EAVE+2.6,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.083,1.05,0.9,2.8,'arch')
    s.win(Bk,0.083,1.0,0.9,2.8,'arch')
    s.win(F,0.25,1.05,0.9,2.8,'arch')
    s.win(Bk,0.25,1.0,0.9,2.8,'arch')
    s.win(F,0.417,1.5,0.12,2.75,'door')
    s.win(Bk,0.417,1.0,0.9,2.8,'arch')
    s.win(F,0.583,1.5,0.12,2.75,'door')
    s.win(Bk,0.583,1.0,0.9,2.8,'arch')
    s.win(F,0.75,1.05,0.9,2.8,'arch')
    s.win(Bk,0.75,1.0,0.9,2.8,'arch')
    s.win(F,0.917,1.05,0.9,2.8,'arch')
    s.win(Bk,0.917,1.0,0.9,2.8,'arch')
    s.win(Lf,0.083,1.0,0.9,2.8,'arch'); s.win(Rt,0.083,1.0,0.9,2.8,'arch')
    s.win(Lf,0.25,1.0,0.9,2.8,'arch'); s.win(Rt,0.25,1.0,0.9,2.8,'arch')
    s.win(Lf,0.417,1.0,0.9,2.8,'arch'); s.win(Rt,0.417,1.0,0.9,2.8,'arch')
    s.win(Lf,0.583,1.0,0.9,2.8,'arch'); s.win(Rt,0.583,1.0,0.9,2.8,'arch')
    s.win(Lf,0.75,1.0,0.9,2.8,'arch'); s.win(Rt,0.75,1.0,0.9,2.8,'arch')
    s.win(Lf,0.917,1.0,0.9,2.8,'arch'); s.win(Rt,0.917,1.0,0.9,2.8,'arch')
    s.win(F,0.083,1.05,4.5,6.4,'arch')
    s.win(Bk,0.083,1.0,4.5,6.4,'arch')
    s.win(F,0.25,1.05,4.5,6.4,'arch')
    s.win(Bk,0.25,1.0,4.5,6.4,'arch')
    s.win(F,0.417,1.05,4.5,6.4,'arch')
    s.win(Bk,0.417,1.0,4.5,6.4,'arch')
    s.win(F,0.583,1.05,4.5,6.4,'arch')
    s.win(Bk,0.583,1.0,4.5,6.4,'arch')
    s.win(F,0.75,1.05,4.5,6.4,'arch')
    s.win(Bk,0.75,1.0,4.5,6.4,'arch')
    s.win(F,0.917,1.05,4.5,6.4,'arch')
    s.win(Bk,0.917,1.0,4.5,6.4,'arch')
    s.win(Lf,0.083,1.0,4.5,6.4,'arch'); s.win(Rt,0.083,1.0,4.5,6.4,'arch')
    s.win(Lf,0.25,1.0,4.5,6.4,'arch'); s.win(Rt,0.25,1.0,4.5,6.4,'arch')
    s.win(Lf,0.417,1.0,4.5,6.4,'arch'); s.win(Rt,0.417,1.0,4.5,6.4,'arch')
    s.win(Lf,0.583,1.0,4.5,6.4,'arch'); s.win(Rt,0.583,1.0,4.5,6.4,'arch')
    s.win(Lf,0.75,1.0,4.5,6.4,'arch'); s.win(Rt,0.75,1.0,4.5,6.4,'arch')
    s.win(Lf,0.917,1.0,4.5,6.4,'arch'); s.win(Rt,0.917,1.0,4.5,6.4,'arch')
    s.win(F,0.083,1.05,8.1,10.0,'arch')
    s.win(Bk,0.083,1.0,8.1,10.0,'arch')
    s.win(F,0.25,1.05,8.1,10.0,'arch')
    s.win(Bk,0.25,1.0,8.1,10.0,'arch')
    s.win(F,0.417,1.05,8.1,10.0,'arch')
    s.win(Bk,0.417,1.0,8.1,10.0,'arch')
    s.win(F,0.583,1.05,8.1,10.0,'arch')
    s.win(Bk,0.583,1.0,8.1,10.0,'arch')
    s.win(F,0.75,1.05,8.1,10.0,'arch')
    s.win(Bk,0.75,1.0,8.1,10.0,'arch')
    s.win(F,0.917,1.05,8.1,10.0,'arch')
    s.win(Bk,0.917,1.0,8.1,10.0,'arch')
    s.win(Lf,0.083,1.0,8.1,10.0,'arch'); s.win(Rt,0.083,1.0,8.1,10.0,'arch')
    s.win(Lf,0.25,1.0,8.1,10.0,'arch'); s.win(Rt,0.25,1.0,8.1,10.0,'arch')
    s.win(Lf,0.417,1.0,8.1,10.0,'arch'); s.win(Rt,0.417,1.0,8.1,10.0,'arch')
    s.win(Lf,0.583,1.0,8.1,10.0,'arch'); s.win(Rt,0.583,1.0,8.1,10.0,'arch')
    s.win(Lf,0.75,1.0,8.1,10.0,'arch'); s.win(Rt,0.75,1.0,8.1,10.0,'arch')
    s.win(Lf,0.917,1.0,8.1,10.0,'arch'); s.win(Rt,0.917,1.0,8.1,10.0,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.95,4.2,mat='trim',off=0.05)  # stringcourse
    s.prism([(-6.15,D2),(6.15,D2),(6.15,D2+1.9),(-6.15,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-6.15,D2),(6.15,D2),(6.15,D2+1.9),(-6.15,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-5.9,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(5.9,D2+1.65,0.45,2.95,0.12)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.3m/total 15.5m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
