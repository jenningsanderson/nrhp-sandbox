#!/usr/bin/env python3
"""Richfield Pump House (83002386), SE of Richfield, Richfield, Idaho.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cached tranche2-15).
One-story shingled hip-roofed pump house approx. 23 by 25 feet; very dark lava rubble walls on ~2ft concrete foundation; buff brick corner/opening trim with shallow brick relieving arches; facade wide centered machinery opening flanked by two windows; rear four windows; right wall two windows; left wall centered door flanked by two windows; double-hung curved-head windows. Photo from southeast shows hip roof and arched openings.
MATCH: Point-in-footprint candidate, but 12.7x9.0m/114m2 is about twice documented 7.0x7.6m/53m2, so documented block is inset at anchor and footprint flagged too-big; identity itself is strong.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 110.0deg, model 7.6x7.0m offset (0,0) from anchor.
No procedural generator; explicit dimensions from evidence above. Plain sash helper only (no fan-triangulated panes)."""
import math, sys
from pathlib import Path
REF="83002386"; NAME='Richfield Pump House'; GERS="603324a7-a30a-45a6-ad28-8ad3b8a583c7"
ANG=110.0; EAVE=3.2; TOTAL=4.5; W=7.6; D=7.0; CU=0; CV=0
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.22, 0.20, 0.18, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="stone"
ANCHOR=(-114.151046675,43.04177165)
FOOTPRINTS=[
 {'gersId': '603324a7-a30a-45a6-ad28-8ad3b8a583c7', 'version': 4, 'outline': [[-114.151021, 43.0418392], [-114.1511254, 43.0418117], [-114.1510724, 43.0417041], [-114.1509679, 43.0417316], [-114.151021, 43.0418392]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009700fc53aa895cc06cd8a5fc5a85454013a6de09ac895cc08a0bf6155a8545400255922bab895cc0f7cd588f56854540bb4f4475a9895cc0d99a0876578545409700fc53aa895cc06cd8a5fc5a854540",-114.151046675,43.04177165)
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
    s.box(U0,U1,V0,V1,0,0.6,mat='trim')  # concrete foundation
    s.walls(U0,U1,V0,V1,0.6,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,2.4,over=0.8)  # shallow wide-eaved hip per photo
    return s
def openings(s):
    arch(s,CU,V0,2.2,0.1,2.75)  # wide machinery opening, shallow brick arch
    for du in (-2.6,2.6): arch(s,CU+du,V0,0.9,1.0,2.6)
    for du in (-2.7,-0.9,0.9,2.7): arch(s,CU+du,V1,0.85,1.0,2.6,face='N')  # rear four
    for dv in (-1.7,1.7): arch(s,U1,CV+dv,0.85,1.0,2.6,face='E')  # right two
    arch(s,U0,CV,1.0,0.1,2.5,face='W')
    for dv in (-2.2,2.2): arch(s,U0,CV+dv,0.85,1.0,2.6,face='W')
    return s
def features(s):
    for u in (U0,U1):
     for v in (V0,V1): s.box(u-0.22,u+0.22,v-0.22,v+0.22,0.6,EAVE,mat='trim')  # buff brick corners
    s.band(U0,U1,V0,V1,2.55,2.85,mat='trim',off=0.08)  # relieving-arch course level
    return s
def build():
    return features(openings(massing()))
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 4.5m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
