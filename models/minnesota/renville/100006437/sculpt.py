#!/usr/bin/env python3
"""Tinnes-Baker House (100006437), 801 Highway Ave., Bird Island.
Evidence: 1910 1.5-story Craftsman brick (common bond), rusticated cement-block foundation, main block 42x23ft + 14ft north porch, side-gable composition roof, shallow front-gable dormer, wide eaves exposed rafter ends. North front 3 bays: centre oval-glass door flanked 1/1 windows, east paired 1/1, west bay window with diamond-tracery transom; full-width porch on 4 square brick columns, low open-weave brick wall, wide steps brick wing walls. East chimney through roof, clapboard gable diamond inset; south quadruple upper window (Prairie), paired windows, centre rear door/deck. NPS PDFs not digitized (placeholder PNG); evaluation report text read; Mapillary 0 in 300m.
MATCH: score 39.7, dist 0.3m, area 181m2, margin 14.8; footprint 14.7x12.2m vs documented 12.8m wide x 11.3m incl porch - ML outline slightly oversize, identity confident.
Frame: u width 14.7m at -1.5deg, v depth 12.2m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100006437"; NAME="Tinnes-Baker House"; GERS="7ca6d8c7-ee10-4f11-8b6c-bc7eb114353a"
ANG=-1.5; EAVE=3.7; TOTAL=6.6; W=14.7; D=12.2
WALL=[0.52, 0.28, 0.22, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.88, 0.84, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-94.89673605, 44.76734787)
FOOTPRINTS=[
 {'gersId': '7ca6d8c7-ee10-4f11-8b6c-bc7eb114353a', 'version': 4, 'outline': [[-94.8966409, 44.7674014], [-94.8968273, 44.7674047], [-94.8968312, 44.7672944], [-94.8966448, 44.767291], [-94.8966409, 44.7674014]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006270839062b957c0caf385353a6246403dea549e65b957c0faa534513a6246401382b0ae65b957c0b433f1b3366246403908dfa062b957c0f0c16b97366246406270839062b957c0caf385353a624640",-94.89673605,44.76734787)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing - main block south, porch strip north (+v front)
    s.walls(-W2,W2,-D2,2.2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,2.2,EAVE,TOTAL,axis='u',over=0.7)
    s.roof_shed_v(-W2,W2,2.2,D2,4.6,3.1,over=0.4)  # porch roof = main slope extension
    F=((-W2,2.2),(W2,2.2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,2.2)); Rt=((W2,2.2),(W2,-D2))
    # Stage 2: openings
    s.win(F,0.5,1.1,0.3,2.6,'door'); s.win(F,0.38,0.9,1.0,2.6); s.win(F,0.62,0.9,1.0,2.6)
    s.win(F,0.82,1.9,1.0,2.6); s.win(F,0.16,1.9,1.0,2.7)  # east pair / west bay
    s.win(Bk,0.5,1.0,0.3,2.5,'door'); s.win(Bk,0.22,1.7,1.0,2.6); s.win(Bk,0.78,1.7,1.0,2.6)
    s.win(Bk,0.5,2.4,3.9,5.1)  # quadruple upper window
    for seg in (Lf,Rt):
        s.win(seg,0.3,0.9,1.0,2.6); s.win(seg,0.7,0.9,1.0,2.6); s.win(seg,0.5,0.8,4.2,5.3)
    # Stage 3: porch columns/wall/steps, dormer, chimney, foundation
    for u in (-6.6,-2.2,2.2,6.6): s.box(u-0.28,u+0.28,D2-0.55,D2-0.05,0.75,3.15,mat='wall')
    s.box(-W2,W2,D2-0.35,D2-0.12,0,0.75,mat='wall')
    s.box(-W2,W2,2.2,D2,0,0.28,mat='trim')
    s.steps(((-W2,D2),(W2,D2)),0.5,w=3.0,top=0.3,n=3)
    s.dormer(0,1.2,'N',4.3,w=2.2,h=1.3,depth=1.8)
    s.chimney(W2-0.4,-1.9,3.5,7.0,0.85)
    s.band(-W2,W2,-D2,2.2,0,0.55,mat='trim',off=0.05)
    s.brackets(((-W2,2.9),(W2,2.9)),3.35,n=12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 6.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
