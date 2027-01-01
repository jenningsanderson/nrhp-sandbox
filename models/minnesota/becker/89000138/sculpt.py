#!/usr/bin/env python3
"""Edgewater Beach Cottages (89000138), 321 Park Lake Blvd., Detroit Lakes.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1937-38 stovewood (short log sections in concrete/mortar, cut ends exposed) cottages, stone foundations, asphalt-shingle gables, large overhanging bracketed eaves. Cottage 1A-1B: one story intersecting gables, two units joined by screened porch, lakeside two screened porches, west gable 4 six-light casements in a row + board-and-batten gable, north casement series, east 3 windows, masonry fireplace. Cottage 3: rectangular symmetrical one story gable, fully screened porch at west gable end, N/S 4 casements + sliding pair, east gable pair. Photo Cottage 1A-1B viewed.
MATCH: Two contributing cottages modelled together: GERS 67eb95c8 score 28.9 dist 11.1m area 140.3m2 (larger, intersecting-gable form = 1A-1B) and 91a056e2 score 28.1 dist 11.9m area 95.8m2 (smaller = Cottage 3); 1452.4m2 NW candidate rejected (condominium complex replacing chateau/grounds). identity_held: which footprint is which cottage inferred by size/form.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 56deg, bounds u[-13.9,15.3] v[-6.2,7.7] (29.3x13.9m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="89000138"; NAME='Edgewater Beach Cottages'; GERS="67eb95c8-2fb6-4e77-8eae-18d74df80580"
ANG=56; EAVE=3.4; TOTAL=5.6; W=29.3; D=13.9
U0,U1,V0,V1=-13.93,15.35,-6.22,7.69
POLY=[]
WALL=[0.62, 0.52, 0.4, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.45, 0.36, 0.28, 1]; TEXTURE="stone"
ANCHOR=(-95.84131500,46.80414659)
FOOTPRINTS=[{'gersId': '67eb95c8-2fb6-4e77-8eae-18d74df80580', 'version': 2, 'outline': [[-95.841409, 46.8041732], [-95.8414832, 46.8040991], [-95.8414383, 46.8040781], [-95.8414559, 46.8040604], [-95.8413695, 46.8040199], [-95.8412777, 46.8041115], [-95.841409, 46.8041732]]}, {'gersId': '91a056e2-22f3-4dd7-a72a-0f021853b680', 'version': 1, 'outline': [[-95.8411348, 46.8042303], [-95.8412357, 46.8042764], [-95.8413199, 46.8041901], [-95.8412484, 46.8041574], [-95.8412185, 46.8041881], [-95.8411891, 46.8041746], [-95.8411348, 46.8042303]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000d86322a5d9f557c0eb28bd25ef6647408a085adcdaf557c01c9f24b8ec66474084060720daf557c00477fb07ec664740aee1d869daf557c01c018173eb664740859675ffd8f557c0a6eac31fea664740aa166c7ed7f557c0336b2920ed664740d86322a5d9f557c0eb28bd25ef664740",-95.84131500,46.80414659)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # STAGE1 massing: two stovewood cottages in shared shore-diagonal frame (uv bounds from footprints)
    s.walls(-13.9,-1.6,-4.5,7.7,0,EAVE); s.roof_gable(-13.9,-1.6,-4.5,7.7,EAVE,TOTAL,axis='u',over=0.55)
    s.walls(-11.5,-4.0,-6.5,0.5,0,3.1); s.roof_gable(-11.5,-4.0,-6.5,0.5,3.1,5.0,axis='v',over=0.5)
    s.walls(3.8,15.3,-6.2,3.0,0,EAVE); s.roof_gable(3.8,15.3,-6.2,3.0,EAVE,TOTAL,axis='u',over=0.55)
    # STAGE2 openings: casement rows, screened porches lakeside (-v) / west gable end
    A1=((-13.9,-4.5),(-1.6,-4.5)); A2=((-1.6,7.7),(-13.9,7.7)); AW=((-13.9,7.7),(-13.9,-4.5))
    for i in range(4): s.win(AW,(i+0.5)/4,0.9,1.1,2.6)
    for i in range(5): s.win(A2,(i+0.5)/5,0.9,1.1,2.6)
    for t in (0.25,0.75): s.win(A1,t,1.0,0.3,2.5,'door')
    C1=((3.8,-6.2),(15.3,-6.2)); C2=((15.3,3.0),(3.8,3.0)); CE=((15.3,-6.2),(15.3,3.0))
    for seg in (C1,C2):
        for i in range(4): s.win(seg,0.12+0.18*i,0.9,1.1,2.6)
        s.win(seg,0.88,1.6,1.0,2.6)
    s.win(CE,0.5,1.8,1.0,2.6)
    # STAGE3 refinement: screened porch slabs/roofs/columns, chimneys, eave brackets
    s.box(-13.0,-2.5,-6.8,-4.5,0.15,0.4,mat='trim'); s.box(-13.2,-2.3,-7.0,-4.3,2.75,3.0,mat='roof')
    for cu in (-12.7,-7.7,-2.8): s.column(cu,-6.6,0.4,2.75,0.11,mat='trim')
    s.box(1.2,3.8,-6.2,3.0,0.15,0.4,mat='trim'); s.box(1.0,4.0,-6.4,3.2,2.75,3.0,mat='roof')
    for cv in (-5.7,-1.6,2.5): s.column(1.4,cv,0.4,2.75,0.11,mat='trim')
    s.chimney(-7.7,1.6,4.6,6.6,0.85); s.chimney(9.5,-1.6,4.6,6.6,0.85)
    s.brackets(A1,3.35,n=10); s.brackets(C1,3.35,n=9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.6m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
