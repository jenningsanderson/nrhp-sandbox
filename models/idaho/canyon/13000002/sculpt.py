#!/usr/bin/env python3
"""Nampa Valley Grange No.131 (13000002), 203 5th Ave., S., Nampa, Idaho.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cached tranche2-15).
One-story front-gabled L-shaped stucco Grange hall facing east at SW corner of 5th Ave S and 2nd St, light green stucco, dark green foundation/trim, deep flared eaves with knee-brace brackets, centered paired doors with diamond windows under shed canopy on brackets, symmetrical facade windows plus gable window, north elevation two single then two triple taller windows, lower L addition at southwest, red brick chimney at roof intersection, hall interior 45 by 30 feet. Photo shows pale green hall, dark green brackets/trim, ramp on north side.
MATCH: Candidate is a 93.6x18.8m merged strip (1756m2) 12.6m from point; hall modelled at documented scale inset toward the NRHP-point end of the strip and flagged too-big; exact inset position within merged outline is approximate.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 138.3deg, model 15.5x9.5m offset (-19,-2) from anchor.
No procedural generator; explicit dimensions from evidence above. Plain sash helper only (no fan-triangulated panes)."""
import math, sys
from pathlib import Path
REF="13000002"; NAME='Nampa Valley Grange No.131'; GERS="df0a5a26-8a03-42de-8d27-177822fe2107"
ANG=138.3; EAVE=3.7; TOTAL=6.6; W=15.5; D=9.5; CU=-19; CV=-2
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.7, 0.79, 0.66, 1]; ROOF=[0.43, 0.32, 0.26, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="stucco"
ANCHOR=(-116.56989924999999,43.5848185)
FOOTPRINTS=[
 {'gersId': 'df0a5a26-8a03-42de-8d27-177822fe2107', 'version': 2, 'outline': [[-116.57041, 43.585037], [-116.569545, 43.584474], [-116.569389, 43.5846], [-116.570253, 43.585163], [-116.57041, 43.585037]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000edd3f19881245dc098f90e7ee2ca45406c26df6c73245dc060ae450bd0ca4540f06c8fde70245dc0ed9e3c2cd4ca4540895c70067f245dc025ea059fe6ca4540edd3f19881245dc098f90e7ee2ca4540",-116.56989924999999,43.5848185)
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
    s.box(U0,U1,V0,V1,0,0.7,mat='accent')  # dark green foundation (dark mat)
    s.walls(U0,U1,V0,V1,0.7,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.7)
    s.walls(U1-4.0,U1+0.2,V1-0.5,V1+3.4,0.7,2.8)  # L addition, demoted/shrunk
    s.roof_gable(U1-4.0,U1+0.2,V1-0.5,V1+3.4,2.8,4.2,axis='v',over=0.4)
    return s
def openings(s):
    door(s,U0,CV,1.9,0.7,3.0,face='W')  # paired front doors
    for dv in (-3.0,3.0): sash(s,U0,CV+dv,1.0,1.3,3.0,face='W')
    sash(s,U0,CV,0.9,4.3,5.6,face='W')  # gable window
    for du in (-5.5,-3.4): sash(s,CU+du,V0,1.0,1.2,3.2)  # north singles
    for du in (-0.6,2.6): sash(s,CU+du,V0,2.4,1.2,3.2)  # north triples
    for du in (-3.5,0.5,4.5): sash(s,CU+du,V1,1.0,1.3,3.0)  # south irregular
    return s
def features(s):
    s.roof_shed_u(U0-1.3,U0,V0+2.2,V1-2.2,3.15,3.55,over=0.1)  # entry canopy
    for i in range(8):  # substantial dark-green knee braces under deep flared eaves
     u=U0+1+i*1.95
     for vv,sgn in ((V0,-1),(V1,1)):
      s.box(u-0.11,u+0.11,vv+sgn*0.62-0.11,vv+sgn*0.62+0.11,2.75,EAVE,mat='accent')
      s.box(u-0.09,u+0.09,min(vv,vv+sgn*0.72),max(vv,vv+sgn*0.72),3.32,3.5,mat='accent')
      s.box(u-0.09,u+0.09,min(vv,vv+sgn*0.38),max(vv,vv+sgn*0.38),2.95,3.35,mat='accent')  # stepped diagonal brace read
    for dv in (-2.2,2.2): s.box(U0-1.25,U0,CV+dv-0.1,CV+dv+0.1,2.55,3.2,mat='accent')  # canopy brackets
    s.chimney(U1-4.2,V1-0.6,4.2,6.35,w=0.78,mat='roof')  # red brick chimney (warm roof mat)
    return s
def build():
    return features(openings(massing()))
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 6.6m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
