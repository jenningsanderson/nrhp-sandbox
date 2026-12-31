#!/usr/bin/env python3
"""Hunt, Parley, House (Canal St. near jct. with Virgin St., Bunkerville).
Evidence: Hunt, Parley, House (1907, Bunkerville). NPS Text Section 7 + Photos 1-2 viewed: L-shaped uncoursed rubble stone, 1.5 stories, crossed gable roof, shingled gable ends flaring at base with rake moldings, window centred in each of three gable ends, composition roof, modern aluminum windows, inside corner infilled frame addition, two chimneys (fireplace + stove). Non-contributing small dwelling east not modelled.
MATCH: ACCEPT top: score 120.0, point-in + polygon overlap, 65.4 m2, margin 71.2. Small footprint = main stone house only.
Frame u at -40 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="91001652"; NAME='Hunt, Parley, House'; GERS="7aa789e1-8609-48e5-a459-41a059bc332a"
ANG=-40; EAVE=3.3; TOTAL=6.0
WALL=[0.6, 0.54, 0.47, 1]; ROOF=[0.34, 0.3, 0.28, 1]; ACCENT=[0.3, 0.26, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-114.117263925, 36.775446325000004)
FOOTPRINTS=[
 {'gersId': '7aa789e1-8609-48e5-a459-41a059bc332a', 'version': 4, 'outline': [[-114.1172759, 36.7754973], [-114.1173287, 36.7754465], [-114.1172519, 36.7753954], [-114.1171992, 36.7754461], [-114.1172759, 36.7754973]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f9c6c67281875cc072d1da7e4363424076583c5082875cc01aa6b6d44163424035f91c0e81875cc0033c0e284063424083c7123180875cc0c7a75bd141634240f9c6c67281875cc072d1da7e43634240",-114.117263925,36.775446325000004)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-4.6,4.6,-3.8,3.8,0,0.4,mat='trim')
    s.walls(-4.4,4.4,-3.6,1.2,0.4,3.3)
    s.walls(-4.4,0.6,1.2,3.6,0.4,3.3)  # L leg
    s.roof_gable(-4.4,4.4,-3.6,1.2,3.3,5.7,axis='u',over=0.45)
    s.roof_gable(-4.4,0.6,1.2,3.6,3.3,5.5,axis='v',over=0.4)
    s.walls(0.6,4.4,1.2,3.6,0.4,2.7,sides='NES')  # infilled inside corner
    s.roof_shed_v(0.6,4.4,1.2,3.6,2.7,3.15,over=0.25)
    W((-4.4,-3.6),(4.4,-3.6),[0.22,0.78],0.95,1.05,2.65)
    W((-4.4,-3.6),(4.4,-3.6),[0.5],1.05,0.4,2.6,'door')
    W((4.4,-3.6),(4.4,1.2),[0.5],0.95,1.05,2.65)
    W((-4.4,3.6),(-4.4,-3.6),[0.3,0.7],0.95,1.05,2.65)
    W((-4.4,-1.2),(4.4,-1.2),[0.5],0.8,3.9,4.9)  # gable-end window approx
    W((-1.9,3.6),(-1.9,-3.6),[0.5],0.8,3.9,4.9)
    s.chimney(1.8,-1.2,4.6,6.0,0.75); s.chimney(-2.6,2.2,4.4,5.8,0.7)
    s.band(-4.4,4.4,-3.6,1.2,3.05,3.3,mat='trim',off=0.06)  # flared shingle gable base band approx
    s.steps(((-4.4,-3.6),(4.4,-3.6)),0.5,w=1.6,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.3 m, cross-gable ridge 6.0 m from photos (1.5 story, steep gables); Overture height 2.70 m rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
