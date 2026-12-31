#!/usr/bin/env python3
"""Pacific and Idaho Northern Railroad Depot (78001042), U.S. 95, New Meadows, Idaho.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-tranche1-1).
Two-story brick Italianate depot, bracketed hipped roof, round-arched south entry, one-story freight office west, roofed platform north by tracks, bracketed roofs, centered triangular dormer. Photo rear from southeast three arches. Main+freight wing modelled.
MATCH: Chosen top candidate 65f86eb8 (554.2 m2, 12.5 m): long N-S depot outline (15.5x40.6 m) west of S Commercial Ave, matching main two-story block + west freight office + north platform; build re-split along the long axis (main south, freight north-west, platform north), south arched entry kept. Rejected 678fa900 (42.0 m2, 25.2 m) and 5617e25a (240.1 m2 round outline, 30.9 m). Re-root fix 2026-12-30: previous footprint was selected from buggy match candidates (~80-140 m SE of the NRHP point); corrected match data (true score/distM) used here. Chosen GERS `65f86eb8-8aa7-4339-8192-630acc9b59df` v2, score 27.5, dist 12.5 m, area 554.2 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-116.287908775, 44.970495700), never the NRHP point.
Frame: u width 15.5m at 180deg, v depth 40.6m, front facade at +v; model centre offset OU=0.0 OV=-2.3 within footprint envelope.
Anchor = footprint ring vertex-mean (-116.287908775, 44.970495700), never the NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001042"; NAME="Pacific and Idaho Northern Railroad Depot"; GERS="65f86eb8-8aa7-4339-8192-630acc9b59df"
ANG=180; EAVE=6.6; TOTAL=9.0; W=15.5; D=40.6
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.45, 0.44, 0.43, 1]; ACCENT=[0.85, 0.82, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-116.287908775,44.970495700)
FOOTPRINTS=[
 {'gersId': '65f86eb8-8aa7-4339-8192-630acc9b59df', 'version': 2, 'outline': [[-116.287811, 44.9706987], [-116.2880048, 44.9706997], [-116.2880072, 44.970474], [-116.2879791, 44.9704738], [-116.2879806, 44.9703338], [-116.2878378, 44.9703331], [-116.2878363, 44.9704763], [-116.2878134, 44.9704762], [-116.287811, 44.9706987]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000761bd47e6b125dc08662e1da3f7c4640d345afab6e125dc056de44e33f7c4640cd40c0b56e125dc025cff57d387c46409e1be43f6e125dc0fb4f487c387c46407ab82e466e125dc0099ae0e5337c46405e633cef6b125dc0f75c01e0337c464081c6f1e86b125dc084054191387c46407016e5886b125dc0ef456a90387c4640761bd47e6b125dc08662e1da3f7c4640",-116.287908775,44.970495700)
T,_th=uv_transform(ANG)
OU=0.0; OV=-2.3  # model centre offset within footprint envelope (m, u/v)
_T=T; T=lambda u,v,_T=_T: _T(u+OU,v+OV)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0))  # openings offset from model centre
    # Stage-6: main block/freight at evidence scale in merged envelope (rest empty),
    # taller steeper hip, tall arches, large triangular dormers, dark glazing.
    MV=4.0; FV=-12.0  # main south block MV..D2, freight FV..MV
    s.walls(-W2,W2,MV,D2,0,EAVE)
    s.roof_hip(-W2,W2,MV,D2,EAVE,TOTAL,4.6,over=0.55)
    s.walls(-W2*0.35,W2,FV,MV,0,4.1)  # one-storey freight office, shortened
    s.roof_hip(-W2*0.35,W2,FV,MV,4.1,5.65,2.2,over=0.45)
    for t in (0.25,0.5,0.75): s.win(F,t,1.95,0.2,3.65,'arch',mat='roof')  # three tall arches
    for t in (0.2,0.4,0.6,0.8): s.win(F,t,1.15,4.25,6.1,mat='roof')
    for seg in (((-W2,MV),(-W2,D2)),((W2,D2),(W2,MV))):
        for t in (0.2,0.5,0.8):
            s.win(seg,t,1.35,0.55,3.3,'arch',mat='roof'); s.win(seg,t,1.05,4.25,6.1,mat='roof')
    for seg in (((-W2*0.35,FV),(-W2*0.35,MV)),((W2,MV),(W2,FV))):
        for t in (0.22,0.5,0.78): s.win(seg,t,1.3,0.55,3.35,'arch',mat='roof')
    for t in (0.3,0.7): s.win(((W2,FV),(-W2*0.35,FV)),t,1.3,0.55,3.35,'arch',mat='roof')
    s.brackets(((-W2,D2+0.42),(W2,D2+0.42)),EAVE+0.02,n=13)
    s.brackets(((-W2-0.42,MV),(-W2-0.42,D2)),EAVE+0.02,n=11)
    s.brackets(((W2+0.42,D2),(W2+0.42,MV)),EAVE+0.02,n=11)
    s.brackets(((-W2*0.35,FV-0.35),(W2,FV-0.35)),4.12,n=8)
    s.brackets(((W2+0.35,MV),(W2+0.35,FV)),4.12,n=11)
    s.dormer(0,D2-0.25,'N',EAVE+0.1,w=2.9,h=1.95,depth=2.0)  # triangular dormers, enlarged
    s.dormer(0,MV+0.25,'S',EAVE+0.1,w=2.9,h=1.95,depth=2.0)
    s.box(-W2*0.3,W2,FV-1.3,FV,3.1,3.35,mat='roof')  # roofed platform by tracks
    for u in (-W2*0.15,W2*0.4,W2*0.85): s.column(u,FV-1.05,0,3.1,0.11)
    s.brackets(((-W2*0.3,FV-1.2),(W2,FV-1.2)),3.13,n=8)
    s.band(-W2,W2,MV,D2,0,0.55,mat='accent',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 9.0m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
