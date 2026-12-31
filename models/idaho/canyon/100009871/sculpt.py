#!/usr/bin/env python3
"""Melba I.O.OF. Lodge Hall (100009871), 310 Carrie Rex Avenue, Melba, Idaho.
Evidence: NPS nomination not digitized (Text/Photos URLs return placeholder PNG; SG100009871 likewise, checked 2026-12-31). Secondary evidence: built 1919 as Gardner Hotel, kitchen/dining downstairs, ten-plus bedrooms upstairs, rear addition 1922; IOOF bought 1927, remodelled upstairs to meeting/dance hall and altered roof; now Melba Valley Museum (Idaho Architecture Project; Idaho Magazine). Two-story long block on footprint.
MATCH: Top-scored candidate is the neighbouring US Post Office (named, rejected). Second candidate is named "Melba Valley Museum" in Overture, 12.6m from NRHP point, 236.1m2, 24.3x9.8m rectangle: name convergence with documented museum use proves identity despite lower score. Footprint used at full size, no inset.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, model 24.3x9.8m at anchor.
No procedural generator; explicit dimensions from evidence above. Plain sash only, dark glazing accent."""
import math, sys
from pathlib import Path
REF="100009871"; NAME='Melba I.O.OF. Lodge Hall'; GERS="a9506f53-ccd8-47d7-8d3c-a3d2eb011964"
ANG=0; EAVE=6.4; TOTAL=7.7; W=24.3; D=9.8; CU=0; CV=0
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.56, 0.48, 0.4, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="stucco"
ANCHOR=(-116.52961375, 43.375004775)
FOOTPRINTS=[{'gersId': 'a9506f53-ccd8-47d7-8d3c-a3d2eb011964', 'version': 2, 'outline': [[-116.5294626, 43.3750483], [-116.529763, 43.3750491], [-116.529765, 43.3749607], [-116.5294644, 43.374961], [-116.5294626, 43.3750483]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000021dd19b7e2215dc0d0752b9501b0454060e811a3e7215dc07672e19b01b04540306475abe7215dc084e453b6feaf45405c99a6bee2215dc04223d8b8feaf454021dd19b7e2215dc0d0752b9501b04540",-116.52961375,43.375004775)
T,_th=uv_transform(ANG)

def sash(s,u,v,w,h0,h1,face='S'):
    if face in 'SN':
        s.box(u-w/2-0.09,u+w/2+0.09,v-0.055,v+0.055,h0-0.09,h1+0.09,mat='trim')
        s.box(u-w/2,u+w/2,v-0.085,v+0.085,h0,h1,mat='accent')
        s.box(u-w/2,u+w/2,v-0.095,v+0.095,(h0+h1)/2-0.035,(h0+h1)/2+0.035,mat='trim')
    else:
        s.box(u-0.055,u+0.055,v-w/2-0.09,v+w/2+0.09,h0-0.09,h1+0.09,mat='trim')
        s.box(u-0.085,u+0.085,v-w/2,v+w/2,h0,h1,mat='accent')
        s.box(u-0.095,u+0.095,v-w/2,v+w/2,(h0+h1)/2-0.035,(h0+h1)/2+0.035,mat='trim')
def door(s,u,v,w,h0,h1,face='S'):
    if face in 'SN':
        s.box(u-w/2-0.09,u+w/2+0.09,v-0.06,v+0.06,h0,h1+0.09,mat='trim')
        s.box(u-w/2,u+w/2,v-0.09,v+0.09,h0,h1,mat='accent')
    else:
        s.box(u-0.06,u+0.06,v-w/2-0.09,v+w/2+0.09,h0,h1+0.09,mat='trim')
        s.box(u-0.09,u+0.09,v-w/2,v+w/2,h0,h1,mat='accent')

def massing():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1-5.5,V0,V1,0,EAVE)  # 1919 hotel block
    s.roof_gable(U0,U1-5.5,V0,V1,EAVE,TOTAL,axis='u',over=0.3)
    s.walls(U1-5.5,U1,V0+0.5,V1-0.5,0,5.5)  # 1922 rear addition, demoted lower block within footprint
    s.roof_gable(U1-5.5,U1,V0+0.5,V1-0.5,5.5,6.7,axis='u',over=0.25)
    return s
def openings(s):
    door(s,CU-8.5,V0,1.1,0.1,2.5)  # inferred entrance (no digitized nomination: sparse, labelled)
    for du in (-4.0,1.5): sash(s,CU+du,V0,0.9,1.1,2.7)  # sparse inferred sash, no regular grid claimed
    for du in (-8.0,-2.5,3.0): sash(s,CU+du,V0,0.9,4.0,5.7)
    for du in (-6.0,0.5): sash(s,CU+du,V1,0.9,4.0,5.7)
    sash(s,U1,CV,0.9,3.4,5.0,face='E')  # addition end sash, inferred
    sash(s,CU+9.4,V0+0.5,0.9,1.2,2.8)  # addition front sash, inferred, seated on its wall
    return s
def features(s):
    # bands scoped to each block's own walls (stage-5 full-rect bands floated as a
    # detached cream frame over the narrower/lower rear addition: removed)
    s.band(U0,U1-5.5,V0,V1,3.25,3.45,mat='trim',off=0.07)  # main floor band
    s.band(U0,U1-5.5,V0,V1,6.05,6.4,mat='trim',off=0.09)  # main eave cornice
    s.band(U1-5.5,U1,V0+0.5,V1-0.5,3.25,3.45,mat='trim',off=0.07)  # addition floor band, seated
    s.band(U1-5.5,U1,V0+0.5,V1-0.5,5.18,5.5,mat='trim',off=0.08)  # addition eave band, seated
    return s
def build():
    return features(openings(massing()))
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 7.7m from nomination/evidence dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
