#!/usr/bin/env python3
"""Coleman House (422 Kings Highway, Lewes).
Evidence: NPS Text Section 7 (p.3) + Photos pp.1-12 viewed (facade east p.3,
dormer/box-cornice details pp.5,7, north end of wing p.9, south/rear p.11).
'three-bay, two-story, single-pile, frame main section and a story-and-a-half
frame wing'; cypress-shingle siding on both parts painted red; interior end
chimney on the south, interior chimney in centre of wing; both shingled roofs
pitched, box cornice beneath each; wing roof pierced by two gabled dormers on
each side; batten shutters; 6/9 lights first story, 6/6 second/dormer; east
awnings over main and wing doors, 20c screened porch and patio east, 20c
kitchen wing west on site of earlier back porch. Faces Kings Highway, west of road.
MATCH: chosen top candidate 294ec31d score 37.2 dist 2.8m area 230.2m2, but
margin over eb6776be (36.0, 4.0m, 299.2m2, adjacent house) is only 1.2 -
identity ASSUMPTIVE/provisional. Chosen footprint plan supports it: east strip
(main south + wing north in line) with west back/kitchen-wing protrusion,
matching Section 7. Frame u=-28deg (ESE, east facade normal), v=NE along facade.
Anchor = footprint ring vertex-mean, never NRHP point. No Mapillary."""
import math, sys
from pathlib import Path
REF="77000392"; NAME="Coleman House"; GERS="294ec31d-73cb-4e6a-8670-67611e0359c7"
ANG=-28; EAVE=5.6; TOTAL=8.0
WALL=[0.45, 0.18, 0.14, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.16, 0.17, 0.19, 1]; TEXTURE="shingle"
ANCHOR=(-75.1414274375, 38.77026325)
FOOTPRINTS=[
 {'gersId': '294ec31d-73cb-4e6a-8670-67611e0359c7', 'version': 4, 'outline': [[-75.1415214, 38.7703497], [-75.141566, 38.7702846], [-75.1414295, 38.7702278], [-75.141459, 38.7701846], [-75.1413868, 38.7701546], [-75.1412948, 38.7702888], [-75.1413721, 38.770321], [-75.1413899, 38.7702949], [-75.1415214, 38.7703497]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000c92bc6af0ec952c0e0fda7d19a6243406f0ed76a0fc952c064ce8eaf98624340234c512e0dc952c02abc15d39662434064ae0caa0dc952c00171b268956243408385387b0cc952c096ee096d94624340124658f90ac952c0d03ccad2986243404784903d0cc952c00536e7e099624340051f39880cc952c047e3f50599624340c92bc6af0ec952c0e0fda7d19a624340",-75.1414274375,38.77026325)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.walls(1.4,8.6,-8.8,0.2,0,5.6); s.roof_gable(1.4,8.6,-8.8,0.2,5.6,8.0,axis="v",over=0.35)  # main, south
    s.walls(1.6,8.6,0.2,7.7,0,3.3); s.roof_gable(1.6,8.6,0.2,7.7,3.3,6.3,axis="v",over=0.35)  # 1.5-storey wing, north
    s.walls(-10.9,1.4,-3.1,4.1,0,2.7); s.roof_gable(-10.9,1.4,-3.1,4.1,2.7,4.5,axis="u",over=0.3)  # 20c kitchen wing west (stage 5: slimmed height/inset, was oversized)
    # Screened porch east, enclosed (Photo p.1: dark screen/glass panels in
    # framing, flat roof, railed stoop) — stage 5 replaces slab+posts only.
    s.box(8.6,10.5,0.5,4.7,2.75,2.95,mat='roof'); s.box(8.6,10.5,0.5,4.7,0,0.25,mat='trim')
    s.seg((10.4,0.6),(10.4,2.1),0.25,2.75,mat='accent'); s.seg((10.4,3.1),(10.4,4.6),0.25,2.75,mat='accent')  # screen, door gap between
    s.seg((10.4,0.6),(8.6,0.6),0.25,2.75,mat='accent'); s.seg((8.6,4.6),(10.4,4.6),0.25,2.75,mat='accent')
    for v in (0.6,1.35,2.1,3.1,3.85,4.6): s.column(10.4,v,0.25,2.75,0.06)
    s.rail(((10.45,2.1),(10.45,3.1)),0.25,1.05,n=7)
    for v in (2.2,5.8): s.dormer(8.5,v,'E',3.55,w=1.1,h=1.5,depth=1.6); s.dormer(1.7,v,'W',3.55,w=1.1,h=1.5,depth=1.6)  # two dormers each side of wing
    s.chimney(5.0,-7.9,6.2,8.9,0.85,mat='accent'); s.chimney(5.0,4.0,5.2,7.5,0.8,mat='accent')  # brick chimneys (Photos pp.9,11)
    W(((8.6,-8.8),(8.6,0.2)),[0.5],1.05,0.15,2.45,'door')
    W(((8.6,-8.8),(8.6,0.2)),[0.17,0.83],0.95,0.9,2.6); W(((8.6,-8.8),(8.6,0.2)),[0.17,0.5,0.83],0.9,3.6,5.15)  # 3-bay main east
    W(((8.6,0.2),(8.6,7.7)),[0.3],1.0,0.15,2.4,'door'); W(((8.6,0.2),(8.6,7.7)),[0.68],0.9,0.9,2.5)
    W(((1.6,7.7),(8.6,7.7)),[0.35,0.7],0.85,3.4,4.8); W(((1.6,7.7),(8.6,7.7)),[0.55],0.9,0.9,2.4)  # north gable of wing (Photo p.9)
    W(((8.6,-8.8),(1.4,-8.8)),[0.4,0.72],0.9,1.0,2.6); W(((8.6,-8.8),(1.4,-8.8)),[0.55],0.85,3.7,5.1)  # south gable
    W(((1.4,-8.8),(1.4,0.2)),[0.25,0.7],0.9,1.0,2.6)
    W(((-10.9,-3.1),(-10.9,4.1)),[0.3,0.7],0.9,0.9,2.3); W(((-10.9,4.1),(1.4,4.1)),[0.4],0.9,0.9,2.3); W(((1.4,-3.1),(-10.9,-3.1)),[0.35,0.7],0.9,0.9,2.3)
    s.band(1.4,8.6,-8.8,0.2,5.32,5.6,mat='trim',off=0.09); s.band(1.6,8.6,0.2,7.7,3.05,3.3,mat='trim',off=0.09)  # box cornices
    s.band(1.4,8.6,-8.8,7.7,0,0.35,mat='trim',off=0.05)
    for v in (-7.27,-1.33):  # batten shutters, east main ground (aligned to bays)
        s.box(8.6,8.72,v-0.85,v-0.5,0.9,2.6,mat='accent'); s.box(8.6,8.72,v+0.5,v+0.85,0.9,2.6,mat='accent')
    for v in (-7.27,-4.3,-1.33):  # upper main shutters (Photo p.3)
        s.box(8.6,8.72,v-0.82,v-0.48,3.6,5.15,mat='accent'); s.box(8.6,8.72,v+0.48,v+0.82,3.6,5.15,mat='accent')
    s.box(8.6,8.72,4.45,4.8,0.9,2.5,mat='accent'); s.box(8.6,8.72,5.8,6.15,0.9,2.5,mat='accent')  # wing east window shutters
    s.box(8.6,9.5,-4.9,-3.7,2.6,2.78,mat='roof'); s.box(8.6,9.5,1.9,3.1,2.55,2.73,mat='roof')  # door awnings east
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6/ridge 8.0m from two-storey main proportion in Photos pp.3,11; Overture height 4.80m noted, below main ridge, not used as total.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
