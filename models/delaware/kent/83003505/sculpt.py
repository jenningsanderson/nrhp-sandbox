#!/usr/bin/env python3
"""Cummins, Timothy, House (E of Smyrna, Smyrna).
Timothy Cummins House (Route 6/Smyrna-Leipsic Rd, E of Smyrna), c.1780. Evidence: NPS Text Sec.7+continuation + Photos 1,3 viewed. 2-story brick Georgian, 5-bay center-hall, faces south, Flemish-bond facade with wide belt course, Liverpool bond elsewhere, Greek Revival porch (concrete/cinder-block base), plain square transom, gable roof, two interior end-wall chimney stacks, box cornice, tall narrow 9/9 first-floor and 6/9 second-floor sash, four small 4-light attic openings, low shed dormer on rear slope; rear wing in two sections: 1.5-story brick kitchen (shed dormers, 4/4 sash, walk-in hearth chimney) + 1-story cinder-block garage replacing older section. MATCH: top candidate chosen, exact Overture name 'Timothy Cummins House', score 46.3, dist 9.2 m, area 218.3 m2; footprint = main block south + offset rear wing north-west, matching Photos 1,3. Modern farm buildings north excluded. Anchor unverified.
Frame u at -6 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83003505"; NAME="Cummins, Timothy, House"; GERS="5eb70364-a068-4823-a691-ecdc4c06a77b"
ANG=-6; EAVE=6.2; TOTAL=9.8
WALL=[0.52,0.3,0.24,1]; ROOF=[0.42,0.42,0.44,1]; ACCENT=[0.15,0.18,0.22,1]; TEXTURE="brick"
ANCHOR=(-75.54018373, 39.279141870000004)
FOOTPRINTS=[
 {'gersId': '5eb70364-a068-4823-a691-ecdc4c06a77b', 'version': 1, 'outline': [[-75.5402494, 39.2792729], [-75.5402703, 39.2791042], [-75.5402435, 39.2791042], [-75.5402435, 39.2790835], [-75.5401496, 39.2790752], [-75.5401496, 39.2790918], [-75.5401094, 39.2790897], [-75.5401013, 39.2791624], [-75.5401657, 39.2791686], [-75.540155, 39.2792662], [-75.5402494, 39.2792729]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000c02b387293e252c05d14e236bfa343400260e1c993e252c08f96b9afb9a343401a18795993e252c08f96b9afb9a343401a18795993e252c036ad1402b9a34340a4bca0cf91e252c0f58f74bcb8a34340a4bca0cf91e252c078cab447b9a34340c850042791e252c042131736b9a34340bc010b0591e252c0ed22f197bba34340f1fa271392e252c0f988f3cbbba3434056f146e691e252c069f0adfebea34340c02b387293e252c05d14e236bfa34340",-75.54018373,39.279141870000004)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-7.0,7.0,-7.2,2.6,0,0.35,mat='trim')
    s.walls(-6.8,6.8,-5.2,2.4,0,6.2)  # 5-bay main block, facade south v=-5.2
    s.roof_gable(-6.8,6.8,-5.2,2.4,6.2,9.2,axis="u",over=0.35)
    s.walls(-5.8,0.8,2.4,9.5,0,3.4)  # 1.5-story brick kitchen wing
    s.roof_gable(-5.8,0.8,2.4,9.5,3.4,5.8,axis="v",over=0.3)
    s.walls(-5.4,0.4,9.5,13.8,0,2.8)  # 1-story cinder-block garage section
    s.roof_gable(-5.4,0.4,9.5,13.8,2.8,4.2,axis="v",over=0.25)
    s.box(-2.7,2.7,-7.1,-5.2,0,0.35,mat='trim')  # porch pad
    s.roof_hip(-2.7,2.7,-7.1,-5.0,3.35,3.95,inset=1.4,over=0.15)  # Greek Revival porch roof
def openings(s):
    W=lambda seg,ts,w,h0,h1,k="rect": [s.win(seg,t,w,h0,h1,k) for t in ts]
    seg=((-6.8,-5.2),(6.8,-5.2))
    W(seg,[0.5],1.15,0.15,2.75,"door")  # centre door + square transom zone
    W(seg,[0.13,0.31,0.69,0.87],0.85,0.85,3.15)  # tall narrow 9/9
    W(seg,[0.13,0.31,0.5,0.69,0.87],0.85,3.85,5.75)  # 6/9 second floor
    for u in (-6.8,6.8):  # gable ends: tall sash + 4-light attic pair
        W(((u,-5.2),(u,2.4)),[0.32,0.68],0.8,0.9,3.0); W(((u,-5.2),(u,2.4)),[0.32,0.68],0.8,3.9,5.7)
        W(((u,-5.2),(u,2.4)),[0.4,0.6],0.55,6.9,7.7)
    W(((-6.8,2.4),(6.8,2.4)),[0.78,0.92],0.85,0.9,3.0); W(((-6.8,2.4),(6.8,2.4)),[0.78,0.92],0.85,3.9,5.7)  # rear main
    W(((-5.8,2.4),(-5.8,9.5)),[0.3,0.65],0.8,0.9,2.6); W(((0.8,2.4),(0.8,9.5)),[0.35,0.7],0.8,0.9,2.6)
    W(((-5.4,9.5),(-5.4,13.8)),[0.5],0.9,0.8,2.3); W(((-5.4,13.8),(0.4,13.8)),[0.5],1.6,0.15,2.3,"door")
def refine(s):
    s.band(-6.8,6.8,-5.2,2.4,3.3,3.62,mat='trim',off=0.08)  # wide belt course
    s.band(-6.8,6.8,-5.2,2.4,5.95,6.2,mat='trim',off=0.09)  # box cornice
    for u in (-6.15,6.15): s.chimney(u,-1.4,6.2,9.8,w=0.95)  # interior end-wall stacks
    s.chimney(-2.5,8.9,3.4,6.6,w=0.9)  # kitchen hearth chimney
    s.chimney(-2.5,13.2,2.8,5.0,w=0.7)
    for u in (-2.45,-0.85,0.85,2.45): s.column(u,-6.85,0.35,3.35,0.13)
    s.steps(((-6.8,-5.2),(6.8,-5.2)),0.5,w=1.8,top=0.35,n=2)
    s.dormer(-2.5,2.75,"N",6.35,w=1.0,h=1.0,depth=1.5)  # rear shed dormer (gable approx.)
    s.dormer(-6.05,6.0,"W",3.55,w=0.95,h=0.95,depth=1.3)  # kitchen dormer

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 6.2/ridge 9.2 m, chimneys 9.8 m from Photos 1,3 proportions (2-story Georgian, tall 9/9 sash); kitchen wing eave 3.4/ridge 5.8, garage 2.8/4.2. No Overture height.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
