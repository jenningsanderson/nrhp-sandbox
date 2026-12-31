#!/usr/bin/env python3
"""Middleton Substation (73000683), SR 44, Middleton, Idaho.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cached tranche2-15).
One-story wooden substation approx. 16 by 30 feet with two-story tower centrally placed in front housing entrance, wide overhanging eaves on slender stick brackets, Italianate flat-pitch roofs, narrow-board outlining, stucco walls, composition roof, large east transformer room and small west office. Photo shows central tower with double door, bracketed eaves and tall sash.
MATCH: Rejected nearest larger 13.4x12.3m/160m2 outline (consistent with brick power station next door in text) for 8.0x7.8m/62m2 candidate 11.8m from point, closer to documented 9.1x4.9m plus tower; identity remains unsure-match.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 24.6deg, model 9.1x4.9m offset (0,0) from anchor.
No procedural generator; explicit dimensions from evidence above. Plain sash helper only (no fan-triangulated panes)."""
import math, sys
from pathlib import Path
REF="73000683"; NAME='Middleton Substation'; GERS="3b415947-85e2-491a-bbb5-b122f41537fc"
ANG=24.6; EAVE=3.5; TOTAL=6.0; W=9.1; D=4.9; CU=0; CV=0
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.78, 0.74, 0.66, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="stucco"
ANCHOR=(-116.6172535,43.706139)
FOOTPRINTS=[
 {'gersId': '3b415947-85e2-491a-bbb5-b122f41537fc', 'version': 2, 'outline': [[-116.617278, 43.706092], [-116.617188, 43.706122], [-116.617229, 43.706186], [-116.617319, 43.706156], [-116.617278, 43.706092]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000094a2957b81275dc0cefbff3861da4540f4de180280275dc0397ea83462da4540234910ae80275dc05072874d64da4540c30c8d2782275dc0e5efde5163da454094a2957b81275dc0cefbff3861da4540",-116.6172535,43.706139)
T,_th=uv_transform(ANG)
def sash(s,u,v,w,h0,h1,face='S',bar=True):
    # plain rectangular sash: trim frame + dark glazing + optional meeting rail
    if face in 'SN':
        s.box(u-w/2-0.09,u+w/2+0.09,v-0.055,v+0.055,h0-0.09,h1+0.09,mat='trim')
        s.box(u-w/2,u+w/2,v-0.085,v+0.085,h0,h1,mat='accent')
        if bar: s.box(u-w/2,u+w/2,v-0.095,v+0.095,(h0+h1)/2-0.035,(h0+h1)/2+0.035,mat='trim')
    else:
        s.box(u-0.055,u+0.055,v-w/2-0.09,v+w/2+0.09,h0-0.09,h1+0.09,mat='trim')
        s.box(u-0.085,u+0.085,v-w/2,v+w/2,h0,h1,mat='accent')
        if bar: s.box(u-0.095,u+0.095,v-w/2,v+w/2,(h0+h1)/2-0.035,(h0+h1)/2+0.035,mat='trim')
def door(s,u,v,w,h0,h1,face='S'):
    if face in 'SN':
        s.box(u-w/2-0.09,u+w/2+0.09,v-0.06,v+0.06,h0,h1+0.09,mat='trim')
        s.box(u-w/2,u+w/2,v-0.09,v+0.09,h0,h1,mat='accent')
    else:
        s.box(u-0.06,u+0.06,v-w/2-0.09,v+w/2+0.09,h0,h1+0.09,mat='trim')
        s.box(u-0.09,u+0.09,v-w/2,v+w/2,h0,h1,mat='accent')
def massing():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,4.9,2.6,over=0.65)
    s.walls(CU-1.7,CU+1.7,V0-1.5,V0+1.2,0,5.3)  # central front tower
    s.roof_hip(CU-1.7,CU+1.7,V0-1.5,V0+1.2,5.3,TOTAL,0.9,over=0.6)
    return s
def openings(s):
    s.box(CU-0.95,CU+0.95,V0-1.68,V0-1.5,0.05,2.85,mat='trim')  # double-door frame, not black slab
    for off in (-0.44,0.44):
     s.box(CU+off-0.4,CU+off+0.4,V0-1.74,V0-1.62,0.12,2.72,mat='wall')  # wooden door leaves
     sash(s,CU+off,V0-1.76,0.52,1.85,2.55,bar=False)  # door glazing
    s.box(CU-0.05,CU+0.05,V0-1.78,V0-1.64,0.1,2.8,mat='trim')  # centre stile
    sash(s,CU,V0-1.55,1.0,3.6,4.9)
    for du in (-3.4,-2.2,2.6,3.8): sash(s,CU+du,V0,0.85,1.0,2.9)
    return s
def features(s):
    for i in range(7):  # slender stick brackets, front and back eaves
     u=U0+0.7+i*1.3
     for vv,sgn in ((V0,-1),(V1,1)):
      s.box(u-0.08,u+0.08,vv+sgn*0.68-0.08,vv+sgn*0.68+0.08,2.7,EAVE,mat='trim')
      s.box(u-0.07,u+0.07,min(vv,vv+sgn*0.78),max(vv,vv+sgn*0.78),3.28,3.46,mat='trim')
      s.box(u-0.07,u+0.07,min(vv,vv+sgn*0.42),max(vv,vv+sgn*0.42),2.92,3.3,mat='trim')  # stepped diagonal
    for i in range(4):  # tower eave brackets
     u=CU-1.35+i*0.9
     s.box(u-0.07,u+0.07,V0-2.15,V0-2.0,4.65,5.3,mat='trim')
     s.box(u-0.06,u+0.06,V0-2.2,V0-1.5,5.05,5.24,mat='trim')
    s.band(U0,U1,V0,V1,3.22,3.5,mat='trim',off=0.1)  # narrow-board outline
    s.band(U0,U1,V0,V1,0.55,0.78,mat='trim',off=0.08)
    for u in (U0,U1):
     for v in (V0,V1): s.box(u-0.14,u+0.14,v-0.14,v+0.14,0,EAVE,mat='trim')  # corner boards
    return s
def build():
    return features(openings(massing()))
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.5m/total 6.0m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
