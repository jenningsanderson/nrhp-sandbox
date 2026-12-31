#!/usr/bin/env python3
"""Shoshone Historic District (Boundary Increase) (98001173), 115 N. Greenwood St., Shoshone, Idaho.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cached tranche2-15).
Long two-story rectangular 1905 boarding house at 115 N. Greenwood, short elevation to street, basalt foundation and first-floor rear walls, weatherboard elsewhere, pitched metal roof bracketed by high false-front parapets front and rear, stepped parapet, recessed NE-corner entry with transom, paired 1-over-1 sash on facade, second-story door flanked by 2-over-2 sash, eight-bay side elevations with uniform 2-over-2 sash, 1925 one-story shed addition at centre of north side. Photo shows white false-front block with 8-bay side.
MATCH: Candidate 9.7m from point, 17.4x10.6m; eight bays at ~2.1m matches 17m length and short street facade, so footprint accepted as this building.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 154.3deg, model 17.0x8.5m offset (0,0) from anchor.
No procedural generator; explicit dimensions from evidence above. Plain sash helper only (no fan-triangulated panes)."""
import math, sys
from pathlib import Path
REF="98001173"; NAME='Shoshone Historic District (Boundary Increase)'; GERS="8b3acc00-5f9d-4a44-a0b5-e10f47b36f0e"
ANG=154.3; EAVE=6.6; TOTAL=8.8; W=17.0; D=8.5; CU=0; CV=0
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.87, 0.86, 0.81, 1]; ROOF=[0.35, 0.36, 0.38, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="clapboard"
ANCHOR=(-114.40615475,42.936754)
FOOTPRINTS=[
 {'gersId': '8b3acc00-5f9d-4a44-a0b5-e10f47b36f0e', 'version': 2, 'outline': [[-114.406087, 42.936677], [-114.406031, 42.936763], [-114.406222, 42.936831], [-114.406279, 42.936745], [-114.406087, 42.936677]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002b155454fd995cc02cf52c08e5774540618a7269fc995cc02a8d98d9e77745409b3a8f8aff995cc082700514ea7745404d83a279009a5cc084d89942e77745402b155454fd995cc02cf52c08e5774540",-114.40615475,42.936754)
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
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL-0.7,axis='u',over=0.3)
    for u in (U0,U1): s.box(u-0.25,u+0.25,V0,V1,0,TOTAL,mat='wall')  # false-front parapets
    s.walls(CU-3,CU+3,V1,V1+2.2,0,3.0)  # 1925 north shed addition, demoted
    s.roof_shed_v(CU-3,CU+3,V1,V1+2.3,3.6,3.0,over=0.12)
    return s
def openings(s):
    door(s,U1+0.3,V1-0.9,1.0,0.1,2.6,face='E')  # NE corner entry
    sash(s,U1+0.3,CV-2.2,1.7,0.9,2.7,face='E')  # paired sash
    door(s,U1+0.3,CV,1.0,3.5,5.7,face='E')  # second-story door (porch removed)
    for dv in (-2.6,2.6): sash(s,U1+0.3,CV+dv,0.9,3.9,5.9,face='E')
    for i in range(8):
     u=U0+1.2+i*2.05
     sash(s,u,V0,0.9,1.0,2.8); sash(s,u,V0,0.9,4.0,5.9)  # south 8 bays, both floors
     sash(s,u,V1,0.9,4.0,5.9)  # north upper 8 bays
    for i in (0,1,5,6,7): sash(s,U0+1.2+i*2.05,V1,0.9,1.0,2.8)  # north ground: fewer
    door(s,U0-0.3,CV,1.0,0.1,2.5,face='W')
    for dv in (-2.6,2.6): sash(s,U0-0.3,CV+dv,0.9,1.0,2.8,face='W')
    return s
def features(s):
    s.band(U0,U1,V0,V1,0,0.7,mat='trim',off=0.06)  # basalt foundation
    s.box(U1-0.1,U1+0.5,V0+1.5,V1-1.5,TOTAL-0.35,TOTAL,mat='wall')  # stepped parapet cap
    return s
def build():
    return features(openings(massing()))
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 8.8m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
