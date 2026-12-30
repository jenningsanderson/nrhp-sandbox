#!/usr/bin/env python3
"""Old Sussex County Courthouse (S. Bedford St., Georgetown).
Evidence: NPS Text Section 7 (p.2) + Photos exterior p.3 (form p.4, facade from northeast, May 1967) and interior stair form. 'two story and attic frame structure, of five bay width, sheathed in bold cypress shingles... late Georgian... moved in 1837 to its present location on South Bedford Street a few doors below The Circle.' Photo: steep gable roof, end chimneys, 5 upper front windows, 1-story porch with ornate brackets/posts over left/centre front, shingled walls, gable-end windows.
MATCH REASSIGNED: top candidate 4133076d (score 90.0, point-in, 273.4 m2, 20.0x13.7 m, h4.12) rejected - far too large/low for the 5-bay house-like photo. Chosen named 'Old Sussex County Courthouse' 2abb47de (score 25.0, dist 60.1 m, 94.2 m2, 11.3x8.3 m, h5.11, civic) - name exact, size fits 5 bays, east side of S Bedford (10 S Bedford per Delaware Public Archives marker page, checked 2026-12-30). NRHP point lies in rejected footprint; anchor unverified. Brick Sussex County Courthouse 83697a13 (2717 m2) and Brick Hotel rejected by name/size.
Frame u at 136.9 deg (NW along front), v SW = front (+v). Anchor footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="71000236"; NAME="Old Sussex County Courthouse"; GERS="2abb47de-7779-4b3a-83d8-47310d68e2be"
ANG=136.9; EAVE=6.0; TOTAL=8.6
WALL=[0.55, 0.48, 0.4, 1]; ROOF=[0.32, 0.27, 0.22, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-75.385256675, 38.6893088)
FOOTPRINTS=[
 {'gersId': '2abb47de-7779-4b3a-83d8-47310d68e2be', 'version': 2, 'outline': [[-75.385176, 38.6893012], [-75.3852713, 38.6893712], [-75.3853373, 38.6893164], [-75.3852421, 38.6892464], [-75.385176, 38.6893012]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000010cd3cb9a6d852c0fa8b8f053b5843409865f448a8d852c0f266c3503d584340745bc75da9d852c0594c11853b584340b6227bcea7d852c06071dd393958434010cd3cb9a6d852c0fa8b8f053b584340",-75.385256675,38.6893088)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.box(-5.9,5.9,-4.4,4.4,0,0.4,mat='trim')
    s.walls(-5.65,5.65,-4.15,4.15,0.4,6.0)
    s.roof_gable(-5.65,5.65,-4.15,4.15,6.0,8.6,axis='u',over=0.35)
    s.roof_shed_v(-5.4,1.8,4.15,6.0,3.75,3.05,over=0.2)  # front porch roof, left/centre in photo
    def W(p,q,ts,w,h0,h1,kind='rect'):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    W((-5.65,4.15),(5.65,4.15),[0.1,0.3,0.5,0.7,0.9],0.95,3.9,5.55)  # five bays upper front
    W((-5.65,4.15),(5.65,4.15),[0.1,0.3,0.7,0.9],0.95,1.05,2.75)
    W((-5.65,4.15),(5.65,4.15),[0.5],1.1,0.4,2.75,'door')
    W((-5.65,-4.15),(5.65,-4.15),[0.15,0.38,0.62,0.85],0.9,1.05,2.75)
    W((-5.65,-4.15),(5.65,-4.15),[0.15,0.38,0.62,0.85],0.9,3.9,5.55)
    for u in (-5.65,5.65):
        W((u,-4.15),(u,4.15),[0.28,0.72],0.85,1.05,2.75)
        W((u,-4.15),(u,4.15),[0.28,0.72],0.85,3.9,5.55)
        W((u,-4.15),(u,4.15),[0.5],0.7,6.6,7.6)
    for u in (-5.1,-3.3,-1.5,0.3,1.6): s.column(u,5.75,0.4,3.05,r=0.09)
    s.box(-5.4,1.8,4.15,6.0,0.15,0.42,mat='trim')  # porch deck
    s.steps((( -1.8,6.0),(1.8,6.0)),0.5,w=1.6,top=0.42,n=3)
    s.chimney(-5.0,0,7.6,9.3,0.75,mat='wall'); s.chimney(5.0,0,7.6,9.3,0.75,mat='wall')
    s.band(-5.65,5.65,-4.15,4.15,5.72,6.0,mat='trim',off=0.07)
    s.band(-5.65,5.65,-4.15,4.15,3.35,3.52,mat='trim',off=0.05)
    s.brackets(((-5.4,5.9),(1.8,5.9)),3.05,n=10)  # ornate porch brackets in photo, simplified
    for h in (1.4,2.4,4.4,5.3): s.band(-5.65,5.65,-4.15,4.15,h,h+0.07,mat='trim',off=0.03)  # cypress shingle courses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0/ridge 8.6 m from 2-storey+attic photo proportion over 8.3 m depth; Overture height 5.11 m noted, below eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
