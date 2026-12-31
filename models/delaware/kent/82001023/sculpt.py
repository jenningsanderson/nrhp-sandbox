#!/usr/bin/env python3
"""Byrd's AME Church (Smyrna Ave., Clayton). Evidence: NPS Text Sec.7 + Photos 1-6 viewed (SE oblique, entry tower south, NW oblique kitchen wing; interiors). 1894 small frame clapboard Queen Anne church facing south: tall broad front-facing gable, picturesque offset entry tower with shaped-shingle band, steep tent-on-hip roof (finial missing), double entry doors + 2-light transom, three narrow 1/1 front windows segmental-arched, three 2/2 east side, west two bays behind tower, lower-pitched 1958 kitchen wing rear surrounding beveled apse. MATCH top exact-name point-in-footprint score 115 dist 0 area 210.4. Frame u ENE, v NNW; front south v=-8.87, rear v=12.76, u -3.72..6.52 (SW notch at tower side). Anchor unverified."""
import math, sys
from pathlib import Path
REF="82001023"; NAME="Byrd's AME Church"; GERS="3ea3da8d-e140-4245-8f65-092105c247fe"
ANG=17.4; EAVE=4.4; TOTAL=10.2
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.34, 0.34, 0.36, 1]; ACCENT=[0.16, 0.19, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-75.62682401428572, 39.292379257142855)
FOOTPRINTS=[
 {'gersId': '3ea3da8d-e140-4245-8f65-092105c247fe', 'version': 2, 'outline': [[-75.6268357, 39.2923518], [-75.626814, 39.292298], [-75.6267211, 39.2923203], [-75.626796, 39.2925067], [-75.6269094, 39.2924794], [-75.6268562, 39.2923468], [-75.6268357, 39.2923518]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000c7dd7b131ee852c09ff6a5c86ba5434032ab77b81de852c0d65757056aa54340a40dd1321ce852c07c3a68c06aa54340df50f86c1de852c0312e0bdc70a5434085a39a481fe852c079e008f76fa54340df9277691ee852c08d8bb49e6ba54340c7dd7b131ee852c09ff6a5c86ba54340",-75.62682401428572,39.292379257142855)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-1.87,6.52,-8.87,4.2,0,0.35,mat='trim'); s.box(-3.72,6.52,4.2,12.76,0,0.35,mat='trim')
    s.walls(-1.87,6.52,-8.87,4.2,0,4.4)   # sanctuary, front-facing gable
    s.roof_gable(-1.87,6.52,-8.87,4.2,4.4,8.4,axis="v",over=0.4)
    s.walls(-3.72,6.52,4.2,12.76,0,2.9)   # 1958 kitchen wing, lower pitched
    s.roof_gable(-3.72,6.52,4.2,12.76,2.9,5.4,axis="v",over=0.35)
    s.walls(-1.95,0.55,-8.95,-6.3,0,6.6)  # offset entry tower, SW front
    s.pyramid(-0.7,-7.62,1.55,1.62,6.6,10.2)  # steep tent-on-hip roof
def openings(s):
    s.win(((-1.7,-8.95),(0.3,-8.95)),0.5,1.55,0.15,2.75,"door")  # double entry doors
    s.win(((-1.7,-8.95),(0.3,-8.95)),0.5,1.3,2.85,3.35)  # two-light transom
    for u in (1.6,3.3,5.0): s.win(((u-0.4,-8.87),(u+0.4,-8.87)),0.5,0.72,1.3,3.9,"arch")  # 3 narrow front
    for v in (-5.5,-1.5,2.5): s.win(((6.52,v-0.5),(6.52,v+0.5)),0.5,0.9,1.3,3.9)  # east 2/2 x3
    for v in (-3.5,0.5): s.win(((-1.87,v+0.5),(-1.87,v-0.5)),0.5,0.9,1.3,3.9)  # west 2 bays
    for v in (6.5,9.5): s.win(((6.52,v-0.45),(6.52,v+0.45)),0.5,0.85,1.0,2.5)
    s.win(((-3.72,9.8),(-3.72,8.2)),0.5,0.95,0.15,2.4,"door")  # kitchen door west (Photo 6)
    s.win(((-3.72,6.8),(-3.72,5.6)),0.5,0.85,1.0,2.5)
    for u in (-1.5,1.5,4.5): s.win(((u+0.45,12.76),(u-0.45,12.76)),0.5,0.85,1.0,2.5)
def refine(s):
    s.band(-1.95,0.55,-8.95,-6.3,6.05,6.6,mat='roof',off=0.1)  # shaped-shingle band on tower
    s.band(-1.87,6.52,-8.87,4.2,4.15,4.4,mat='trim',off=0.08)
    s.chimney(5.6,5.2,4.2,6.3,w=0.6,mat='wall')  # kitchen chimney (Photo 6)
    s.steps(((-1.7,-8.95),(0.3,-8.95)),0.5,w=2.0,top=0.4,n=3)
    s.box(-0.82,-0.58,-7.74,-7.5,10.2,10.55,mat='trim')  # finial stub (missing in text; small)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Nave eave 4.4/ridge 8.4m, tower tent top 10.2m from Photos 1,3 proportions; Overture height 4.37m is eave-level, not total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
