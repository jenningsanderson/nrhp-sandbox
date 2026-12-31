#!/usr/bin/env python3
"""Council Ranger Station (92000689), Jct. of US 95 and Whiteley Ave., Council, Idaho.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-tranche1-1).
Ranger Station Feature 1 office (five-building complex; matched building only, rest flagged): one-story gable frame shiplap tin roof, concrete basement, exposed eaves, nine 6/6 sash, central brick chimney, gabled front porch four pillars, rear porch, 24x44ft, white green trim. Photo office view west.
MATCH: Chosen top candidate 5c569a44 (174.2 m2, 0.4 m): west building of the ranger-station complex by US 95/Whiteley Ave; 17.9x9.7 m envelope is porch-inclusive around the documented Feature 1 office core (24x44 ft = 7.3x13.4 m, front+rear porches modelled). Rejected e1fab813 (250.8 m2, 10.3 m, garage-scale), fea8e857 (65.3 m2, 13.8 m, oil-house-scale) and cfd01a54 (127.8 m2, 17.1 m). Features 2-5 not modelled. Re-root fix 2026-12-30: previous footprint was selected from buggy match candidates (~80-140 m SE of the NRHP point); corrected match data (true score/distM) used here. Chosen GERS `5c569a44-1ad7-4bf0-9961-3c28a4409035` v4, score 39.6, dist 0.4 m, area 174.2 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-116.432241500, 44.730452000), never the NRHP point.
Frame: u width 17.9m at 90deg, v depth 9.7m, front facade at +v; model centre offset OU=0.0 OV=0.0 within footprint envelope.
Anchor = footprint ring vertex-mean (-116.432241500, 44.730452000), never the NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92000689"; NAME="Council Ranger Station"; GERS="5c569a44-1ad7-4bf0-9961-3c28a4409035"
ANG=90; EAVE=3.4; TOTAL=5.6; W=17.9; D=9.7
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.45, 0.44, 0.43, 1]; ACCENT=[0.25, 0.42, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-116.432241500,44.730452000)
FOOTPRINTS=[
 {'gersId': '5c569a44-1ad7-4bf0-9961-3c28a4409035', 'version': 4, 'outline': [[-116.432303, 44.730533], [-116.432303, 44.730371], [-116.43218, 44.730371], [-116.43218, 44.730533], [-116.432303, 44.730533]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009dbd33daaa1b5dc00bd3f71a825d46409dbd33daaa1b5dc0317903cc7c5d46400f7f4dd6a81b5dc0317903cc7c5d46400f7f4dd6a81b5dc00bd3f71a825d46409dbd33daaa1b5dc00bd3f71a825d4640",-116.432241500,44.730452000)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0))  # stage-5: openings offset outward from model centre, not envelope centroid
    # Stage-5: documented 24x44ft office core in porch-inclusive envelope; white shiplap, green trim only.
    s.walls(-6.7,6.7,-4.0,3.3,0,EAVE)
    s.roof_gable(-6.7,6.7,-4.0,3.3,EAVE,TOTAL,axis='u',over=0.45)
    fr=((-6.7,3.3),(6.7,3.3)); bk=((6.7,-4.0),(-6.7,-4.0))
    lf=((-6.7,-4.0),(-6.7,3.3)); rt=((6.7,3.3),(6.7,-4.0))
    for t in (0.14,0.3,0.7,0.86): s.win(fr,t,0.92,1.15,2.75,mat='roof')  # 6/6 sash, glass not green
    s.win(fr,0.5,1.12,0.35,2.65,'door',mat='accent')  # green-trim door
    for seg in (lf,rt):
        for t in (0.3,0.7): s.win(seg,t,0.92,1.15,2.75,mat='roof')
    for t in (0.22,0.5,0.78): s.win(bk,t,0.92,1.15,2.75,mat='roof')
    # Gabled front porch on four pillars, deck + beam, proper gable.
    s.box(-2.6,2.6,3.3,4.85,0,0.35,mat='trim')
    s.roof_gable(-2.6,2.6,3.3,4.85,3.0,3.85,axis='v',over=0.2)
    s.box(-2.6,2.6,4.55,4.85,2.72,3.0,mat='accent')
    for u in (-2.3,-0.78,0.78,2.3): s.column(u,4.65,0.35,2.85,0.12,mat='accent')
    s.steps(fr,0.5,w=2.4,top=0.35,n=3)
    s.box(-1.6,1.6,-4.85,-4.0,2.65,2.88,mat='roof')  # rear porch shed
    s.box(-1.6,1.6,-4.85,-4.0,0,0.3,mat='trim')
    for u in (-1.35,1.35): s.column(u,-4.65,0.3,2.65,0.1,mat='accent')
    s.chimney(0,0,TOTAL-1.2,TOTAL+0.65,0.72)  # central brick chimney
    s.band(-6.7,6.7,-4.0,3.3,0,0.5,mat='trim',off=0.05)      # concrete basement, not green
    s.band(-6.7,6.7,-4.0,3.3,EAVE-0.28,EAVE-0.05,mat='accent',off=0.06)  # green eave trim
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
