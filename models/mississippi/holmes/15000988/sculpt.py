#!/usr/bin/env python3
"""Durant Illinois Central Railroad Depot (15000988), 436 E. Mulberry St., Durant.
Evidence: Two one-story rectangular brick buildings joined by a gable-roof breezeway: north public/office building with Spanish barrel-tile roof, shaped parapet with cast-stone cap, projecting bays, Craftsman multi-light-over-single windows, cast-stone watertable, brick chimney; south warehouse/express building with hipped tile roof, broad eaves, nine-light windows paired between sliding freight doors.
MATCH: Score 90 point-in-footprint, 1069m2, 84.6x12.7m NNW-SSE merged footprint covering both buildings and breezeway; modelled as two masses with breezeway gap inside it.
Frame: u width 84.6m at 70deg, v depth 12.7m, front facade at +v.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Status held; stage-5 fix round pending re-judge."""
import math, sys
from pathlib import Path
REF="15000988"; NAME="Durant Illinois Central Railroad Depot"; GERS="ce7c7118-86fa-4a80-874e-7060f2373a10"
ANG=70; EAVE=4.4; TOTAL=6.8; W=84.6; D=12.7
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.62, 0.34, 0.22, 1]; ACCENT=[0.82, 0.78, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-89.8532154, 33.0737108)
FOOTPRINTS=[
 {
  "gersId": "ce7c7118-86fa-4a80-874e-7060f2373a10",
  "version": 4,
  "outline": [
   [
    -89.8529686,
    33.0740335
   ],
   [
    -89.8530929,
    33.0740801
   ],
   [
    -89.8534622,
    33.0733881
   ],
   [
    -89.8533379,
    33.0733415
   ],
   [
    -89.8529686,
    33.0740335
   ]
  ]
 }
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f4609c09977656c07aa702ee79894040c97cf612997656c06864eb747b894040d257eb1f9f7656c032b500c864894040fd3b91169d7656c044f8174163894040f4609c09977656c07aa702ee79894040",-89.8532154,33.0737108)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(6,40,-D2,D2,0,EAVE)          # north public/office building
    # Spanish barrel-tile roof: arc of shed strips across the depth
    for _i in range(8):
        _v0=-D2+_i*(D/8); _v1=-D2+(_i+1)*(D/8)
        _h=lambda v: EAVE+(TOTAL-EAVE)*(1-(v/D2)**2)**.5
        s.roof_shed_v(6,40,_v0,_v1,_h(_v0),_h(_v1),over=.04)
    s.walls(-40,-6,-D2,D2,0,4.1)         # south warehouse/express building
    s.roof_hip(-40,-6,-D2,D2,4.1,6.3,5.5,over=.6)
    s.roof_gable(-6,6,-D2+1,D2-1,4.0,5.4,axis='u',over=.3)  # breezeway roof
    Fn=((6,D2),(40,D2)); Fs=((-40,D2),(-6,D2))
    for t in (.12,.3,.5,.7,.88):                         # Craftsman multi-light-over-single
        s.win(Fn,t,1.7,1.15,3.65); s.win(Fn,t,1.7,3.68,4.05,mat='trim')
    s.win(Fn,.5,1.6,0,3.2,'door')
    for t in (.14,.38,.62,.86): s.win(Fs,t,2.6,0,3.4,'door')
    for t in (.26,.5,.74): s.win(Fs,t,1.1,2.2,3.6)
    for seg in (((6,-D2),(40,-D2)),((-40,-D2),(-6,-D2))):
        for t in (.15,.35,.55,.75,.92): s.win(seg,t,1.3,1.2,3.5)
    for _u in (6,40):                                    # shaped parapets, both ends, cast-stone cap
        s.box(_u-.55,_u+.55,-4.6,4.6,EAVE,6.9,mat='wall')
        s.box(_u-.7,_u+.7,-3.4,3.4,6.9,7.55,mat='wall')
        s.box(_u-.85,_u+.85,-3.7,3.7,7.55,7.85,mat='trim')
    s.box(6,40,D2,D2+.32,EAVE,5.15,mat='wall')          # front parapet band
    s.box(6,40,D2,D2+.42,5.15,5.42,mat='trim')          # cast-stone cap
    s.box(6,40,-D2-.32,-D2,EAVE,5.15,mat='wall')
    s.box(6,40,-D2-.42,-D2,5.15,5.42,mat='trim')
    s.band(6,40,-D2,D2,.75,1.05,mat='trim',off=.07)
    s.band(-40,-6,-D2,D2,.75,1.05,mat='trim',off=.07)
    for _v,_sgn in ((D2-1,1),(-D2+1,-1)):                # open breezeway, arched fronts
        s.seg((-6,_v),(6,_v),3.15,4.05,mat='wall')
        for t in (.2,.5,.8): s.win(((-6,_v),(6,_v)),t,2.5,.1,3.55,'arch')
        s.box(-6.3,6.3,_v-.18,_v+.18,4.05,4.32,mat='trim')  # molded cornice
    for u in (-6,6):
        for v in (-D2+1.2,D2-1.2): s.column(u,v,0,4.0,.19)
    s.chimney(30,0,5.6,7.8,.8)
    s.box(19,27,D2,D2+1.6,0,3.9,mat='wall')         # projecting bay
    s.roof_hip(19,27,D2,D2+1.6,3.9,4.9,1.2,over=.25)
    for t in (.25,.5,.75): s.win(((19,D2+1.6),(27,D2+1.6)),t,1.5,1.15,3.6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 6.8m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
