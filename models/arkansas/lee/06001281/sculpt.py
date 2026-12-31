#!/usr/bin/env python3
"""Marianna Waterworks (06001281), 252 US 79, Marianna, Arkansas.
Evidence: 1937 PWA Waterworks Department Office (contributing building modelled; aeration/clear wells/wheel/well house not in footprint): rectangular 3-section stair-step plan rising south to north, short south facade with double doors, 4/4 windows, MARIANNA WATER DEPT inscription, flat parapet south section, 2-story middle, 2.5-story north gable section, Classical Revival brick. Photo in Text PDF viewed (SW view, awnings east); Photos PDF placeholder.
MATCH: Nearest 9792cddf score 19.4, dist 20.6m (<=25m assumptive), 132.5m2, 9.2x14.4m N-S long plan directly north of NPS point on US 79, fits office photo length/3-section plan; next candidates 21.8m/25.7m are other waterworks structures. identity_held assumptive.
Frame: u width 9.2m at 0deg, v depth 14.4m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="06001281"; NAME="Marianna Waterworks"; GERS="9792cddf-9bb0-4e58-84ff-98e276ef14fd"
ANG=0; EAVE=3.6; TOTAL=8.2; W=9.2; D=14.4
WALL=[0.5, 0.3, 0.24, 1]; ROOF=[0.4, 0.42, 0.45, 1]; ACCENT=[0.2, 0.24, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-90.76562000,34.77716183)
FOOTPRINTS=[
 {'gersId': '9792cddf-9bb0-4e58-84ff-98e276ef14fd', 'version': 4, 'outline': [[-90.7656686, 34.7772277], [-90.7656722, 34.7770978], [-90.7655714, 34.7770959], [-90.7655678, 34.7772259], [-90.7656686, 34.7772277]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000be24dfb600b156c0cc8580327c634140359df8c500b156c09365d2f07763414030702f1fffb056c0872de2e077634140b9f71510ffb056c0550d67237c634140be24dfb600b156c0cc8580327c634140",-90.76562000,34.77716183)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,-2.4,0,3.6); s.box(-W2,W2,-D2,-2.4,3.6,4.0,mat='trim')
    s.walls(-W2,W2,-2.4,2.6,0,6.4); s.roof_gable(-W2,W2,-2.4,2.6,6.4,7.4,axis='v',over=0.25)
    s.walls(-W2,W2,2.6,D2,0,7.0); s.roof_gable(-W2,W2,2.6,D2,7.0,8.2,axis='u',over=0.25)
    F=((W2,-D2),(-W2,-D2)); E=((W2,-D2),(W2,D2)); Wf=((-W2,D2),(-W2,-D2))
    s.win(F,0.5,1.7,0.2,3.0,'door'); s.win(F,0.18,0.95,1.1,2.9); s.win(F,0.82,0.95,1.1,2.9)
    for t in (0.12,0.24,0.36): s.win(E,t,0.95,1.1,2.9)
    s.win(E,0.42,1.7,0.2,3.0,'door')
    for t in (0.55,0.68): s.win(E,t,0.95,1.1,2.9); s.win(E,t,0.95,4.2,5.9)
    for t in (0.3,0.45,0.6,0.8): s.win(Wf,t,0.95,1.1,2.9)
    s.win(((-W2,D2),(W2,D2)),0.75,0.95,4.5,6.2)
    s.box(-3.4,3.4,-D2-0.12,-D2,3.05,3.5,mat='trim')
    s.band(-W2,W2,-D2,-2.4,3.35,3.65,mat='trim',off=0.08)
    for v in (-5.6,-3.6): s.roof_shed_u(W2,W2+1.1,v-0.8,v+0.8,3.25,2.75)
    s.steps(((W2,-D2),(-W2,-D2)),0.5,w=2.4,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 8.2m from nomination form, story count and photo/text proportion; Overture height not used as truth.",photo_credit="NRHP nomination Text PDF (Photos PDF placeholder)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
