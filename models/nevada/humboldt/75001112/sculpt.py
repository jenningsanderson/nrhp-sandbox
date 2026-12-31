#!/usr/bin/env python3
"""Micca House (Bridge St., Paradise Valley).
Evidence: Micca House (first stage 1880), Bridge St, Paradise Valley. Evidence: NPS Text Description + Photos pp.1-6 viewed (1974, NW fronting Bridge St, SW across Cottonwood Creek). Two-story adobe/plaster (exposed adobe, south wall frame/shingle above basement), rubble native-stone foundation/basement, granite ice-storage room, pitched wood-shingle roof, covered walk once over street walk and west beer-garden side, six chimneys (one fallen), stone creek wall with granite steps (site, not modelled), meat market/store/post office/bar first floor, bedrooms/apartments above; photo shows central front gable, two-story porch/balcony with turned posts and railing, 'MICCA' bar sign (lettering not modelled), single-story side wings.
MATCH: Assumptive flagged: chosen 461aba54 (288 m2, 12.1 m, score 27.9) nearest footprint, 28.2x10.2 m in frame converging with long two-story block+wings; rejected named Santa Rosa Ranger District / Paradise Valley Post Office by name/distance. Anchor unverified.
Frame u at 13 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="75001112"; NAME="Micca House"; GERS="461aba54-0c5f-412c-8260-99c47aa5ef02"
ANG=13; EAVE=6.4; TOTAL=9.2
WALL=[0.84, 0.78, 0.68, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.3, 0.26, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-117.53249975, 41.49297955)
FOOTPRINTS=[
 {'gersId': '461aba54-0c5f-412c-8260-99c47aa5ef02', 'version': 2, 'outline': [[-117.5323488, 41.4930528], [-117.5326783, 41.4929958], [-117.5326507, 41.4929063], [-117.5323212, 41.4929633], [-117.5323488, 41.4930528]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002684b30012625dc0c299a95a1cbf44407d72b96617625dc05e08837c1abf4440422cf6f216625dc0063fbb8d17bf4440eb3df08c11625dc06ad0e16b19bf44402684b30012625dc0c299a95a1cbf4440",-117.53249975,41.49297955)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-14,14,-5,5,0,0.8,mat='trim')  # stone foundation
    s.walls(-9,9,-5,5,0.8,6.4)  # two-story main block
    s.roof_gable(-9,9,-5,5,6.4,9.2,axis='u',over=0.55)
    s.roof_gable(-4,4,-5,5,6.4,8.9,axis='v',over=0.45)  # central front cross-gable
    s.walls(-14,-9,-4.5,4.5,0.8,3.8); s.roof_gable(-14,-9,-4.5,4.5,3.8,5.4,axis='u',over=0.4)
    s.walls(9,14,-4.5,4.5,0.8,3.8); s.roof_gable(9,14,-4.5,4.5,3.8,5.4,axis='u',over=0.4)
    W((-9,-5),(9,-5),[0.14,0.32,0.5,0.68,0.86],1.1,1.4,3.6); W((-9,-5),(9,-5),[0.14,0.32,0.5,0.68,0.86],1.1,4.4,6.0)
    W((-9,-5),(9,-5),[0.41],1.3,0.85,3.3,'door')
    W((-9,5),(9,5),[0.18,0.42,0.66,0.86],1.1,1.4,3.6); W((-9,5),(9,5),[0.18,0.42,0.66,0.86],1.1,4.4,6.0)
    W((-14,-4.5),(-9,-4.5),[0.5],1.2,1.3,3.2); W((9,-4.5),(14,-4.5),[0.5],1.2,1.3,3.2)
    for u in (-3.6,-1.8,0,1.8,3.6): s.column(u,-6.1,0.8,6.1,0.13)  # two-story porch posts
    s.box(-4.2,4.2,-6.4,-5.0,3.75,3.95,mat='roof')  # balcony deck
    s.rail(((-4.2,-6.1),(4.2,-6.1)),3.95,4.9,n=16)
    s.box(-9.2,9.2,-6.5,-5.0,6.15,6.35,mat='roof')  # covered walk roof
    for u in (-7,-3.5,0,3.5,7): s.chimney(u,1.8,7.8,9.5,0.7,mat='accent')  # five standing chimneys
    s.box(4.8,8.6,-5.3,-5.05,2.9,3.55,mat='accent')  # bar sign board
    s.steps(((-9,-6.5),(9,-6.5)),0.41,w=2.0,top=0.8,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4/ridge 9.2 m from 1974 photo proportion (two stories+balcony); Overture height 3.2 m rejected.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
