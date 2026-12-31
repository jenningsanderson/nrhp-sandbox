#!/usr/bin/env python3
"""Merestone, 1610-1620 Yeatman's Mill Rd. Evidence: NPS Text Sec.7 + Photos viewed (north/west p.1, east/service p.3, south p.5). Four connected sections W-E: 1-bay double-pile 2-storey native stone wing; centre 3-bay log section (clapboard north, exposed log south); 2-bay frame section, wide beaded clapboard; 1-storey+attic 2-bay stone service wing (1941-42 Okie) with cupola/farm bell. Separate roof levels, wood shingles, three massive stone chimneys, north porch with segmental arches under extended 2nd floor, narrow raised south porch over exposed basement (bank house, 3 storeys south). Guest house/milk house/sheds NOT modelled. MATCH: top candidate, exact name Merestone, score 58.5, dist 6.5m, area 257.1m2; footprint = house+service wing+porches in uv at +10deg. Anchor=ring vertex-mean, unverified."""
import math, sys
from pathlib import Path
REF="95000093"; NAME="Merestone"; GERS="2df38b70-1b5c-44c8-a17b-067aec413f1b"
ANG=10; EAVE=6.1; TOTAL=10.0
WALL=[0.48, 0.44, 0.4, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.14, 0.16, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-75.74881145555555, 39.76276367777778)
FOOTPRINTS=[{'gersId': '2df38b70-1b5c-44c8-a17b-067aec413f1b', 'version': 2, 'outline': [[-75.748795, 39.7628114], [-75.7490239, 39.762774], [-75.7489989, 39.7626836], [-75.7487718, 39.7627193], [-75.7487762, 39.7627372], [-75.7486716, 39.7627516], [-75.7486864, 39.7628], [-75.7487843, 39.7627846], [-75.748795, 39.7628114]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000221add41ecef52c00b02d0cda3e14340089bf001f0ef52c09b1e1494a2e143405c0f1599efef52c00899bf9d9fe14340b14a8ee0ebef52c096c338c9a0e143407bc102f3ebef52c0a7b8605fa1e143406a5c493ceaef52c0607c2cd8a1e1434070bd5c7aeaef52c0c4b12e6ea3e143408710fc14ecef52c03c72ffeca2e14340221add41ecef52c00b02d0cda3e14340",-75.74881145555555,39.76276367777778)
T,_th=uv_transform(ANG)
def W(s,p,q,ts,w,h0,h1,k="rect"):
    for t in ts: s.win((p,q),t,w,h0,h1,k)

def massing(s):
    # footprint uv: west house u-17.7..2.5 (stone/log/frame), east 1-storey
    # stone service wing u2.5..11.5,v-3.4..2.1; bank south side (v-)
    s.box(-17.8,2.6,-6.0,5.0,0,0.25,mat='trim'); s.box(2.4,11.6,-3.5,2.2,0,0.25,mat='trim')
    s.walls(-17.7,-12.4,-4.6,4.6,0,6.1)                   # stone section, double pile
    s.roof_gable(-17.7,-12.4,-4.6,4.6,6.1,8.9,axis="u",over=0.35)
    s.walls(-12.4,-5.2,-3.1,3.1,0,6.1,mat='trim')         # log section, clapboard N / log S
    s.roof_gable(-12.4,-5.2,-3.1,3.1,6.1,8.6,axis="u",over=0.35,gable='trim')
    s.walls(-5.2,2.5,-3.1,3.1,0,5.8,mat='trim')           # frame section, wide clapboard
    s.roof_gable(-5.2,2.5,-3.1,3.1,5.8,8.2,axis="u",over=0.35,gable='trim')
    s.walls(2.5,11.5,-3.4,2.1,0,3.4)                      # 1941-42 stone service wing
    s.roof_gable(2.5,11.5,-3.4,2.1,3.4,5.9,axis="u",over=0.35)
    # north arched porch under log/frame 2nd floor (front), south raised porch
    s.box(-12.4,2.5,3.1,4.9,2.95,3.15,mat='trim')
    for u in (-12.0,-9.5,-7.0,-4.5,-2.0,0.5,2.2): s.column(u,4.7,0.25,2.95,0.10)
    s.box(-12.4,2.5,-5.9,-3.1,2.55,2.75,mat='trim')       # south porch deck over basement
    s.roof_shed_v(-12.4,2.5,-6.0,-3.1,3.55,4.15,over=0.12)
    for u in (-12.0,-9.5,-7.0,-4.5,-2.0,0.5,2.2):
        s.column(u,-5.7,2.75,3.55,0.08); s.column(u,-5.7,0.25,2.55,0.09)
def openings(s):
    # stone west gable: 2/floor + 2 attic flanking chimney + basement (Sec7)
    W(s,(-17.7,-4.6),(-17.7,4.6),[0.28,0.72],0.9,1.0,2.7)
    W(s,(-17.7,-4.6),(-17.7,4.6),[0.28,0.72],0.9,4.0,5.6)
    W(s,(-17.7,-4.6),(-17.7,4.6),[0.32,0.68],0.6,6.8,7.6)
    W(s,(-17.7,-4.6),(-17.7,4.6),[0.28,0.72],0.6,0.35,1.0)
    # north front: stone 1 bay, log door+window, frame 2 bays, both floors
    W(s,(-17.7,4.6),(-12.4,4.6),[0.5],0.9,1.0,2.7); W(s,(-17.7,4.6),(-12.4,4.6),[0.5],0.9,4.0,5.6)
    W(s,(-12.4,3.1),(-5.2,3.1),[0.30],0.9,3.9,5.5); W(s,(-12.4,3.1),(-5.2,3.1),[0.72],0.9,3.9,5.5)
    W(s,(-12.4,3.1),(-5.2,3.1),[0.30],0.9,0.9,2.6); W(s,(-12.4,3.1),(-5.2,3.1),[0.72],1.0,0.25,2.5,"door")
    W(s,(-5.2,3.1),(2.5,3.1),[0.28,0.72],0.9,0.9,2.6); W(s,(-5.2,3.1),(2.5,3.1),[0.28,0.72],0.9,3.8,5.4)
    # south: stone 1 bay, log door between 2 windows, frame door+window
    W(s,(-12.4,-4.6),(-17.7,-4.6),[0.5],0.9,1.0,2.7); W(s,(-12.4,-4.6),(-17.7,-4.6),[0.5],0.9,4.0,5.6)
    W(s,(-5.2,-3.1),(-12.4,-3.1),[0.22,0.78],0.9,3.9,5.5)
    W(s,(-5.2,-3.1),(-12.4,-3.1),[0.22,0.78],0.9,0.9,2.6)
    W(s,(-5.2,-3.1),(-12.4,-3.1),[0.5],1.0,0.25,2.5,"door")
    W(s,(2.5,-3.1),(-5.2,-3.1),[0.28,0.72],0.9,3.8,5.4)
    W(s,(2.5,-3.1),(-5.2,-3.1),[0.28],0.9,0.9,2.6); W(s,(2.5,-3.1),(-5.2,-3.1),[0.72],1.0,0.25,2.5,"door")
    # service wing: 2 bays N+S, east gable 6/6 + 4-light, small entrance porch N
    W(s,(2.5,2.1),(11.5,2.1),[0.30,0.72],0.9,1.0,2.7)
    W(s,(11.5,-3.4),(2.5,-3.4),[0.30,0.72],0.9,1.0,2.7)
    W(s,(11.5,-3.4),(11.5,2.1),[0.35,0.72],0.8,1.0,2.6)
    W(s,(11.5,-3.4),(11.5,2.1),[0.5],0.6,4.0,4.8)
def refine(s):
    # three massive stone chimneys (Sec7): west gable, log/frame, frame/service
    s.chimney(-17.2,0,7.0,10.0,w=1.3); s.chimney(-5.2,0,7.0,9.6,w=1.25); s.chimney(2.5,0,6.5,9.2,w=1.25)
    # segmental arches on north porch (Okie trademark, Photo p.1)
    for u in (-11.0,-8.4,-5.8,-3.2,-0.6,1.6):
        s.win(((u-0.85,4.9),(u+0.85,4.9)),0.5,1.55,0.7,2.95,"arch")
    s.rail(((-12.4,-5.85),(2.5,-5.85)),2.75,3.65,n=18)    # south porch rail, Photo p.5
    # cupola with farm bell on service wing ridge (Sec7, Photos pp.3,5)
    s.box(6.4,7.6,-1.25,-0.05,5.75,6.55,mat='trim')
    for du in (-0.5,0.5):
        for dv in (-0.5,0.5): s.column(7.0+du,-0.65+dv,6.55,7.35,0.06)
    s.pyramid(7.0,-0.65,0.85,0.85,7.35,8.15)
    s.band(-17.7,-12.4,-4.6,4.6,5.9,6.12,mat='trim',off=0.08)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.1/ridge 8.9m stone section, chimneys to 10.0m, from 2-storey+bank-basement Sec.7/Photos; Overture height 4.86m is north-grade partial, not total.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
