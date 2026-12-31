#!/usr/bin/env python3
"""Loockerman Hall (Delaware State College campus, Dover). Evidence: NPS Text Sec.7 + Photos viewed in cache-K1. Large brick Georgian plantation house c.1730, rectangular 40x50 ft, no early wings; dormers and porch are late additions planned for removal; stone beltcourse, moulded brick water-table, stone-trimmed basement windows, dentilled/modillioned cornice carried up gable slopes as pediments; ceilings 11.5/10.5 ft (Text Sec.7). Photos pp.1,3: boarded 5-bay east front with full porch, pedimented gable ends, two interior chimneys, rear door. MATCH: Top candidate chosen: point-in-footprint, name 'Lockerman Hall' (sim 0.97), score 114.1, dist 0. Footprint 17.3x13.3m includes east porch strip; main block modelled inside it. Porch/dormers modelled as photographed though nomination planned their removal. Frame u at 92 deg from east; anchor=footprint ring vertex-mean, never NRHP point. Bespoke, no generator."""
import math, sys
from pathlib import Path
REF="71000218"; NAME="Loockerman Hall"; GERS="c29577ac-0164-4cec-b857-3a0cd53c1645"
ANG=92; EAVE=7.9; TOTAL=12.6
WALL=[0.5, 0.29, 0.23, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.16, 0.19, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-75.54500408, 39.18525414)
FOOTPRINTS=[
 {'gersId': 'c29577ac-0164-4cec-b857-3a0cd53c1645', 'version': 2, 'outline': [[-75.5449155, 39.1853372], [-75.5450679, 39.185334], [-75.5450646, 39.1852404], [-75.5450624, 39.1851779], [-75.54491, 39.1851812], [-75.5449155, 39.1853372]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000600000058e542e5dfe252c0b95d1e21b99743405d267964e2e252c01e6b4606b997434045cda156e2e252c0f0f219f5b5974340e091674de2e252c09238d0e8b3974340db5031cedfe252c0c2ea7e04b497434058e542e5dfe252c0b95d1e21b9974340",-75.54500408,39.18525414)
T,_th=uv_transform(ANG)
def massing(s):
    # Long walls built in bay-width panels so every front bay renders (no single
    # 16 m quad swallowing the right-hand upper windows in painter-sorted renders).
    for i in range(8):
        a=-7.6+16.2*i/8; b=-7.6+16.2*(i+1)/8
        s.seg((a,-5.8),(b,-5.8),0,7.9); s.seg((b,5.3),(a,5.3),0,7.9)
    s.seg((8.6,-5.8),(8.6,5.3),0,7.9); s.seg((-7.6,5.3),(-7.6,-5.8),0,7.9)
    s.roof_gable(-7.6,8.6,-5.8,5.3,7.9,11.6,axis='u',over=0.4)
    s.box(-7.6,8.6,-7.9,-5.8,0,0.35,mat='trim')
    s.roof_shed_v(-7.6,8.6,-7.9,-5.8,3.55,4.45,over=0.12)  # porch shed roof, shingled
def openings(s):
    for v in (-5.8,5.3):
        seg=((-7.6,v),(8.6,v))
        for t in (0.1,0.3,0.7,0.9): s.win(seg,t,1.0,1.2,3.4); s.win(seg,t,1.0,4.7,6.9)
        s.win(seg,0.5,1.0,4.7,6.9)
    s.win(((-7.6,-5.8),(8.6,-5.8)),0.5,1.25,0.35,3.1,'door'); s.win(((-7.6,5.3),(8.6,5.3)),0.5,1.0,0.35,2.7,'door')
    for t in (0.3,0.7): s.win(((-7.6,-5.8),(8.6,-5.8)),t,0.8,0.15,0.7)  # stone-trimmed basement windows
    for u in (-7.6,8.6):
        seg=((u,5.3),(u,-5.8))
        for t in (0.28,0.72): s.win(seg,t,0.95,1.2,3.4); s.win(seg,t,0.95,4.7,6.9)
        s.win(seg,0.5,0.8,8.6,9.9)
    for u in (-2.74,0.5,3.74): s.dormer(u,-4.7,'S',7.85,w=1.35,h=1.7,depth=1.6)  # bay-aligned, photo scale
def refine(s):
    s.band(-7.6,8.6,-5.8,5.3,4.15,4.4,off=0.1); s.band(-7.6,8.6,-5.8,5.3,7.5,7.9,off=0.14); s.band(-7.6,8.6,-5.8,5.3,0.8,1.05,off=0.09)
    for u in (-7.3,-4.6,-1.9,0.8,3.5,6.2,8.3): s.column(u,-7.65,0.35,3.55,r=0.1)
    s.brackets(((-7.3,-7.65),(8.3,-7.65)),3.55,n=14)  # arched-bracket porch spandrel (photo p.1)
    s.chimney(-5.8,-0.25,8.5,12.6,w=1.0); s.chimney(6.6,-0.25,8.5,12.6,w=1.0)
    s.steps(((-7.6,-7.9),(8.6,-7.9)),0.5,w=2.2,top=0.4,n=3)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.0,shed_v_step=0.9); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.9m from documented ceiling heights + basement, ridge 11.6, chimneys 12.6; Overture height 5.55m is below eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
