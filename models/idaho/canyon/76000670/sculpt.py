#!/usr/bin/env python3
"""Farmers and Merchants Bank (76000670), 101 11th Ave., S., Nampa, Idaho.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cached tranche2-15).
Two-story 60 by 90 foot sandstone Classical Revival bank, center two-story portico with two pair of Ionic columns supporting pediment, round-arched window over doorway in two-story frame, two first- and two second-story sash windows each side of portico in two-story frames, corner/between-window pilasters, balustrade above dentilled cornice. Photo shows symmetrical temple front with four columns and pediment.
MATCH: Candidate is 45.8x42.5m merged block (1772m2) with point 0.4m from its edge; documented 27.4x18.3m bank inset toward NRHP point and flagged too-big; inset position approximate.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 46.5deg, model 27.4x18.3m offset (13,-7) from anchor.
No procedural generator; explicit dimensions from evidence above. Plain sash helper only (no fan-triangulated panes)."""
import math, sys
from pathlib import Path
REF="76000670"; NAME='Farmers and Merchants Bank'; GERS="574b820e-692d-42ba-a37e-2470747fea15"
ANG=46.5; EAVE=9.6; TOTAL=11.2; W=27.4; D=18.3; CU=13; CV=-7
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.81, 0.75, 0.63, 1]; ROOF=[0.45, 0.44, 0.42, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="ashlar"
ANCHOR=(-116.56151583333333,43.57949883333333)
FOOTPRINTS=[
 {'gersId': '574b820e-692d-42ba-a37e-2470747fea15', 'version': 1, 'outline': [[-116.561751, 43.57941], [-116.561464, 43.579214], [-116.561075, 43.579513], [-116.56146, 43.579775], [-116.561721, 43.579574], [-116.561624, 43.579507], [-116.561751, 43.57941]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000b35f77baf3235dc0d97c5c1b2aca45406878b306ef235dc053b131af23ca45409be61da7e8235dc0ad4d637b2dca4540c780ecf5ee235dc0ea04341136ca45407e1ea33cf3235dc053ce177b2fca45408429caa5f1235dc0cb660e492dca4540b35f77baf3235dc0d97c5c1b2aca4540",-116.56151583333333,43.57949883333333)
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
def _P3(u,v,h):
    x,y=T(u,v); return [x,h,-y]
def quad(s,pts,mat='roof'):
    s.B.g.quad(mat,*[_P3(u,v,h) for u,v,h in pts],u=3,v=2)
def tri(s,pts,mat='wall'):
    s.B.g.triangle(mat,*[_P3(u,v,h) for u,v,h in pts])
def arch(s,u,v,w,h0,h1,face='S'):
    # plain segmental-arch sash built from strips: no fan/X triangulation
    spring=h1-w*0.32
    sash(s,u,v,w,h0,spring,face=face)
    for k in range(5):
        off=(k-2)*w/5; hh=spring+(h1-spring)*(1-(off/(w/2))**2)**0.5
        if face in 'SN':
            s.box(u+off-w/10-0.05,u+off+w/10+0.05,v-0.06,v+0.06,spring-0.05,hh+0.07,mat='trim')
            s.box(u+off-w/10,u+off+w/10,v-0.085,v+0.085,spring-0.05,hh,mat='accent')
        else:
            s.box(u-0.06,u+0.06,v+off-w/10-0.05,v+off+w/10+0.05,spring-0.05,hh+0.07,mat='trim')
            s.box(u-0.085,u+0.085,v+off-w/10,v+off+w/10,spring-0.05,hh,mat='accent')

def massing():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+1.6,U1-1.6,V0+1.6,V1-1.6,EAVE-0.25,EAVE+0.05,mat='roof')  # roof inset behind parapet, no exposed slab
    s.band(U0,U1,V0,V1,EAVE,TOTAL-0.75,mat='wall',off=0.06)  # parapet above dentilled cornice
    return s
def openings(s):
    door(s,CU,V0,2.0,0.1,3.4)
    arch(s,CU,V0,2.2,4.4,8.45)  # round-arched window over doorway
    for du in (-10.5,-6.5,6.5,10.5):
     sash(s,CU+du,V0,1.5,1.2,4.0); sash(s,CU+du,V0,1.5,5.4,8.4)
    return s
def features(s):
    for du in (-3.6,-2.2,2.2,3.6): s.column(CU+du,V0-2.0,0,8.6,0.42)  # two pair Ionic columns
    s.box(CU-5.2,CU+5.2,V0-2.5,V0,8.6,9.1,mat='trim')  # entablature
    s.roof_gable(CU-5.2,CU+5.2,V0-2.5,V0+0.6,9.1,TOTAL,axis='v',over=0.2,gable='trim')  # pediment
    for du in (-13.2,-8.5,8.5,13.2): s.box(CU+du-0.45,CU+du+0.45,V0-0.18,V0+0.05,0,EAVE,mat='trim')  # pilasters
    s.band(U0,U1,V0,V1,8.9,9.6,mat='trim',off=0.14)  # dentilled cornice level
    for a,b,n in (((U0,V0),(U1,V0),55),((U1,V0),(U1,V1),37),((U1,V1),(U0,V1),55),((U0,V1),(U0,V0),37)):
     s.rail((a,b),TOTAL-0.78,TOTAL-0.08,n=n)  # balustrade above cornice, all sides
    return s
def build():
    return features(openings(massing()))
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.6m/total 11.2m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
