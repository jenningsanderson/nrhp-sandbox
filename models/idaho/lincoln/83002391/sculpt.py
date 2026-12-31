#!/usr/bin/env python3
"""Silva, Manuel, Barn (83002391), E of Shoshone, Shoshone, Idaho.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cached tranche2-15).
Barn approx. 16 by 30 feet, shingled half-gambrel roof, frame wall above east stone wall, vertical-board frame gables above one-story stone walls, openings in south gable, three randomly placed square windows in left wall, double-door-width opening offset left of facade. Photo shows long stone side wall, half-gambrel roof and boarded square windows.
MATCH: Nearest candidate 2.5m away, 14.1x6.4m/89m2 vs documented 9.1x4.9m/44m2: same elongated ratio but overscaled, so documented block inset at anchor; too-big.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 69.3deg, model 9.1x4.9m offset (0,0) from anchor.
No procedural generator; explicit dimensions from evidence above. Plain sash helper only (no fan-triangulated panes)."""
import math, sys
from pathlib import Path
REF="83002391"; NAME='Silva, Manuel, Barn'; GERS="c8e4c52a-8e5d-4cb7-a9e5-7ce52a76df96"
ANG=69.3; EAVE=2.8; TOTAL=5.2; W=9.1; D=4.9; CU=0; CV=0
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.55, 0.51, 0.45, 1]; ROOF=[0.4, 0.37, 0.33, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="stone"
ANCHOR=(-114.360612,42.92597575)
FOOTPRINTS=[
 {'gersId': 'c8e4c52a-8e5d-4cb7-a9e5-7ce52a76df96', 'version': 1, 'outline': [[-114.360606, 42.925906], [-114.360545, 42.926025], [-114.360618, 42.926045], [-114.360679, 42.925927], [-114.360606, 42.925906]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000732f302b14975cc0c8957a168476454020ef552b13975cc0a323b9fc877645405516855d14975cc0eacf7ea488764540a8565f5d15975cc0e0bda3c684764540732f302b14975cc0c8957a1684764540",-114.360612,42.92597575)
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

def gambrel(s,u0,u1,v0,v1,eave,ridge,gable_mat='trim'):
    # documented gambrel profile: flared eave, steep lower slope, shallow upper slope
    vm=(v0+v1)/2; half=(v1-v0)/2
    prof=[(-half-0.45,eave-0.18),(-half,eave+0.25),(-half*0.62,eave+(ridge-eave)*0.58),(-half*0.30,ridge-0.25),(0,ridge)]
    prof=prof+[( -x,h) for x,h in reversed(prof[:-1])]
    for (a,ha),(b,hb) in zip(prof,prof[1:]):
        quad(s,[(u0-0.35,vm+a,ha),(u1+0.35,vm+a,ha),(u1+0.35,vm+b,hb),(u0-0.35,vm+b,hb)],mat='roof')
    for u in (u0,u1):
        for (a,ha),(b,hb) in zip(prof,prof[1:]):
            quad(s,[(u,vm+a,eave-0.2),(u,vm+b,eave-0.2),(u,vm+b,hb),(u,vm+a,ha)],mat=gable_mat)

def massing():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    gambrel(s,U0,U1,V0,V1,EAVE,TOTAL,gable_mat='wall')  # half-gambrel; board gables in wall tone, not cream
    return s
def openings(s):
    door(s,U0,CV-0.9,1.8,0.1,2.4,face='W')  # double-door opening offset left
    sash(s,U0,CV+1.3,0.7,1.2,1.9,face='W')
    for du in (-2.8,0.4,3.0): sash(s,CU+du,V0,0.75,1.5,2.25)  # three square windows
    return s
def features(s):
    s.band(U0,U1,V0,V1,2.55,2.85,mat='roof',off=0.2)  # eave flare
    s.box(U1-0.1,U1+0.35,V0+0.4,V1-0.4,0,1.2,mat='wall')  # low stone wall extension, demoted/shrunk
    return s
def build():
    return features(openings(massing()))
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.8m/total 5.2m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
